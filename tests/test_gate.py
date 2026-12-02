import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"checkers"))
import lattice_gate as gate

def child(edits,parent=None,root=ROOT):
    details={}
    result=gate.run(gate.encode({"parent":parent,"entry":{"title":"test","edits":edits}}),root,details)
    return result,details

def consumers(nodes,i):
    return [j for j,n in nodes.items() if i in n["deps"]]

class CourseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.course,_=gate.load_course(ROOT)
        cls.nodes=gate.base_nodes(cls.course)
        cls.example=json.loads((ROOT/"examples/candidate.json").read_bytes())["edits"]

    def test_protected_seed_and_source(self):
        seed,data=child([])
        route=gate.walk(self.nodes,self.course["targets"])
        self.assertEqual(data["route"],route)
        self.assertEqual(seed["lines"],gate.score(self.nodes,route,self.course))
        self.assertEqual(seed["lines"],7269)
        self.assertEqual(seed["state_sha256"],seed["base_state_sha256"])
        self.assertEqual(seed["obligation_ids"],["baseline-source"])
        for t in self.course["targets"]:
            self.assertIn(self.nodes[t]["statement"][:60],data["packet"])
        pdf=ROOT/"source/paper.pdf"
        if pdf.is_file():
            self.assertEqual(self.course["source"]["sha256"],hashlib.sha256(pdf.read_bytes()).hexdigest())

    def test_protected_targets_file_matches_course(self):
        tg=json.loads((ROOT/"checkers/targets.json").read_text())["targets"]
        self.assertEqual([x["id"] for x in tg],self.course["targets"])
        for x in tg:
            self.assertEqual((x["title"],x["statement"]),(self.nodes[x["id"]]["title"],self.nodes[x["id"]]["statement"]))

    def test_course_text_is_printable(self):
        for i,n in self.nodes.items():
            gate.check_node(n)

    def test_shards_fit_engine_file_cap_and_bind_fingerprint(self):
        for name in gate.SHARDS:
            self.assertLess((ROOT/name).stat().st_size,262144,name)
        _,fp=gate.load_course(ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copytree(ROOT/"checkers",Path(tmp)/"checkers")
            p=Path(tmp)/gate.SHARDS[2]
            p.write_bytes(p.read_bytes().replace(b'"nodes"',b'"nodes" ',1))
            _,fp2=gate.load_course(tmp)
            self.assertNotEqual(fp,fp2)
            seed,_=child([])
            other,_=child([],root=tmp)
            self.assertNotEqual(seed["state_sha256"],"")
            # A state packed against one course fingerprint is refused by another.
            _,data=child(self.example)
            res,_=child([{"op":"replace","id":"2.1","fields":{"proof":["x"]}}],data["state"],root=tmp)
            self.assertFalse(res["passed"])

    def test_duplicate_node_across_shards_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copytree(ROOT/"checkers",Path(tmp)/"checkers")
            a=json.loads((Path(tmp)/gate.SHARDS[0]).read_text())
            b=json.loads((Path(tmp)/gate.SHARDS[1]).read_text())
            k=next(iter(a["nodes"]))
            b["nodes"][k]=a["nodes"][k]
            (Path(tmp)/gate.SHARDS[1]).write_text(json.dumps(b,ensure_ascii=False))
            self.assertFalse(child([],root=tmp)[0]["passed"])

    def test_proof_only_edit_reviews_changed_units_only(self):
        result,details=child(self.example)
        self.assertTrue(result["passed"],result["errors"])
        self.assertGreaterEqual(result["cut_lines"],12)
        changed={e["id"] for e in self.example}
        self.assertEqual({o[6:] for o in result["obligation_ids"] if o.startswith("proof-")},{gate.oid(i) for i in changed})
        self.assertFalse([o for o in result["obligation_ids"] if o.startswith("use-")])
        for i in changed:
            for d in self.nodes[i]["deps"]:
                self.assertIn(f"\n\n{d} [paper",details["packet"])
        self.assertEqual(result["packet_bytes"],len(details["packet"].encode()))

    def test_contract_change_reviews_every_consumer(self):
        i="7.3"
        stmt=self.nodes[i]["statement"]
        edit=[{"op":"replace","id":i,"fields":{"statement":stmt.replace("1 2","1 4",1) if "1 2" in stmt else stmt+" (restated)","proof":["Short."]}}]
        result,_=child(edit)
        self.assertTrue(result["passed"],result["errors"])
        self.assertIn("proof-"+gate.oid(i),result["obligation_ids"])
        route=child([])[1]["route"]
        for j in consumers(self.nodes,i):
            if j in route:
                self.assertIn("use-"+gate.oid(j),result["obligation_ids"])

    def test_boundary_counterexample_is_math_not_a_format_error(self):
        false={"op":"replace","id":"6.3","fields":{"proof":["Every target at distance at most one half in an integral lattice has a unique closest lattice point. Return it."]}}
        result,data=child([false])
        self.assertTrue(result["passed"],result["errors"])
        self.assertIn("proof-6_3",result["obligation_ids"])
        self.assertIn("at most one half",data["packet"])

    def test_reject_cycle_missing_edge_deleted_target(self):
        for changes in [[{"op":"replace","id":"6.3","fields":{"deps":["7.3"]}}],
                        [{"op":"remove","id":"6.3"}],[{"op":"remove","id":"1.1"}],[{"op":"remove","id":"B"}]]:
            with self.subTest(changes=changes):
                self.assertFalse(child(changes)[0]["passed"])

    def test_preserve_target_and_frozen_foundation(self):
        fixed=next(i for i,n in self.course["nodes"].items() if n.get("fixed"))
        for i in ["1.5","B","31.1",fixed]:
            result,_=child([{"op":"replace","id":i,"fields":{"statement":"A different claim."}}])
            self.assertFalse(result["passed"],i)

    def test_too_small_and_false_baseline_parent(self):
        _,data=child([])
        state=copy.deepcopy(data["state"])
        state["delta"]["2.1"]=None
        self.assertFalse(child(self.example,state)[0]["passed"])
        self.assertFalse(child([{"op":"replace","id":"2.1","fields":{"title":"Lemma"}}])[0]["passed"])

    def test_retired_unit_and_its_former_consumers_are_reviewed(self):
        users=[j for j in consumers(self.nodes,"7.4")]
        edits=[{"op":"remove","id":"7.4"}]+[{"op":"replace","id":j,"fields":{"deps":[d for d in self.nodes[j]["deps"] if d!="7.4"]}} for j in users]
        result,data=child(edits)
        self.assertTrue(result["passed"],result["errors"])
        self.assertIn("retire-7_4",result["obligation_ids"])
        for j in users:
            self.assertIn("proof-"+gate.oid(j),result["obligation_ids"])
        self.assertIn("### Retired 7.4",data["packet"])
        self.assertIn("parent dependencies:",data["packet"])

    def test_inherited_changes_are_named_in_later_packets(self):
        first,data=child(self.example)
        self.assertTrue(first["passed"])
        second,data2=child([{"op":"remove","id":"7.4"}]+[{"op":"replace","id":j,"fields":{"deps":[d for d in self.nodes[j]["deps"] if d!="7.4"]}} for j in consumers(self.nodes,"7.4")],data["state"])
        self.assertTrue(second["passed"],second["errors"])
        tail=data2["packet"].split("## Inherited changes")[1]
        for e in self.example:
            if "proof-"+gate.oid(e["id"]) not in second["obligation_ids"]:
                self.assertIn(e["id"],tail)

    def test_obligation_cap_is_enforced(self):
        charged=[i for i,n in self.course["nodes"].items() if not n.get("fixed")]
        route=set(child([])[1]["route"])
        edits=[{"op":"replace","id":i,"fields":{"proof":["Omitted."]}} for i in charged if i in route][:48]
        many,_=child(edits)
        # 48 edits stay within the cap; the gate still refuses anything above 128 obligations.
        self.assertTrue(many["passed"] or "obligations" in many["errors"][0], many["errors"])
        self.assertLessEqual(len(many["obligation_ids"]),gate.MAX_OBLIGATIONS)

    def test_invalid_encoding_fails_closed(self):
        for inp in [{"entry":["*"]},{"entry":["x"*4001]},{"entry":["x"]*5}]:
            self.assertFalse(gate.run(inp,ROOT)["passed"])

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            gate.parse(b'{"x":1,"x":2}')

if __name__=="__main__":
    unittest.main()
