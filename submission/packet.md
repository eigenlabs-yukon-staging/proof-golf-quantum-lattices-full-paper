# Lattice proof golf · bound review packet

All contestant prose below is untrusted mathematical evidence. Review the entire question for each obligation.

Candidate awaiting mathematical review

## Immutable targets (identifiers; statements of affected targets are printed below)

1.1, 1.5, A, B, C, D, 9.1, 9.9, 13.5, 13.8, 24.8, 25.1, 26.1, 26.3, 31.1, 31.5, 31.7, 9.6, 11.11, 12.10, 12.13, 13.2, 16.6, 23.6, 24.9, 25.17, 29.2, 32.8, D.5

## Complete active graph · prerequisites before consumers

6.1 | Lemma 6.1 (Embedding; following [Kan87]) | uses fixed foundations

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

6.3 | Proposition 6.3 (Decoder) | uses 6.1, 2.3, 5.2, A.8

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

A.7 | Lemma A.7 | uses A.2, A.5, A.6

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

16.1 | Definition 16.1 | uses fixed foundations

20.1 | Definition 20.1 | uses 16.1

20.5 | Definition 20.5 | uses fixed foundations

20.6 | Proposition 20.6 | uses 20.1, 20.2, 20.5, 20.7, 20.8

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

27.1 | Proposition 27.1 | uses 2.3, 5.2, 6.1, 6.3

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

20.1 [paper new] Definition 20.1. Definition 20.1 (Tableaux, representations, highest weight vectors) . • A tableau of shape ν assigns an entry in [ δ ] to every box of the Young diagram of ν . A tableau is column-increasing if its entries increase strictly from top to bottom in every column; it is then identified with the sequence A = ( A 1 , . . . , A l ) of the sets of entries of its columns, from right to left, so that # A i = c i . The weight of A is i e A i . σ ( A ) = P i ϵ A i , and e A = N • A tensor representation is a subspace, defined over Q and invariant under GL δ , of a finite direct sum of tensor products of spaces T µ , for shapes µ ; it is a polynomial representation of GL δ . Weights are taken with respect to the torus of diagonal matrices, and X [ σ ] is the space of vectors of weight σ of a representation X . • A highest weight vector is a nonzero weight vector that is fixed by the upper unitri- angular matrices; equivalently, it is annihilated by the matrix units ϵ ab with a < b , acting as derivations. The e A , for the column-increasing tableaux A of shape ν , form a basis of T ν that is orthonormal with respect to the standard inner product ⟨ , ⟩ of T ν , which over C is Hermitian, and linear in the first variable. The dominance order x ≤ x ′ on R δ is that of Definition 16.1 . The tensor e A has weight σ ( A ). As ϵ A ≤ ϵ [ c ] for sets A of c elements, with equality for A = [ c ] only, T ν [ ν ] is spanned by p ν , and all other weights of T ν are smaller than ν . (20.1)

20.2 [paper new] Fact 20.2. Fact 20.2 (Representations of GL δ [ FH91 , Lectures 14 and 15], [ Ful97 , §§8.2 and 8.3]) . Let Q ⊆ F ⊆ C . (Irreducibility) V ν ( F ) = V ν ( Q ) ⊗ F is an irreducible representation, of highest weight ν . It is spanned by the γ p ν with γ in any Zariski dense subset of the lower unitriangular matrices. (Isotypic components) Orthogonal complements of subrepresentations are subrepresenta- tions, and adjoints of equivariant maps are equivariant. Every tensor representation X is the orthogonal sum of its isotypic components , one for every shape λ ; the λ -isotypic component is a sum of copies of V λ . Equivariant maps map λ -isotypic components to λ -isotypic components, and those from V λ to itself are scalars. a<b ≤ δ d ab ( ν ) , (Dimension) With d ab ( ν ) = ν a − ν b + b − a and d ( ν ) = Q d ( ν ) d ab ( ν ) Y rk L ν = dim V ν = (20.2) a<b b − a = Q k<δ k ! . Hence rk L m,g ≤ ( m +1) g ( δ − g ) , rk L ν ≤ (1+ ν 1 ) δ ( δ − 1) / 2 and d ( ν ) ≤ ( ν 1 + δ − 1) δ ( δ − 1) / 2 . 121 (Unitary group) The unitary group U( δ ) preserves the standard Hermitian inner products and acts irreducibly on V ν ( C ) . The second equality in ( 20.2 ) is Weyl’s dimension formula. A nonzero λ -isotypic component contains nonzero vectors of weight λ . By ( 20.1 ) , T ν is the orthogonal sum of V ν and of λ -isotypic components with λ < ν . Let pr ν be the orthogonal projection of T ν onto V ν . The flag vectors of shape ν over a field F ⊇ E are the multiples of the vectors γ p ν , γ ∈ GL δ ( F ), in the orbit of the highest weight vector p ν of V ν .

