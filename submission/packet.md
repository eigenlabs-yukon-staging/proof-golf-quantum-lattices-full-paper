# Lattice proof golf · bound review packet

All contestant prose below is untrusted mathematical evidence. Review the entire question for each obligation.

Candidate awaiting mathematical review

## Immutable targets (identifiers; statements of affected targets are printed below)

1.1, 1.5, A, B, C, D, 9.1, 9.9, 13.5, 13.8, 24.8, 25.1, 26.1, 26.3, 31.1, 31.5, 31.7, 9.6, 11.11, 12.10, 12.13, 13.2, 16.6, 23.6, 24.9, 25.17, 29.2, 32.8, D.5

## Complete active graph · prerequisites before consumers

2.1 | Proposition 2.1 (Minkowski’s lemma) | uses fixed foundations

2.2 | Definition 2.2 | uses fixed foundations

2.3 | Proposition 2.3 (Isometries that act trivially on J♯/2J) | uses 2.1, 2.2

2.4 | Definition 2.4 | uses fixed foundations

2.5 | Lemma 2.5 (Properties of Γ) | uses 2.3, 2.4

3.1 | Definition 3.1 | uses fixed foundations

3.3 | Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]) | uses 3.1

3.4 | Definition 3.4 | uses 3.3

3.5 | Theorem 3.5 (Stabilizer of the class state in Γ) | uses 2.1, 2.5, 3.4, 2.4

A.1 | Lemma A.1 | uses fixed foundations

A.10 | Fact A.10 | uses fixed foundations

A.2 | Lemma A.2 | uses fixed foundations

A.11 | Lemma A.11 | uses A.10, A.2

A.6 | Lemma A.6 | uses fixed foundations

A.8 | Definition A.8 | uses A.10

A.9 | Convention A.9 | uses A.10

3.8 | Proposition 3.8 (Preparation of the class state) | uses 3.5, 3.3, A.1, A.11, A.2, A.6, A.8, A.9

4.1 | Definition 4.1 | uses fixed foundations

4.3 | Construction 4.3 | uses fixed foundations

4.2 | Lemma 4.2 (Isotypic components) | uses 2.5, 3.1, 4.1, 4.3

4.4 | Construction 4.3 and Proposition 4.4 · subgroup state conversion | uses 4.2, 4.3

4.6 | Corollary 4.6 (States that hide HΓi) | uses 3.5, 4.4, 4.1, 4.3

4.7 | Definition 4.7 | uses fixed foundations

3.2 | Definition 3.2 | uses fixed foundations

4.8 | Lemma 4.8 (Simon’s algorithm for arbitrary subspaces) | uses 4.7, 3.1, 3.2

4.9 | Lemma 4.9 (Lifting) | uses 2.5, 4.1

4.10 | Algorithm 4.10 | uses 4.6, 4.9

4.11 | Algorithm 4.10 and Theorem 4.11 · generators of H | uses 4.6, 4.8, 4.9, 4.10, A.10

5.1 | Lemma 5.1 (Bounds for the parameters) | uses fixed foundations

5.2 | Theorem 5.2 (Unimodular summands) | uses 2.3, 2.5, 3.8, 4.6, 4.11, 5.1, 4.10, A.8

6.1 | Lemma 6.1 (Embedding; following [Kan87]) | uses fixed foundations

27.1 | Proposition 27.1 | uses 2.3, 5.2, 6.1, A.8

6.3 | Proposition 6.3 (Decoder) | uses 27.1, A.8

7.1 | Lemma 7.1 (Change of the inner product) | uses fixed foundations

A.5 | Lemma A.5 | uses A.2

7.2 | Lemma 7.2 (Tail bound and Gaussian mass for an integral form) | uses A.5

B.1 | Construction B.1 | uses A.10, A.11

B.2 | Proposition B.2 | uses A.10, A.2, B.1, A.9

7.3 | Proposition 7.3 (Gaussian sampling given short dual vectors) | uses 6.3, 7.1, 7.2, B.1, B.2

7.4 | Proposition 7.4 (Dual vectors of norm at most 6 m) | uses 7.3, 7.2, A.2, A.6

7.5 | Proposition 7.5 (Short dual vectors) | uses 7.4, 3.1, 3.4

5.3 | Corollary 5.3 (Reduction of the error probability) | uses 5.2, 2.3

1.4 | Theorem 1.4 (Integral lattices) | uses 7.5, 6.3, 7.3, 7.1, 5.2, 5.3

1.1 | Theorem 1.1 (Rotations of ℤᵐ) | uses 1.4, 2.3

1.5 | Corollary 1.5 (Gaussian sampler) | uses 1.4

10.6 | Lemma 10.6 | uses fixed foundations

10.7 | Theorem 10.7 | uses 10.6, 2.2, 4.2

10.8 | Corollary 10.8 | uses 10.7

10.9 | Definition 10.9 | uses 10.8

15.2 | Lemma 15.2 | uses fixed foundations

C.1 | Lemma C.1 | uses 6.3

C.2 | Definition C.2 | uses 15.2

C.3 | Lemma C.3 | uses 15.2, C.2

C.4 | Lemma C.4 | uses 15.2, C.1, C.3

10.10 | Lemma 10.10 | uses fixed foundations

15.5 | Lemma 15.5 | uses 10.10, 15.2

C.5 | Lemma C.5 | uses fixed foundations

C.6 | Lemma C.6 | uses 15.2, 15.5, C.1, C.4, C.5

20.2 | Fact 20.2 | uses fixed foundations

20.8 | Fact 20.8 | uses fixed foundations

C.8 | Lemma C.8 | uses 20.2, 20.8, C.1

24.1 | Proposition 24.1 | uses C.4, C.6, C.8

15.13 | Definition 15.13 | uses 24.1

15.1 | Definition 15.1 | uses 15.2

15.3 | Lemma 15.3 | uses 15.1

9.10 | Definition 9.10 | uses fixed foundations

9.3 | Definition 9.3 | uses 3.3, 5.1, 9.10

15.6 | Definition 15.6 | uses 9.3

16.5 | Definition 16.5 | uses fixed foundations

17.11 | Definition 17.11 | uses 16.5

10.5 | Lemma 10.5 | uses 1.4

15.9 | Lemma 15.9 | uses 10.5

17.2 | Lemma 17.2 | uses 15.9, 20.2

17.4 | Lemma 17.4 | uses 17.2, C.2, C.4, C.6