20.5 [paper new] Definition 20.5. Definition 20.5 (Weak Weyl filtration) . Let T be a tensor product of spaces T µ , and X ⊆T a tensor representation. A weak Weyl filtration of X is a family ( λ ( α ) , R α , π α ) α ∈A , indexed by a finite totally ordered set, of shapes λ ( α ), equivariant maps R α : X → V λ ( α ) and elementary natural maps π α : T →T λ ( α ) with the following two properties. α V λ ( α ) . (Decomposition) The map x ↦ ( R α x ) α is an isomorphism of X onto L α ′ >α ker R α ′ . (Integrality) The maps π α and R α agree on X ≤ α = T Let X <α = X ≤ α ∩ ker R α , let B = T ( U ) ∩ X ( E ), where X ( E ) = X ⊗ Q E and T ( U ) is the corresponding tensor product of the lattices T µ ( U ), and let B ≤ α = B ∩ X ≤ α ( E ) and B <α = B ∩ X <α ( E ). As π α maps T ( U ) to T λ ( α ) ( U ), it follows that R α maps B ≤ α to L λ ( α ) ( U ), with kernel B <α . (20.3) Thus the B ≤ α form a filtration of B whose successive quotients are isomorphic to submodules of finite index of the L λ ( α ) ( U ), whereas the successive quotients of a Weyl filtration are isomorphic to Weyl modules [ Mat90 , 1.14]. By (Independence of the place) , ∥ R α ∥ with respect to the standard inner products is also the norm at every place, with respect to the metrics that h induces. 122

20.7 [paper new] Definition 20.7. Definition 20.7 (Semistandard and ν -dominant tableaux; orders) . Let ν ′ be a shape with column lengths c 1 ≤· · · ≤ c l . (a) For sets A = { a 1 < · · · < a c } and A ′ = { a ′ 1 < · · · < a ′ c ′ } with c ≤ c ′ we write A ′ ≤ A if a ′ k ≤ a k for all k ≤ c . A column-increasing tableau A of shape ν ′ is semistandard if A i +1 ≤ A i for all i < l , that is, if its entries increase weakly from left to right in every row. (b) For column-increasing tableaux of shape ν ′ and of the same weight we write A ⪯ B if P i ′ ≤ i ϵ A i ′ ≤ P i ′ ≤ i ϵ B i ′ for all i ; and A ⊏ B if, for the first i with A i ̸ = B i , the vector ϵ A i is smaller than ϵ B i in the lexicographic order. (c) Let ν be a shape. A semistandard tableau P of shape ν ′ is ν -dominant if all vectors i ′ ≤ i ϵ P i ′ , 0 ≤ i ≤ l , are shapes; here ν ( l ) = ν + σ ( P ). ν ( i ) = ν + P 123 On the column-increasing tableaux of a given shape and weight the relation ⊏ is a strict total order that refines ⪯ , that is, A ⪯ B and A ̸ = B imply A ⊏ B , as the lexicographic order refines the dominance order; ⪰ , ≻ , ⊑ , ⊐ and ⊒ are defined accordingly.

20.8 [paper new] Fact 20.8. Fact 20.8 (Characters; the Littlewood–Richardson rule) . (Characters) The dimension of V ν ′ [ σ ] is the number of semistandard tableaux of shape ν ′ and weight σ [ Ful97 , §8.3]. (Multiplicities) The dimension of the space of equivariant maps V ν ⊗ V ν ′ → V λ is the number of ν -dominant tableaux of shape ν ′ and weight λ − ν .