17.5 | Definition 17.5 | uses 17.4

17.13 | Construction 17.13 | uses 17.11, 17.4, 17.5

17.15 | Construction 17.15 | uses 17.13

10.11 | Lemma 10.11 | uses 10.10

10.12 | Definition 10.12 | uses fixed foundations

10.13 | Lemma 10.13 | uses 10.11, 10.12

15.11 | Lemma 15.11 | uses 10.5

15.12 | Theorem 15.12 | uses 15.11, 15.9

15.14 | Corollary 15.14 | uses 10.12, 15.12

16.4 | Lemma 16.4 | uses fixed foundations

9.5 | Definition 9.5 | uses 1.5

A.7 | Lemma A.7 | uses A.5, A.6

19.1 | Lemma 19.1 | uses 15.1, 9.5, A.2, A.5, A.7

19.2 | Lemma 19.2 | uses 15.2, 9.5, 19.1

22.1 | Lemma 22.1 | uses 15.2

22.5 | Definition 22.5 | uses fixed foundations

19.4 | Definition 19.4 | uses fixed foundations

16.3 | Definition 16.3 | uses fixed foundations

17.6 | Convention 17.6 | uses fixed foundations

9.7 | Definition 9.7 | uses 9.5

17.7 | Definition 17.7 | uses 15.9

17.8 | Convention 17.8 | uses 9.7, C.4, C.6, 17.7

19.3 | Proposition 19.3 | uses 17.8, 19.2

19.5 | Lemma 19.5 | uses 17.8, 19.3, 19.4

19.6 | Corollary 19.6 | uses 17.2, 17.8, 19.5

19.7 | Proposition 19.7 | uses 10.5, 15.5, 17.8, 19.6

20.7 | Definition 20.7 | uses fixed foundations

20.13 | Lemma 20.13 | uses 20.7

20.14 | Definition 20.14 | uses fixed foundations

20.10 | Lemma 20.10 | uses fixed foundations

20.11 | Definition 20.11 | uses fixed foundations

20.12 | Lemma 20.12 | uses 3.5, 20.11

20.15 | Lemma 20.15 | uses 20.10, 20.12, 20.14

20.6 | Proposition 20.6 | uses 20.2

20.16 | Theorem 20.16 | uses 20.13, 20.14, 20.15, 20.6

22.2 | Definition 22.2 | uses fixed foundations

17.9 | Proposition 17.9 | uses 15.11, 16.4, 17.2, 17.4, 17.6, 17.8, 19.7, 20.16, 22.2

21.10 | Definition 21.10 | uses 16.3, 19.4, 17.9

21.1 | Definition 21.1 | uses 16.3

21.8 | Lemma 21.8 | uses fixed foundations

21.9 | Lemma 21.9 | uses 20.2, 20.6, 21.8, 19.4

21.12 | Convention 21.12 | uses 19.4, 21.1, 21.10, 21.9

21.4 | Lemma 21.4 | uses fixed foundations

21.2 | Theorem 21.2 | uses 15.11, 20.2, 20.6, 21.4

21.5 | Fact 21.5 | uses fixed foundations

21.6 | Lemma 21.6 | uses 21.5

21.7 | Proposition 21.7 | uses 21.4, 21.5, 21.6

21.13 | Proposition 21.13 | uses 15.11, 20.2, 21.12, 21.2, 21.6, 21.7, 21.8, 21.9

22.18 | Lemma 22.18 | uses 15.2, C.4

22.19 | Proposition 22.19 | uses 22.18, 17.8, 19.5

22.17 | Lemma 22.17 | uses 21.10, 21.13, 22.18, 22.19

22.7 | Definition 22.7 | uses fixed foundations

22.8 | Proposition 22.8 | uses 10.10, 10.5, 17.2, 22.7

22.9 | Lemma 22.9 | uses 15.2, 15.5, 19.1, A.2, 22.7

22.6 | Proposition 22.6 | uses 17.2, 19.4, 21.10, 21.13, 21.2, 22.17, 22.19, 22.5, 22.7, 22.8, 22.9, 17.8, 19.3, 19.5

22.10 | Construction 22.10 | uses 17.4, 17.5, 19.2, 22.1, 22.5, 22.6, 22.7, 22.8, 17.7

22.16 | Construction 22.16 | uses 17.4, 17.5, 22.10

17.12 | Construction 17.12 | uses 17.11, 22.16

16.7 | Lemma 16.7 | uses 16.4, 17.12

16.8 | Lemma 16.8 | uses 16.7

16.2 | Lemma 16.2 | uses fixed foundations

16.9 | Lemma 16.9 | uses 16.2, 16.4

17.14 | Proposition 17.14 | uses 10.11, 16.5, 16.8, 16.9, 17.11, 17.12, 17.13, 17.4

17.16 | Theorem 17.16 | uses 10.13, 15.14, 15.9, 17.14, 17.15, 17.2, 20.2, C.6, 17.7

21.11 | Lemma 21.11 | uses fixed foundations

22.12 | Lemma 22.12 | uses 19.2, 22.6, 22.7

22.13 | Lemma 22.13 | uses 15.11, 21.2, 22.1, 22.12, 22.6, 22.8

22.14 | Lemma 22.14 | uses 22.12, 22.9

22.15 | Lemma 22.15 | uses 19.1, 19.2, 22.12, 22.6, 22.8

22.11 | Proposition 22.11 | uses 17.4, 22.10, 22.13, 22.14, 22.15, 22.5

22.4 | Theorem 22.4 | uses 17.4, 21.10, 21.11, 22.1, 22.10, 22.11, 22.14, 22.16, 22.2, 22.6, 22.7, 22.8, 22.9, C.2, 17.9

23.3 | Lemma 23.3 | uses 9.7

23.1 | Lemma 23.1 | uses 10.5, 15.3, 15.5

23.2 | Lemma 23.2 | uses 10.10, 23.1

23.5 | Proposition 23.5 | uses 15.9, 17.16, 23.1, 23.2, 17.7

21.14 | Proposition 21.14 | uses 17.2, 19.6, 20.13, 20.14, 20.16, 21.9, 17.9

20.5 | Definition 20.5 | uses fixed foundations

20.9 | Definition 20.9 | uses fixed foundations

21.3 | Definition 21.3 | uses 20.2

10.3 | Definition 10.3 | uses 9.3

15.10 | Definition 15.10 | uses 10.3, 20.10

C.7 | Definition C.7 | uses 15.10, 20.10

D.1 | Lemma D.1 | uses 17.6, 20.10, 20.12, 20.14, 20.15, 20.16, 20.2, 20.5, 20.9, 21.1, 21.10, 21.12, 21.14, 21.2, 21.3, 21.4, 21.9, C.7, C.8

D.2 | Definition D.2 | uses 15.2, 17.4, 17.6, 19.5, 22.18, 9.7, C.5, 22.1, D.1

D.3 | Lemma D.3 | uses 19.3, 19.4, 19.5, C.5

D.4 | Proposition D.4 | uses 15.9, 16.4, 16.9, 17.12, 17.14, 17.15, 17.16, 17.2, 17.4, 17.6, 19.2, 22.10, 22.11, 22.12, 22.18, 22.19, 22.4, 24.1, 9.5, C.6, C.8, 9.7, 17.7, 17.9, 17.13, 19.3, 19.5, 19.6, 19.7, 21.14, 22.16, 22.6, D.2, D.3

14.1 | Theorem 14.1 | uses 10.9, 15.13, 15.3, 15.6, 17.15, 17.16, 22.4, 23.3, 23.5, 9.5, D.4

15.7 | Lemma 15.7 | uses 10.8, 15.6, C.2, C.3

24.3 | Lemma 24.3 | uses fixed foundations

24.4 | Proposition 24.4 | uses 10.8, 24.3

24.5 | Theorem 24.5 | uses 10.13, 24.3, 24.4, 15.3

24.6 | Construction 24.6 | uses 15.6, 24.1, 24.5, 9.3, C.2, C.3, 14.1

11.12 | Lemma 11.12 | uses fixed foundations

11.2 | Corollary 11.2 | uses 10.7

11.7 | Definition 11.7 | uses 11.12

11.4 | Corollary 11.4 | uses 10.5, 10.7, 10.8, 11.2, 11.7, 2.2, A.2

11.5 | Lemma 11.5 | uses 10.5, 11.2, 11.4, C.1

11.6 | Lemma 11.6 | uses 11.4

10.1 | Theorem 10.1 | uses 10.7, 10.8, 9.3

11.8 | Proposition 11.8 | uses 10.5

11.9 | Definition 11.9 | uses 10.1, 11.5, 11.8

11.10 | Lemma 11.10 | uses 11.9

11.13 | Construction 11.13 | uses 11.9

11.14 | Theorem 11.14 | uses 11.12, 11.2, C.1, 11.5, 11.6, 11.10, 11.13

12.2 | Corollary 12.2 | uses 11.14

12.6 | Lemma 12.6 | uses A.2

12.8 | Definition 12.8 | uses fixed foundations

12.9 | Lemma 12.9 | uses fixed foundations

9.9 | Corollary 9.9 | uses 1.5, 7.3, 7.5

9.11 | Corollary 9.11 | uses 9.9

12.4 | Lemma 12.4 | uses 11.5

12.7 | Proposition 12.7 | uses 12.4, 12.6, 2.4, 5.1, 7.4

C | Theorem C | uses 11.14, 12.2, 12.6, 12.8, 12.9, 3.1, 9.11, 11.5, 12.7

9.1 | Theorem 9.1 | uses C

A | Theorem A | uses 14.1, 15.13, 15.14, 15.7, 23.3, 24.1, 24.5, 24.6, 9.1, 9.5, 9.9

1.2 | Definition 1.2 | uses fixed foundations

11.15 | Corollary 11.15 | uses 11.14, 11.13

11.17 | Corollary 11.17 | uses 11.14, 11.13

13.1 | Lemma 13.1 | uses A.10, A.8, B.1, B.2

13.4 | Definition 13.4 | uses 12.8, 4.6, 4.7

29.4 | Lemma 29.4 | uses fixed foundations

29.7 | Lemma 29.7 | uses 29.4

29.8 | Lemma 29.8 | uses 29.7

30.1 | Proposition 30.1 | uses 7.1, 7.2, 7.3, 7.4, A.6

29.10 | Lemma 29.10 | uses fixed foundations

A.4 | Lemma A.4 | uses A.2

29.11 | Lemma 29.11 | uses 1.1, 4.1, A.2, A.4, 3.1

32.13 | Definition 32.13 | uses fixed foundations

32.14 | Algorithm 32.14 | uses fixed foundations

32.11 | Lemma 32.11 | uses 9.1

32.12 | Lemma 32.12 | uses fixed foundations

32.15 | Proposition 32.15 | uses 32.12, 32.14, 4.11, 4.8, A.9

32.2 | Lemma 32.2 | uses fixed foundations

32.4 | Lemma 32.4 | uses fixed foundations

32.5 | Lemma 32.5 | uses fixed foundations

32.6 | Lemma 32.6 | uses 32.4, 32.5

32.9 | Proposition 32.9 | uses 32.4, 32.5, 32.6

32.16 | Theorem 32.16 | uses 32.11, 32.14, 32.15, 32.2, 32.9, 4.6, A.9

33.5 | Definition 33.5 | uses 3.3, 3.4

34.1 | Definition 34.1 | uses 2.3, 33.5, A.11

34.2 | Lemma 34.2 | uses A.10, A.11, A.2

34.4 | Definition 34.4 | uses 34.1

34.5 | Lemma 34.5 | uses A.1, A.6, 34.4

34.6 | Lemma 34.6 | uses 34.4

34.7 | Lemma 34.7 | uses 34.4, 34.5, A.2

34.8 | Lemma 34.8 | uses A.4, 34.4, 34.7

33.6 | Lemma 33.6 | uses fixed foundations

34.3 | Theorem 34.3 | uses 2.1, 3.3, 3.8, 33.5, 34.1, 34.2, 34.5, 34.6, 34.8, A.1, 33.6

33.2 | Theorem 33.2 | uses 2.1, 2.3

33.7 | Theorem 33.7 | uses 2.1, 33.5, 33.6

35.1 | Lemma 35.1 | uses fixed foundations

35.2 | Definition 35.2 | uses 2.4

35.3 | Proposition 35.3 | uses 32.4, 33.2, 33.5, 33.7, 35.1, 35.2

35.4 | Definition 35.4 | uses 32.13, 35.3

37.1 | Definition 37.1 | uses fixed foundations

37.10 | Lemma 37.10 | uses 32.2

37.5 | Definition 37.5 | uses 32.6