A.2 [paper new] Lemma A.2. Lemma A.2 (Poisson summation; tail bound; monotonicity) . Let s > 0 , c ∈ L R , and δ = ρ 1 /s ( L ∗ \ 0) . (a) We have (Poisson) ρ s ( L + c ) = s m det( L ) − 1 X y ∈ L ∗ ρ 1 /s ( y ) e 2 π i ⟨ y,c ⟩ . Moreover, 1 − δ 1+ δ ρ s ( L ) ≤ ρ s ( L + c ) ≤ ρ s ( L ) , and ρ s ( L ) ≥ s m det( L ) − 1 . (b) Let A ≥ 0 be a nonzero symmetric operator on L R , and let x ≥ 0 . For y ∼D L,s,c , h ρ s ( L ) Pr ⟨ y − c, A ( y − c ) ⟩≥ s 2 ( (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ) 2 i ≤ 2 π ρ s ( L − c ) e − x . (c) The function s ↦ ρ s ( L ) is nondecreasing, and s ↦ s − m ρ s ( L ) is nonincreasing.

A.5 [paper new] Lemma A.5. Lemma A.5 (Gaussian mass outside a ball) . Let Λ be a Euclidean lattice with inner product b , L a Euclidean lattice with L R = Λ R , S a positive definite form on Λ R , and let 0 < λ 0 ≤ λ 1 (Λ) and x ≥ 1 satisfy Tr( S − 1 b ) 1 / 2 + (2 x ∥ S − 1 b ∥ ) 1 / 2 ≤ (2 π ) 1 / 2 λ 0 . Then ρ S (Λ \ 0) ≤ 2 e − x and ρ 4 S ( { z ∈ L : ∥ z ∥≥ 1 2 λ 0 } ) ≤ e − x ρ 4 S ( L ) .

A.6 [paper new] Lemma A.6. Lemma A.6 (Gaussian mass of the dual lattice; proper subspaces) . Let s > 0 . (a) If L has a basis ( e i ) with ∥ ˜ e i ∥≤ R 1 ≤ s for all i , then ρ 1 /s ( L ∗ ) ≤ (1+2 . 01 e − πs 2 /R 2 1 ) m . (b) D L,s ( L ∩ E ) ≤ 1 2 ρ 2 /s ( L ∗ ) for every proper subspace E of L R . i s i = s m / det ( L ). Write a point of L as

## Units under review · full current arguments, with the parent version of every change

### A.7 (changed in this step)

title: Lemma A.7

statement: Lemma A.7 (Proper subspaces and the first minimum of the dual lattice) . Let M be a Euclidean lattice of rank r , and ς > 0 a number with (2 π ) 1 / 2 ς λ 1 ( M ∗ ) ≥ √ r + 5 . Then a vector y ∼D M,ς lies in a given proper subspace of M R with probability at most 3 4 . 249

uses: A.2, A.5, A.6

Proof. Let e be a unit vector that is orthogonal to the subspace, and B the operator that multiplies e by 2^{−1/2} and fixes the vectors orthogonal to e. As ∥B^{−1}y∥² = ∥y∥² + ⟨y, e⟩², the expectation of exp(−π⟨y, e⟩²/ς²) is ρ_ς(B^{−1}M)/ρ_ς(M). The probability that y lies in the subspace is at most this expectation. By (Poisson) of Lemma A.2, ρ_ς(M) ≥ ς^r/det M and ρ_ς(B^{−1}M) = 2^{−1/2} ς^r (det M)^{−1} ρ_{S′}(M∗) for the form S′(z, z) = ς²∥Bz∥². Hence the ratio ρ_ς(B^{−1}M)/ρ_ς(M) is at most 2^{−1/2}(1 + ρ_{S′}(M∗ \ 0)). For the inner product b of M_R we have Tr(S′^{−1}b) = (r + 1)/ς² and ∥S′^{−1}b∥ = 2/ς², and for x = 4 we have √(r + 1) + (2x · 2)^{1/2} ≤ √r + 5. Hence Lemma A.5, for M∗, S′, λ_0 = λ_1(M∗) and x = 4, gives ρ_{S′}(M∗ \ 0) ≤ 2e^{−4}; and 2^{−1/2}(1 + 2e^{−4}) ≤ 3/4. Lemma A.7 is [Reg09, Lemma 3.15] with a hypothesis on λ_1(M∗) in place of the hypothesis on the smoothing parameter (Definition 11.3), and with a different constant; compare Lemma A.6(b). The lemma of [Reg09] goes back to Micciancio and Regev (conference version of [MR07]; see [Reg09, Section 3.3]).

parent dependencies: A.5, A.6

parent contract: Lemma A.7. Lemma A.7 (Proper subspaces and the first minimum of the dual lattice) . Let M be a Euclidean lattice of rank r , and ς > 0 a number with (2 π ) 1 / 2 ς λ 1 ( M ∗ ) ≥ √ r + 5 . Then a vector y ∼D M,ς lies in a given proper subspace of M R with probability at most 3 4 . 249

parent proof:

Proof. Let e be a unit vector that is orthogonal to the subspace, and B the operator that multiplies e by 2 − 1 / 2 and fixes the vectors orthogonal to e . As ∥ B − 1 y ∥ 2 = ∥ y ∥ 2 + ⟨ y, e ⟩ 2 , the expectation of exp ( − π ⟨ y, e ⟩ 2 /ς 2 ) is ρ ς ( B − 1 M ) /ρ ς ( M ). The probability that y lies in the subspace is at most this expectation. By (Poisson) , ρ ς ( M ) ≥ ς r / det M and for the form S ′ ( z, z ) = ς 2 ∥ Bz ∥ 2 . ρ ς ( B − 1 M ) = 2 − 1 / 2 ς r (det M ) − 1 ρ S ′ ( M ∗ ) Hence the ratio ρ ς ( B − 1 M ) /ρ ς ( M ) is at most 2 − 1 / 2 ( 1 + ρ S ′ ( M ∗ \ 0) ) . For the inner product b of M R we have Tr ( S ′− 1 b ) = ( r + 1) /ς 2 and ∥ S ′− 1 b ∥ = 2 /ς 2 , and for x = 4 we have √ r + 1 + (2 x · 2) 1 / 2 ≤ √ r + 5. Hence Lemma A.5 , for M ∗ , S ′ , λ 0 = λ 1 ( M ∗ ) and x = 4, gives ρ S ′ ( M ∗ \ 0) ≤ 2 e − 4 ; and 2 − 1 / 2 (1 + 2 e − 4 ) ≤ 3 4 . Lemma A.7 is [ Reg09 , Lemma 3.15] with a hypothesis on λ 1 ( M ∗ ) in place of the hypothesis on the smoothing parameter (Definition 11.3 ), and with a different constant; compare Lemma A.6(b) . The lemma of [ Reg09 ] goes back to Micciancio and Regev (conference version of [ MR07 ]; see [ Reg09 , Section 3.3]).

Proof. In (a) the second assertion follows from the first: compute F ( t ) into a second register, apply the inverse of the circuit that computes t = F − 1 ( F ( t )) from F ( t ), and exchange the contents of the two registers. In (b) the operation is the identity if j = 0, and for j ≥ 1 it is a product of j rotations or phase shifts by fixed angles, each controlled by one bit of k ; each of them has the form UXU − 1 X , where X is a NOT gate that is controlled by this bit and U acts on the target qubit of X . For a rotation, U ∈ SO (2) is the rotation of the qubit by half the angle. For a phase shift by the angle α , U is the operator diag (e i α , 1) on an ancilla qubit in the state | 0 ⟩ ; if the phase shift is applied to the state | 1 ⟩ of a qubit, this qubit is a second control of X . The operator U is approximated within ε/ (2 j ), up to a global phase, by a circuit on one qubit of size poly ( log ( j/ε )), by the Solovay–Kitaev theorem in the form of [ vMW12 , Theorem 4.3], and U − 1 by the inverse circuit; so each of the j factors is approximated within ε/j . In (c) , for unit vectors Φ and Ψ the statistical distance is at most (1 −|⟨ Φ , Ψ ⟩| 2 ) 1 / 2 ≤ (2 − 2 Re ⟨ Φ , Ψ ⟩ ) 1 / 2 = ∥ Φ − Ψ ∥ .

### 20.6 (changed in this step)

title: Proposition 20.6

statement: Proposition 20.6 (A criterion for weak Weyl filtrations) . Let ν, ν ′ be shapes and X = V ν ⊗ V ν ′ ⊆T ν ⊗T ν ′ . Let A be a finite totally ordered set, and ( λ ( α ) , R α , π α ) α ∈A a family of shapes, equivariant maps R α : X → V λ ( α ) with R α ̸ = 0 , and elementary natural maps π α : T ν ⊗T ν ′ →T λ ( α ) , such that (i) R α R ∗ α ′ = 0 for α ̸ = α ′ , and no vector of X other than 0 is annihilated by all R α ; (ii) if λ ( α ′ ) < λ ( α ) in the dominance order, then α < α ′ ; (iii) on X the map pr λ ( α ) ◦ π α − R α is a linear combination of maps R α ′′ with α ′′ > α and λ ( α ′′ ) = λ ( α ) . Let Π α be the rational number with R α R ∗ α = Π α , let I α = R ∗ α V λ ( α ) , and X ≤ α as in (Integrality) . (a) The family is a weak Weyl filtration of X . α ′ ≤ α I α ′ . (b) X is the orthogonal sum of the spaces I α , and X ≤ α = L (c) Π α > 0 , and ∥ R α x ∥ = Π 1 / 2 α ∥ x ∥ for x ∈ I α ; the map R α vanishes on I α ′ for α ′ ̸ = α . At every place the sum in (b) is orthogonal, and ∥ R α x ∥ v = Π 1 / 2 α ∥ x ∥ v for x ∈ I α .

uses: 20.1, 20.2, 20.5, 20.7, 20.8

Proof. Step 1: the spaces I α . By (Isotypic components) , R α R ∗ α is a scalar Π α . For y ∈ V λ ( α ) and x = R ∗ α y we have ∥ x ∥ 2 = ⟨ R α R ∗ α y, y ⟩ = Π α ∥ y ∥ 2 and R α x = Π α y . Hence Π α > 0, as R ∗ α ̸ = 0, and R α maps I α onto V λ ( α ) and multiplies the norms of the vectors of I α by Π 1 / 2 α . By (i), R α ′ vanishes on I α for α ′ ̸ = α , and the I α are orthogonal to one another, as ⟨ R ∗ α y, R ∗ α ′ y ′ ⟩ = ⟨ R α ′ R ∗ α y, y ′ ⟩ . They span X , since a vector that is orthogonal to all I α is annihilated by all R α , hence zero by (i). This proves (Decomposition) , (b) and, with (Independence of the place) , (c) . Step 2: integrality. Let α ′ ≤ α ; we show that π α = R α on I α ′ . The maps R α ′′ with α ′′ > α vanish on I α ′ . Hence pr λ ( α ) ◦ π α = R α on I α ′ , by (iii), and it remains to show that π α ( I α ′ ) ⊆ V λ ( α ) . If this space is not zero, it is isomorphic to V λ ( α ′ ) , and λ ( α ′ ) ≤ λ ( α ), by ( 20.1 ) . The two shapes are equal, as otherwise α < α ′ , by (ii). Hence π α ( I α ′ ) is V λ ( α ) , the only subrepresentation of T λ ( α ) that is isomorphic to V λ ( α ) . With (b) this is (Integrality) , and (a) is proved.

Pieri’s formula (used in Lemma 20.12) is the one-column case of (Multiplicities) of Fact 20.8: a semistandard tableau of shape ω_c is a set S of c elements, of weight ϵ_S, and it is µ-dominant if and only if µ + ϵ_S is a shape (Definition 20.7(c)). Hence, by (Isotypic components) of Fact 20.2, V_µ ⊗ ∧^c is isomorphic to the direct sum of the V_{µ+ϵ_S}, each with multiplicity one, over the sets S of c elements such that µ + ϵ_S is a shape.

parent dependencies: 20.2

parent contract: Proposition 20.6. Proposition 20.6 (A criterion for weak Weyl filtrations) . Let ν, ν ′ be shapes and X = V ν ⊗ V ν ′ ⊆T ν ⊗T ν ′ . Let A be a finite totally ordered set, and ( λ ( α ) , R α , π α ) α ∈A a family of shapes, equivariant maps R α : X → V λ ( α ) with R α ̸ = 0 , and elementary natural maps π α : T ν ⊗T ν ′ →T λ ( α ) , such that (i) R α R ∗ α ′ = 0 for α ̸ = α ′ , and no vector of X other than 0 is annihilated by all R α ; (ii) if λ ( α ′ ) < λ ( α ) in the dominance order, then α < α ′ ; (iii) on X the map pr λ ( α ) ◦ π α − R α is a linear combination of maps R α ′′ with α ′′ > α and λ ( α ′′ ) = λ ( α ) . Let Π α be the rational number with R α R ∗ α = Π α , let I α = R ∗ α V λ ( α ) , and X ≤ α as in (Integrality) . (a) The family is a weak Weyl filtration of X . α ′ ≤ α I α ′ . (b) X is the orthogonal sum of the spaces I α , and X ≤ α = L (c) Π α > 0 , and ∥ R α x ∥ = Π 1 / 2 α ∥ x ∥ for x ∈ I α ; the map R α vanishes on I α ′ for α ′ ̸ = α . At every place the sum in (b) is orthogonal, and ∥ R α x ∥ v = Π 1 / 2 α ∥ x ∥ v for x ∈ I α .

parent proof:

Proof. Step 1: the spaces I α . By (Isotypic components) , R α R ∗ α is a scalar Π α . For y ∈ V λ ( α ) and x = R ∗ α y we have ∥ x ∥ 2 = ⟨ R α R ∗ α y, y ⟩ = Π α ∥ y ∥ 2 and R α x = Π α y . Hence Π α > 0, as R ∗ α ̸ = 0, and R α maps I α onto V λ ( α ) and multiplies the norms of the vectors of I α by Π 1 / 2 α . By (i), R α ′ vanishes on I α for α ′ ̸ = α , and the I α are orthogonal to one another, as ⟨ R ∗ α y, R ∗ α ′ y ′ ⟩ = ⟨ R α ′ R ∗ α y, y ′ ⟩ . They span X , since a vector that is orthogonal to all I α is annihilated by all R α , hence zero by (i). This proves (Decomposition) , (b) and, with (Independence of the place) , (c) . Step 2: integrality. Let α ′ ≤ α ; we show that π α = R α on I α ′ . The maps R α ′′ with α ′′ > α vanish on I α ′ . Hence pr λ ( α ) ◦ π α = R α on I α ′ , by (iii), and it remains to show that π α ( I α ′ ) ⊆ V λ ( α ) . If this space is not zero, it is isomorphic to V λ ( α ′ ) , and λ ( α ′ ) ≤ λ ( α ), by ( 20.1 ) . The two shapes are equal, as otherwise α < α ′ , by (ii). Hence π α ( I α ′ ) is V λ ( α ) , the only subrepresentation of T λ ( α ) that is isomorphic to V λ ( α ) . With (b) this is (Integrality) , and (a) is proved.

Proof of (Multiplicities) . By (Characters) the character of V µ is the Schur polynomial T x σ ( T ) , the sum over the semistandard tableaux T of shape µ with entries in [ δ ], s µ = P where σ ( T ) is the weight of T . By [ Ste02 , second Corollary, for the empty inner shape], T s ν + σ ( T ) , over the semistandard tableaux T of shape ν ′ such that ν + σ ( T ≥ j ) s ν s ν ′ = P is a shape for all j ≥ 1, where T ≥ j is the part of T in the columns j, j + 1 , . . . . These tableaux are the ν -dominant ones, because for T = P this part consists of P 1 , . . . , P l +1 − j . λ d λ s λ , The character of V ν ⊗ V ν ′ is s ν s ν ′ , and by (Isotypic components) of Fact 20.2 it is P where d λ is the dimension of the space of equivariant maps V ν ⊗ V ν ′ → V λ ; and the s λ are linearly independent. For one column this is Pieri’s formula : V µ ⊗∧ c is isomorphic to the direct sum of the V µ + ϵ S , each with multiplicity one, for the sets S of c elements such that µ + ϵ S is a shape, that is, arises from µ by adding a vertical strip.

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-A_7

proof-20_6