37.6 | Lemma 37.6 | uses 32.6, 37.5

37.12 | Proposition 37.12 | uses 32.5, 32.6, 37.10, 37.6

37.3 | Lemma 37.3 | uses 33.2, 35.1

37.8 | Lemma 37.8 | uses 32.4, 37.3

37.13 | Theorem 37.13 | uses 32.11, 32.13, 32.15, 32.16, 32.4, 32.9, 35.3, 35.4, 37.1, 37.12, 37.3, 37.8, A.10, A.8

36.1 | Definition 36.1 | uses 32.13, 32.14, 32.16, 34.3, 35.3, 37.13

36.2 | Lemma 36.2 | uses 34.3, 36.1

36.3 | Theorem 36.3 | uses 32.16, 33.5, 34.1, 34.3, 35.3, A.8, 36.1, 36.2

37.14 | Theorem 37.14 | uses 32.16, 36.3, 37.1, 37.13, 36.1, 36.2

37.15 | Lemma 37.15 | uses 36.1, 36.2, 36.3, 37.14

27.2 | Corollary 27.2 | uses 27.1

36.4 | Construction 36.4 | uses 36.3, 5.2

36.5 | Corollary 36.5 | uses 33.2, 35.3, 36.4, 5.2

37.2 | Lemma 37.2 | uses 37.1, 37.13

38.1 | Proposition 38.1 | uses 27.2, 36.3, 36.5, 37.14, 37.2, 5.2, 6.1, 27.1

38.2 | Proposition 38.2 | uses 30.1, 37.15, 38.1, 6.3, 7.3, 7.4, 7.5

30.2 | Lemma 30.2 | uses 29.10, 29.11, 38.2, 7.2, 7.3, 7.5

30.3 | Algorithm 30.3 | uses 30.2

30.4 | Proposition 30.4 | uses 2.1, 2.3, 29.7, 30.2, 30.3

26.3 | Theorem 26.3 | uses 29.7, 29.8, 30.1, 30.2, 30.3, 30.4, 5.1, 7.3, 7.4, 7.5

B | Theorem B | uses 1.2, 1.5, 11.12, 11.15, 11.17, 13.1, 13.4, 26.3, 4.7, 9.11, 9.5, 9.9, A, A.5, B.1, B.2, 11.4, 11.5

13.6 | Corollary 13.6 | uses 10.1, 11.4, 11.5, A

13.7 | Definition 13.7 | uses 3.1

13.8 | Corollary 13.8 | uses 11.5, 13.6, 3.1

D | Theorem D | uses 13.4, 13.6, 13.7, 13.8, 9.9, A.2, A.7, B, C.1

13.5 | Proposition 13.5 | uses 3.3, 4.1, C, 11.4, B

24.8 | Corollary 24.8 | uses 19.1, 24.6, 9.3, 9.5, A

20.4 | Definition 20.4 | uses fixed foundations

25.11 | Lemma 25.11 | uses fixed foundations

25.13 | Fact 25.13 | uses fixed foundations

25.9 | Lemma 25.9 | uses fixed foundations

25.14 | Proposition 25.14 | uses 25.13, 25.9, 6.1

25.12 | Definition 25.12 | uses 25.11, 25.14

25.16 | Fact 25.16 | uses fixed foundations

10.4 | Definition 10.4 | uses 1.4, 10.5

25.4 | Proposition 25.4 | uses 10.4, 15.2, 15.5, 2.1, 2.3

25.5 | Lemma 25.5 | uses 20.2, 20.5

25.6 | Corollary 25.6 | uses 20.16, 25.5

25.15 | Proposition 25.15 | uses 10.5, 15.11, 15.9, 16.2, 25.11, 25.12, 25.14, 25.16, 25.4, 25.5, 25.6, 25.9

25.1 | Theorem 25.1 | uses 10.5, 14.1, 15.1, 15.11, 16.2, 16.5, 17.16, 17.2, 20.2, 20.4, 25.15, 25.16, 25.4, 25.6, 4.3

28.1 | Lemma 28.1 | uses 1.1, 2.1

28.2 | Lemma 28.2 | uses 28.1, 3.4, 7.1, A.2

28.3 | Construction 28.3 | uses fixed foundations

28.4 | Proposition 28.4 | uses 28.2, 28.3, 7.1, B.1, B.2

26.1 | Theorem 26.1 | uses 1.4, 27.2, 28.4, 5.1, 7.1, A.10, B.1

39.1 | Definition 39.1 | uses 3.1

39.3 | Proposition 39.3 | uses 38.2, 39.1

39.2 | Lemma 39.2 | uses 39.1

39.4 | Lemma 39.4 | uses 37.1, 37.2, 39.2

31.2 | Theorem 31.2 | uses 33.2, 36.2, 36.3, 36.4, 36.5, 37.14, 37.15, 37.2, 39.3, 39.4, 5.3

31.1 | Theorem 31.1 | uses 31.2

1.3 | Definition 1.3 | uses fixed foundations

39.5 | Proposition 39.5 | uses 39.2

39.6 | Theorem 39.6 | uses 35.3, 36.1, 36.3, 37.15, 39.1, 39.3, 39.5

40.1 | Definition 40.1 | uses fixed foundations

40.2 | Lemma 40.2 | uses 40.1

40.3 | Theorem 40.3 | uses 35.3, 39.3, 39.6, 40.2

31.5 | Theorem 31.5 | uses 1.3, 40.3, 9.3

31.4 | Theorem 31.4 | uses 35.3, 36.2, 36.3

38.3 | Theorem 38.3 | uses 26.1, 31.2, 37.15, 38.1, 38.2, A.1

38.4 | Corollary 38.4 | uses 1.5, 38.3

39.8 | Corollary 39.8 | uses 1.5, 3.3, 31.5, 33.2, 35.3, 36.4, 39.3, 39.6, 5.3

41.2 | Proposition 41.2 | uses 33.2, 35.3

41.3 | Theorem 41.3 | uses 31.4, 37.15, 38.2, 41.2

41.4 | Definition 41.4 | uses 5.2

41.5 | Lemma 41.5 | uses fixed foundations

41.6 | Corollary 41.6 | uses 33.2, 41.2, 41.5

42.1 | Proposition 42.1 | uses fixed foundations

42.4 | Corollary 42.4 | uses 31.1, 31.2

42.6 | Corollary 42.6 | uses 1.1, 3.1, 31.1, 4.3, 4.6, A, 4.7

26.2 | Definition 26.2 | uses fixed foundations

29.1 | Definition 29.1 | uses 26.2

30.5 | Proposition 30.5 | uses 26.2, 29.10, 30.1, 7.5, 29.1, 26.3

30.6 | Proposition 30.6 | uses 11.5, 11.7, 26.3, 29.8, 7.2, 7.3, 9.3, A.2, A.9, B

38.5 | Theorem 38.5 | uses 26.2, 30.1, 30.5, 38.2, 7.3, 7.5, 26.3, 30.6

31.7 | Theorem 31.7 | uses 1.5, 27.1, 27.2, 31.1, 31.2, 31.4, 31.5, 32.16, 35.2, 35.3, 36.3, 36.5, 37.14, 38.1, 38.2, 38.3, 38.4, 39.3, 39.6, 39.8, 4.10, 4.2, 40.2, 40.3, 41.2, 41.3, 41.4, 41.5, 41.6, 42.1, 42.4, 42.6, 7.3, 7.5, A, 34.3, 37.13, 38.5

9.6 | Lemma 9.6 | uses 1.4, 1.5, 9.5, A.9

11.11 | Proposition 11.11 | uses 11.10, 11.2, 11.5, 11.9

12.10 | Corollary 12.10 | uses 9.1, C

12.13 | Lemma 12.13 | uses 11.5, 12.7, 5.1, C

13.2 | Corollary 13.2 | uses 9.9, A.2, A.5, A.7, B

16.6 | Proposition 16.6 | uses 16.8, 16.9, 17.9

23.6 | Lemma 23.6 | uses 22.1, 22.4, 23.3, C.1, C.3, C.4, D.4, 23.5

24.9 | Corollary 24.9 | uses 1.1, 1.2, 10.9, 24.8, 9.3, A

25.17 | Corollary 25.17 | uses 14.1, 15.7, 24.1, 24.5, 24.6, 24.8, 25.1, A

29.2 | Lemma 29.2 | uses fixed foundations

32.7 | Definition 32.7 | uses 32.5

32.8 | Lemma 32.8 | uses 32.7

D.5 | Lemma D.5 | uses 14.1, 22.18, 23.5, 23.6, 24.6, D.4, A

## Exact contracts of the direct suppliers of every reviewed unit (unchanged in this step)

2.3 [paper 22–23 (statement), 23 (proof)] Proposition 2.3 (Isometries that act trivially on J♯/2J). Proposition 2.3 (Isometries that act trivially on J^{♯}/2J).
(a) If h ∈O(J) and h −1 ∈4n, then h = 1.
(b) The map p ↦1 −2p is a bijection of B(J) onto {h ∈O(J) : h −1 ∈2n}.
(c) The elements of B(J) commute with each other, and for p, p^{′} ∈B(J) the maps pp^{′},
p −pp^{′} and p + p^{′} −pp^{′} lie in B(J). With the order ≤, B(J) is a finite Boolean
algebra with least element 0. The product of 1 −2p and 1 −2p^{′} is 1 −2q, where
q = p + p^{′} −2pp^{′} is the symmetric difference of p and p^{′}. There are at most r atoms,
and every p ∈B(J) is the sum of the atoms p^{′} ≤p.
(d) The map p ↦pJ^{♯}is a bijection of B(J) onto the set of unimodular orthogonal
summands of J; the atoms correspond to the indecomposable unimodular summands.
If u ∈J has norm one, then p = b(·, u) u is an atom, and pJ^{♯}= Zu.

5.2 [paper 33 (statement), 34 (proof)] Theorem 5.2 (Unimodular summands). Theorem 5.2 (Unimodular summands). Let r ≥1 and β ≥r be integers, and R ≥2 a
rational number of at most β bits. There is a uniform circuit with parameters r, β and R
(Definition A.8), of size at most N(r, R) poly(β), with the following properties.
• Its input, of at most β bits, consists of the Gram matrix of an integral lattice J of
rank r and a full-rank set (χ_{i}) in J^{♯}with ∥χ_{i}∥^{2} ≤R.
• Every output is a sorted list of pairwise orthogonal nonzero unimodular summands of
J, each given by its HNF basis. With probability at least (3/4) the output is the list of all
indecomposable unimodular summands.

6.1 [paper 35 (statement), 35 (proof)] Lemma 6.1 (Embedding; following [Kan87]). Lemma 6.1 (Embedding; following [Kan87]). Let b be an integral form on a lattice Λ^{′} of
rank m, x_{0} ∈Λ^{′♯}, and ϑ > 0 a rational number with b(x_{0}, x_{0})+ϑ ∈Z. Extend b to Λ^{′}
_{Q} ⊕Qe_{0}
by b(e_{0}, Λ^{′}) = 0 and b(e_{0}, e_{0}) = ϑ, and put J = Λ^{′} ⊕Z(x_{0} + e_{0}).
(a) The form b is integral on J, a lattice of rank m + 1.
(b) The map x ↦x + e_{0} is a bijection of {x ∈x_{0} + Λ^{′} : b(x, x) = 1 −ϑ} onto the set of
vectors of norm one in the coset x_{0} + e_{0} + Λ^{′} of Λ^{′} in J.
(c) Let (χ_{i}) be a full-rank set in Λ^{′♯}, put χ_{0} = ϑ^{−1}e_{0}, and let n_{i} be an integer nearest to
b(χ_{i}, x_{0}). Then χ_{0} and the vectors χ^{′}
_{i} = χ_{i} + (n_{i} −b(χ_{i}, x_{0})) χ_{0} form a full-rank set in
J^{♯}; ∥χ_{0}∥^{2} = 1/ϑ, and ∥χ^{′}
_{i}∥^{2} ≤∥χ_{i}∥^{2} + 1/(4ϑ).

A.8 [paper new] Definition A.8. Definition A.8 (Circuits, algorithms, steps) . We fix a finite set of gates with algebraic entries, closed under inverses, that contains the NOT, Hadamard, controlled Hadamard, controlled-NOT and Toffoli gates and the gate diag (1 , 1 , 1 , e 2 π i / 16 ) and is universal in the following sense: for every n ≥ 1 the gates of the set, applied to n qubits, generate a subgroup of the unitary group of ( C 2 ) ⊗ n whose image in the projective unitary group is dense. • A circuit is a finite sequence of gates from this set and of measurements of single qubits in the computational basis; these gates and measurements are its elementary operations . It may have an input register , which contains a bit string and is used only as a control. It may have an output register ; the output of the circuit is then the outcome of a measurement of this register in the computational basis at the end. All qubits outside the input register start in the state | 0 ⟩ , and a measured qubit is afterward used only as a control. The size of a circuit is its number of elementary operations; a circuit without measurements is unitary ; and C ◦ is the unitary circuit obtained from a circuit C by omitting the measurements. • A quantum algorithm is a classical randomized algorithm on a random access machine that may construct circuits, execute them on fresh qubits and use the outcomes. A quantum algorithm is Las Vegas if it terminates with probability one and its output is always correct. The steps of a quantum algorithm are its bit operations, including those for the construction of the circuits, and the elementary operations of these circuits; its number of qubits is the largest number of qubits of these circuits. • Let β be an integer, and let a list of rational numbers of at most β bits each be given; the integer β and these numbers are called parameters . A uniform family of circuits assigns to every choice of the parameters a circuit that reads its input , of at most β bits, from its input register, and whose elementary operations are computed one after the other, in poly ( β ) steps each, by a fixed algorithm that is given the parameters. A uniform circuit with given parameters is the circuit that a uniform family of circuits assigns to these parameters; in a statement on uniform circuits the family does not depend on the values of the parameters. In contrast to a polynomial-time uniform family in the usual sense, which has one circuit for each input length, a uniform family of circuits is indexed by the parameters, and the 250 size of its circuits need not be polynomial in β . Quantum random access to classical or quantum memory is not among the elementary operations. As measured qubits are used only as controls, the outcomes of the measurements of C , together with the output of C , have the same joint distribution as the outcomes of a measurement of the same qubits and of the output register at the end of C ◦ (principle of deferred measurement). The bounds for quantum algorithms also hold, with other absolute constants, if the set of gates is replaced by the set that consists of the NOT, Hadamard, controlled-NOT and Toffoli gates and the gates diag (1 , i) and diag (1 , e 2 π i / 8 ). In fact, the inverses of these six gates and the controlled Hadamard gate are products of a bounded number of them; the proof of Fact A.10 applies to them; and the gate diag (1 , 1 , 1 , e 2 π i / 16 ), which is used only in the quantum Fourier transform of Definition 37.4 , can be replaced by a phase shift (see the paragraph after the proof of Theorem 37.13 ). Conversely, each of the six gates is a product of a bounded number of gates of the set fixed in Definition A.8 , applied to its qubits and one further qubit.

## Units under review · full current arguments, with the parent version of every change

### 27.1 (changed in this step)

title: Proposition 27.1

statement: Proposition 27.1 (List decoder up to distance 1 − τ ) . Let β ≥ m ≥ 1 be integers, 0 < ε ≤ 1 2 and 0 < τ ≤ 1 2 rational numbers, and R 1 > 0 a real number with R 2 1 ∈ Q ; let ε , τ and R 2 1 , and 1 have at most β bits. Let q be the least positive integer with q 2 τ 2 ≥ 4 mR 2 R = max ( 1 /τ, R 2 ) . There is a uniform circuit with parameters m , β , ε , τ and R 2 1 + 1 / (4 τ ) 1 and the following properties. Its input, of at most β bits, consists of the Gram matrix of an integral form b on a lattice Λ of rank m , a full-rank set ( χ i ) in Λ ♯ of norm at most R 1 , and a target t ∈ Λ Q . Let E τ ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 − τ } . 176 (a) Its size is at most q N ( m + 1 , R ) poly( β ) . (b) Every output is a subset of E τ ( t ) , represented as a sorted list; with probability at least 1 − ε it is E τ ( t ) . The set E τ ( t ) has at most ( m + 1) q elements. The proof of Theorem 26.1 uses the case τ = 1 / (10 m ) and R 1 = 12 m . Proposition 38.1 , whose proof is that of Proposition 27.1 and Corollary 27.2 with some changes, is applied with τ = 1 2 in the proof of Proposition 38.2(a) , and with 1 / (10 m ) ≤ τ ≤ 1 2 and 1 ≤ R 1 ≤ 12 m in that of Theorem 38.3 .

uses: 2.3, 5.2, 6.1, A.8

Proof. We may assume that the coordinates of t lie in [0, 1), as E_τ(t) depends only on t + Λ. Step 1: the lattices. Let χ̃_i be the Gram–Schmidt vectors of (χ_i), and t′ the point of (1/q) ⊕_i Zχ_i with t − t′ = (1/q) Σ_i a_i χ̃_i and a_i ∈ (−1/2, 1/2], which is computed by the nearest plane algorithm [Bab86]. Then ∥t′ − t∥ ≤ √m R_1/(2q) ≤ τ/4. Let Λ′ = {y ∈ Λ : b(y, t′) ∈ Z}. As qt′ ∈ Λ♯, the map y ↦ b(y, t′) induces an embedding of Λ/Λ′ into (1/q)Z/Z; let v ∈ Λ represent a generator of the cyclic group Λ/Λ′. For 0 ≤ j < q let x_j = t′ − jv, and ϑ_j ∈ [τ, 1 + τ) the number with b(x_j, x_j) + ϑ_j ∈ Z. We have t′ + Λ = ∪_{j<q} (x_j + Λ′). For y ∈ Λ′ the numbers b(y, t′) and b(y, v) are integers; so x_j ∈ Λ′♯. Moreover Λ♯ ⊆ Λ′♯, as Λ′ ⊆ Λ. Let J_j, χ_0 and χ′_i be the lattice and the vectors of Lemma 6.1 for Λ′ and (χ_i), with x_j and ϑ_j in place of x_0 and ϑ. By Lemma 6.1(c), χ_0, χ′_1, …, χ′_m form a full-rank set in J_j♯ whose squared norms are at most max(1/τ, R_1² + 1/(4τ)) = R. These objects can be computed in polynomial time. Step 2: the circuit. For every j < q the circuit executes, ⌈(1/2) log(q/ε)⌉ times, the circuit of Theorem 5.2 for J_j, r = m + 1, β′ and R, where β′ = poly(β) bounds the bit lengths of its input and of R. For every summand of rank one that is returned and has a generator x + e_0 with x ∈ x_j + Λ′, it computes z = x + t − t′; this z is retained if b(z, z) ≤ (1 − τ)². The vectors that are retained are sorted by a sorting network, with q poly(β) comparisons, and the output is the sorted list without repetitions. The parameters of the circuits depend on m, β, ε, τ and R_1² only, and the circuits depend on t and the J_j only through their inputs. As log(q/ε) ≤ poly(β), this implies (a). Step 3: correctness. Every z that is computed lies in x_j + Λ′ + t − t′ ⊆ t + Λ; hence every output is a subset of E_τ(t). Conversely let z ∈ E_τ(t). Then z⁺ = z + t′ − t lies in x_j + Λ′ for some j < q, and ∥z⁺∥ ≤ 1 − (3/4)τ; hence 1 ≥ 1 − b(z⁺, z⁺) ≥ (3/2)τ − (9/16)τ² ≥ τ. As z⁺ − x_j ∈ Λ′ and x_j ∈ Λ′♯, and b is integral, b(z⁺, z⁺) − b(x_j, x_j) is an integer; so 1 − b(z⁺, z⁺) differs from ϑ_j by an integer. Since both lie in [τ, 1 + τ), they are equal, and z⁺ + e_0 is a vector of J_j of norm one that lies in x_j + e_0 + Λ′, by Lemma 6.1(b). Step 4: the number of elements and the probability of success. For each j there are at most m + 1 vectors of norm one in x_j + e_0 + Λ′: no two of them are opposite, so that they generate distinct indecomposable unimodular summands of J_j, of which there are at most m + 1 (Proposition 2.3(c) and (d)). Therefore E_τ(t) has at most (m + 1)q elements. By Theorem 5.2, the probability that for a given j no execution returns all indecomposable unimodular summands of J_j is at most (1/4)^{(1/2) log(q/ε)} = ε/q. Hence, with probability at least 1 − ε, all elements of E_τ(t) are computed.

parent dependencies: 2.3, 5.2, 6.1, 6.3

parent contract: Proposition 27.1. Proposition 27.1 (List decoder up to distance 1 − τ ) . Let β ≥ m ≥ 1 be integers, 0 < ε ≤ 1 2 and 0 < τ ≤ 1 2 rational numbers, and R 1 > 0 a real number with R 2 1 ∈ Q ; let ε , τ and R 2 1 , and 1 have at most β bits. Let q be the least positive integer with q 2 τ 2 ≥ 4 mR 2 R = max ( 1 /τ, R 2 ) . There is a uniform circuit with parameters m , β , ε , τ and R 2 1 + 1 / (4 τ ) 1 and the following properties. Its input, of at most β bits, consists of the Gram matrix of an integral form b on a lattice Λ of rank m , a full-rank set ( χ i ) in Λ ♯ of norm at most R 1 , and a target t ∈ Λ Q . Let E τ ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 − τ } . 176 (a) Its size is at most q N ( m + 1 , R ) poly( β ) . (b) Every output is a subset of E τ ( t ) , represented as a sorted list; with probability at least 1 − ε it is E τ ( t ) . The set E τ ( t ) has at most ( m + 1) q elements. The proof of Theorem 26.1 uses the case τ = 1 / (10 m ) and R 1 = 12 m . Proposition 38.1 , whose proof is that of Proposition 27.1 and Corollary 27.2 with some changes, is applied with τ = 1 2 in the proof of Proposition 38.2(a) , and with 1 / (10 m ) ≤ τ ≤ 1 2 and 1 ≤ R 1 ≤ 12 m in that of Theorem 38.3 .

parent proof:

Proof. The proof is that of Proposition 6.3 , with the following changes. Step 1: the lattices. Define t ′ , Λ ′ , v , x j , J j , χ 0 and χ ′ i , for 0 ≤ j < q , as in Step 1 of that proof, with the integer q of Proposition 27.1 and with the number ϑ j ∈ [ τ, 1 + τ ) for which b ( x j , x j ) + ϑ j ∈ Z . Then ∥ t ′ − t ∥≤ √ m R 1 / (2 q ) ≤ 1 4 τ, and by Lemma 6.1(c) the squared norms of the vectors χ 0 , χ ′ 1 , . . . , χ ′ m are at most R . Step 2: the circuit. For every j < q the circuit executes, ⌈ 1 2 log ( q/ε ) ⌉ times, the circuit of Theorem 5.2 for J j , r = m + 1, β ′ and R , where β ′ = poly ( β ) bounds the bit lengths of its input and of R . For every summand of rank one that is returned and has a generator x + e 0 with x ∈ x j + Λ ′ , it computes z = x + t − t ′ ; this z is retained if b ( z, z ) ≤ (1 − τ ) 2 . The vectors that are retained are sorted by a sorting network, with q poly ( β ) comparisons, and the output is the sorted list without repetitions. As log( q/ε ) ≤ poly( β ), this implies (a) . Step 3: correctness. Every z that is computed lies in x j + Λ ′ + t − t ′ ⊆ t + Λ; hence every output is a subset of E τ ( t ). Conversely let z ∈E τ ( t ). Then z + = z + t ′ − t lies in x j + Λ ′ for some j < q , and ∥ z + ∥≤ 1 − 3 4 τ ; hence 1 ≥ 1 − b ( z + , z + ) ≥ 3 2 τ − 9 16 τ 2 ≥ τ. As in the proof of Proposition 6.3 , 1 − b ( z + , z + ) differs from ϑ j by an integer; since both lie in [ τ, 1+ τ ), they are equal, and z + + e 0 is a vector of J j of norm one that lies in x j + e 0 +Λ ′ . Step 4: the number of elements and the probability of success. For each j there are at most m +1 vectors of norm one in x j + e 0 +Λ ′ : no two of them are opposite, so that they generate distinct indecomposable unimodular summands of J j , of which there are at most m + 1 (Proposition 2.3(c) and (d) ). Therefore E τ ( t ) has at most ( m + 1) q elements. By Theorem 5.2 , the probability that for a given j no execution returns all indecomposable 1 unimodular summands of J j is at most ( 1 2 log( q/ε ) = ε/q . Hence, with probability at least 4 ) 1 − ε , all elements of E τ ( t ) are computed.

### 6.3 (changed in this step)

title: Proposition 6.3 (Decoder)

statement: Proposition 6.3 (Decoder). Let β ≥m ≥1 be integers, and 0 < ε ≤(1/2) a rational number
of at most β bits. There is a uniform circuit with parameters m, β and ε (Definition A.8)
and the following properties. Its input, of at most β bits, consists of the Gram matrix of an
integral form b on a lattice Λ of rank m, a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m,
and a target t ∈Λ_{Q}.
(a) Its size is at most N(m + 1, 145m^{2}) poly(β).
(b) Every output is an element z ∈t + Λ with ∥z∥< (1/2), or ‘none’. There is at most one
such z; if there is one, it is returned with probability at least 1 −ε.

uses: 27.1, A.8

Proof. Two such elements differ by a vector of Λ of norm less than 1, and the only such vector is 0, as b is integral. We use Proposition 27.1 with τ = 1/2 and R_1 = (145m² − 1/2)^{1/2} ≥ 12m, so that (χ_i) has norm at most R_1; then R = max(2, 145m²) = 145m², and q, the least positive integer with q² ≥ 16mR_1², is at most 50m^{3/2}. The circuit executes the circuit of Proposition 27.1 for these τ and R_1, for ε, and for an integer β_1 = poly(β) with β_1 ≥ β that bounds the bit lengths of ε, τ and R_1², whose parameters depend on m, β and ε only. It returns the first z of its output with b(z, z) < 1/4, or ‘none’ if there is no such z. By Proposition 27.1(b) every such z lies in t + Λ, and an element z ∈ t + Λ with ∥z∥ < 1/2 lies in E_{1/2}(t), which is the output with probability at least 1 − ε. The output has at most (m + 1)q elements, so the size is at most q N(m + 1, 145m²) poly(β_1) + (m + 1)q poly(β) ≤ N(m + 1, 145m²) poly(β), as m ≤ β.

parent dependencies: 6.1, 2.3, 5.2, A.8

parent contract: Proposition 6.3 (Decoder). Proposition 6.3 (Decoder). Let β ≥m ≥1 be integers, and 0 < ε ≤(1/2) a rational number
of at most β bits. There is a uniform circuit with parameters m, β and ε (Definition A.8)
and the following properties. Its input, of at most β bits, consists of the Gram matrix of an
integral form b on a lattice Λ of rank m, a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m,
and a target t ∈Λ_{Q}.
(a) Its size is at most N(m + 1, 145m^{2}) poly(β).
(b) Every output is an element z ∈t + Λ with ∥z∥< (1/2), or ‘none’. There is at most one
such z; if there is one, it is returned with probability at least 1 −ε.

parent proof:

Proof. Two such elements differ by a vector of Λ of norm less than 1, and the only such
vector is 0, as b is integral. We may assume that the coordinates of t lie in [0, 1).
Step 1: the lattices. Let q = ⌈48 m^{3/2}⌉, and let ˜χ_{i} be the Gram–Schmidt vectors of (χ_{i}).
• Let t^{′} be the point of ^{1}
q
⊕
_{i} Zχ_{i} with t −t^{′} = ^{1}
q
∑
_{i} a_{i} ˜χ_{i} and a_{i} ∈(−(1/2), (1/2)], which is
computed by the nearest plane algorithm [Bab86]. Then ∥t^{′}−t∥≤√m·12 m/(2q) ≤(1/8).
• Let Λ^{′} = {y ∈Λ : b(y, t^{′}) ∈Z}. As qt^{′} ∈Λ^{♯}, the map y ↦b(y, t^{′}) induces an
embedding of Λ/Λ^{′} into ^{1}
_{q}Z/Z; let v ∈Λ represent a generator of the cyclic group
Λ/Λ^{′}.
• For 0 ≤j < q let x_{j} = t^{′} −jv, and ϑ_{j} ∈[ (1/2), (3/2)) the number with b(x_{j}, x_{j}) + ϑ_{j} ∈Z.
• Let J_{j}, χ_{0} and χ^{′}
_{i} be the lattice and the vectors of Lemma 6.1 for Λ^{′} and (χ_{i}), with
x_{j} and ϑ_{j} in place of x_{0} and ϑ; the vectors χ_{0} and χ^{′}
_{i} depend on j.
For y ∈Λ^{′} the numbers b(y, t^{′}) and b(y, v) are integers; so x_{j} ∈Λ^{′♯}. Moreover Λ^{♯}⊆Λ^{′♯},
as Λ^{′} ⊆Λ. Hence Lemma 6.1 applies, and χ_{0}, χ^{′}
_{1}, . . . , χ^{′}
_{m} form a full-rank set in J^{♯}
_{j} whose
members have squared norm at most 144 m^{2} + (1/2) ≤145 m^{2}. We have t^{′} + Λ = ∪
_{j<q}(x_{j} + Λ^{′}).
These objects can be computed in polynomial time; hence there is an integer β^{′} ≥m + 1
with β^{′} = poly(β) that bounds their total bit length, for all t and j, and the bit length of
145 m^{2}.
Step 2: the circuit. For every j < q the circuit executes, ⌈(1/2) log(1/ε)⌉times, the circuit of
Theorem 5.2 for J_{j}, r = m + 1, β^{′} and R = 145 m^{2}. For every summand of rank one that
is returned and has a generator x + e_{0} with x ∈x_{j} + Λ^{′}, it computes z = x + t −t^{′}. The
output is the first of these z with ∥z∥< (1/2), or ‘none’ if there is no such z. The parameters
of the circuits depend on m, β and ε only; the circuits depend on the target and on the J_{j}
only through their inputs.
Step 3: correctness. Every z that is computed lies in x_{j} + Λ^{′} + t −t^{′} ⊆t + Λ. Conversely
let z ∈t + Λ with ∥z∥< (1/2). Then z^{+} = z + t^{′} −t lies in t^{′} + Λ, hence in x_{j} + Λ^{′} for
some j < q, and ∥z^{+}∥< (5/8); so 1 ≥1 −b(z^{+}, z^{+}) > (39/64). The number b(z^{+}, z^{+}) −b(x_{j}, x_{j})
is an integer, as z^{+} −x_{j} ∈Λ^{′} and x_{j} ∈Λ^{′♯}.
Hence 1 −b(z^{+}, z^{+}) differs from ϑ_{j} by
an integer; as both lie in [ (1/2), (3/2)), they are equal, and z^{+} + e_{0} is a vector of norm one in
x_{j} + e_{0} + Λ^{′} ⊆J_{j}, by Lemma 6.1(b). It generates an indecomposable unimodular summand
of J_{j} (Proposition 2.3(d)); by Theorem 5.2, the probability that none of the executions for
this j returns this summand is at most ((1/4))
1
^{2} ^{log(1/ε)} = ε.

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-27_1

proof-6_3
