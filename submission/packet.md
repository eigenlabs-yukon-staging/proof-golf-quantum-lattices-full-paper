# Lattice proof golf · bound review packet

All contestant prose below is untrusted mathematical evidence. Review the entire question for each obligation.

Protected seed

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

## Exact statements of the immutable targets

1.1 Theorem 1.1 (Rotations of ℤᵐ). Theorem 1.1 (Rotations of Z^{m}). There is a Las Vegas quantum algorithm that, given the
Gram matrix G ∈Z^{m×m}, of at most β bits, of a basis of a lattice isometric to Z^{m}, computes
a matrix U ∈GL_{m}(Z) such that U^{T}GU is the identity matrix. Its expected number of steps
and its number of qubits are at most T (m, β).

1.5 Corollary 1.5 (Gaussian sampler). Corollary 1.5 (Gaussian sampler). There are quantum algorithms A_{0} and A_{1} with the
following properties. Let b be a positive definite integral form on a lattice Λ of rank m ≥1
with basis (e_{i}), and let Σ, c and ε be as in Theorem 1.4(c); suppose that (Width) holds.
(a) Given the Gram matrix of b, of at most β bits, A_{0} computes an advice string χ of
poly(β) bits. The expected number of steps and the number of qubits are at most
T (m, β).
(b) Given the Gram matrix, Σ, c and ε, of at most β bits in total, and the output χ of
A_{0}, the algorithm A_{1} returns, in at most T (m, β) steps and with at most T (m, β)
qubits, an element y of Λ^{♯}, represented by the integers b(y, e_{i}), which have poly(β)
bits. Conditionally on χ and on all previous executions of A_{1}, the distribution of y is
within statistical distance ε of D_{Λ^♯,√Σ,c}.

A Theorem A. Theorem A (Computation and certification of the canonical filtration) . There are a constant C , which may depend on the constant c s of Definition 9.5 , a classical randomized algorithm Find with a sampling oracle, and a deterministic polynomial-time algorithm Verify with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , given by at most β bits, and m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ . (a) For every sampling oracle, every output of Find on Λ consists of the canonical filtration ( Y i ) of Λ and a string π of at most (2 kn ) Ck 2 β C bits such that Verify accepts (Λ , ( Y i ) , π ) . (b) Verify accepts no triple (Λ , ( Y ′ i ) , π ′ ) in which ( Y ′ i ) is a chain of sublattices other than the canonical filtration of Λ . (c) Every call of Find to the sampling oracle is made on a sampling instance of rank at most m ∗ and of at most ( m ∗ β ) C bits. If the sampling oracle is Gaussian, the expected number of steps of Find , a call counting as one step, is at most 2 C log 2 2 n ( m ∗ β ) C . The string π is called a certificate of the canonical filtration; it encodes sets of saturated submodules and certificates of bounds for canonical polygons in the sense of Definition 15.13 (Construction 24.6 ). Theorem A is proved in Part 3 . Its assertions remain true if C is increased; in the definitions of the numbers m ∗ of this part we take C ≥ 2, so that ln 2 n ≤ ln m ∗ and k 4 ≤ ln m ∗ . Moreover ln m ∗ ≤ C ( k 2 ln 2 n + k 4 ). Theorem 9.1 is deduced from Corollary 9.9 below, applied to a module lattice of rank d + m + 1.

B Theorem B. Theorem B (Decoding, approximate SIVP and CVP, and Gaussian sampling in module lattices over R ) . Assume (Sampler) . There are quantum algorithms with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , and r = kn . In (a) let γ > 1 be a rational number, J the least integer with v J < γ , and k ∗ = max { k + 1 , 2 J − 1 } ; in the other parts let k ∗ = k + 1 . Let m ∗ = ⌈ (2 n ) Ck 2 ∗ 2 Ck 4 ∗ ⌉ . Given Λ and the data named in the respective part, of at most β bits in total, the algorithms compute the following within 2 C log 2 m ∗ β C steps, those in (a) to (c) with zero error. (a) Bounded distance decoding (BDD) and list decoding, up to distance nd min (Λ) /γ . For t ∈ Λ ⊗ Q and the number γ : a number ϱ ≥ nd min (Λ) /γ with ϱ 2 ∈ Q and the list of all x ∈ Λ with ∥ t − x ∥≤ ϱ . The list has at most (1 + 2 /v J ) J − 1 elements, at most one 3 e if γ > 2 ; and J < 1 + 2( γ − 1) ln γ − 1 if γ ≤ 2 . (b) Approximate SIVP and successive minima problem. Linearly independent vectors y 1 , . . . , y r ∈ Λ with ∥ y j ∥≤ Φ r nd j (Λ) ≤ Φ r λ j (Λ) for all j . (c) Approximate CVP. For t ∈ Λ ⊗ Q : a point y ∈ Λ and a number L ≥ 0 with L 2 ∈ Q , L ≤ dist ( t, Λ) ≤∥ t − y ∥≤ (1 + 4Φ 2 r ) 1 / 2 L and ∥ t − y ∥≤ ( 1 4 + Φ 2 r ) 1 / 2 nd r (Λ) . If dist( t, Λ) ≤ 0 . 49 nd 1 (Λ) , then y is the point of Λ closest to t . 63 (d) Discrete Gaussian sampling. For c ∈ Λ ⊗ Q , rational 0 < ε ≤ 1 2 and ς ≥ ς ε ( r ) η det (Λ) with ς 2 ∈ Q : a sample whose distribution is within statistical distance ε of D Λ ,ς,c (Appendix A.2 ) . Part (a) , which is proved at the end of Section 11.4 , follows from a deterministic classical reduction to the computation of the canonical filtrations of the following module lattices (Corollary 11.17 ): one of ring degree n and rank k , one of ring degree n and rank k + 1, and, if γ ≤ 2, at most one of rank at most 2 J − 1 for each of the ring degrees n/ 2 h , 1 ≤ h ≤ log n . Parts (b) to (d) are proved in Section 13 ; their algorithms also use the quantum step of Regev’s reduction (Proposition B.2 ), in which the decoder of Corollary 11.15 , for the dual lattice, is applied to a superposition of targets. In all four parts the oracle of (Sampler) , a hypothesis that follows from Corollary 1.5 , is called only by Find , on sampling instances of rank at most m ∗ (Theorem A(c) ), that is, for discrete Gaussians on the duals of integral lattices of rank at most m ∗ (Definition 9.5 ). Part (d) yields samples on the given module lattice Λ, with a lower bound for the width that is proportional to η det (Λ). If Λ is the dual of an integral lattice, then η det (Λ) ≤ 1; for the comparison with Corollary 1.5 in this case see Section 13.2 . In the literature the distance in BDD is measured relative to λ 1 : BDD a is the problem for targets at distance less than a λ 1 (Λ) [ LM09 , Definition 2], and decoding is unique at distances less than 1 2 λ 1 (Λ); list decoding up to distance ϱ is the computation of all points of Λ within distance ϱ of the target. As nd 1 ≤ λ 1 ≤ √ r nd 1 , the algorithm of part (a) solves BDD a for a = 1 / ( γ √ r ) and rational targets. The distance nd min (Λ) /γ can be less than 1 2 λ 1 (Λ) for every γ > 1; for example, the Leech lattice ( n = 1, k = 24) has nd min = 1 and λ 1 = 2. By the same inequalities, an algorithm for the canonical filtration of module lattices over R of rank k also solves the problem GapSVP, restricted to these lattices, √ within the approximation factor kn ; for k = 1 this problem can be solved in classical polynomial time, as nd 1 = nd (compare [ LS15 , Section 1]). By [ LS15 , Theorem 4.7], the variant Mod-GIVP of SIVP on module lattices has a quantum reduction to the search problem M-SLWE (Definition 13.4 ); its approximation factor is inversely proportional to the noise rate α in the canonical embedding. For the power-of-two cyclotomic field K the algorithm of part (b) solves Mod-GIVP with the approximation factors that correspond to the noise rates α ≤ f ( n ) / √ n , where f ( n ) = ω ( √ log n ) (Proposition 13.5(a) ); for larger noise rates see Proposition 13.5(b) . Ideals. With the Euclidean norm of the vector of coefficients, the fractional ideals of K are module lattices of rank k = 1 (Section 9.2 ). For k = 1 the canonical filtration of Λ is 0 ⊊ Λ (Lemma 11.5(b) ), and the proof of Theorem B uses Theorem A for module lattices of rank two and, in part (a) for γ ≤ 2, of rank at most 2 J − 1. In parts (b) to (d) we have k ∗ = 2, the approximation factor in part (b) is Φ n = (1 + o (1)) n/ (2 π ), and for n ≥ 2 some of the sampling instances have rank greater than n 52 · 2 2 = n 208 (Remark 23.9 ). The algorithm of Theorem 26.3(b) for short vectors in ideals does not use canonical filtrations, and it is not the case k = 1 of the algorithm of part (b) (Remark 26.4(d) ).

C Theorem C. Theorem C (Search Module-LWE over R : list decoding, arbitrary secrets, rounded samples) . Assume (Sampler) . Let γ 0 > 1 and 0 < η ≤ 1 be rational numbers, J the least integer with ∗ 2 Ck 4 ∗ ⌉ . Let A ∈ R m × d be uniform, v J < γ 0 , k ∗ = max { k + 1 , 2 J − 1 } and m ∗ = ⌈ (2 n ) Ck 2 q let the notation be that of Definition 12.8 , and suppose that the following hold. • The kn coefficients of ( s, e ) ∈ R d × R m are independent integer-valued random variables x , with E x 2 ≤ σ 2 s for those of s and E x 2 ≤ σ 2 e for those of e . • For t 0 = 10 (ln n + 2) and the number θ n q of ideals of R that divide q , (Large modulus) ( q/ω ) dm/k ≥ θ q t k 0 . (a) List decoding. There are a quantum algorithm, the same for all values of the parameters and all distributions of ( s, e ) , and a number ϱ with e − η/ 3 λ q ≤ γ 0 ϱ ≤ e − η/ 4 λ q that depends only on d , m , q , ω , γ 0 and η , with the following property. The input of the algorithm consists of q , A , u = As + e , γ 0 , η and ω 2 , of at most β bits in total; with zero error within 2 C log 2 m ∗ β C steps the algorithm computes either the list of all solutions (˜ s, ˜ e ) with ∥ (˜ s, ˜ e ) ∥ ω ≤ ϱ , or a sublattice W ̸ = 0 of Λ ω A with nd( W ) ≤ γ 0 ϱ . If √ α e ≤ q − d/k / (2 η γ 0 kn ) , (Small ratio) then every output other than ‘failure’ is a list of at most (1 + 2 /v J ) J − 1 pairs that contains ( s, e ) , except with probability, over A , s and e , at most 12 (3 / 2) k ln(2 q ) e − ηn/ 5 + exp( − η 2 kn/B 4 0 ) + p 0 ; for γ 0 > 2 the list consists of ( s, e ) alone. (b) Arbitrary secrets. Let s 0 ∈ R d q , let A 1 ∈ R d × d q be uniform and independent of A , s and e , and let u 1 = A 1 s 0 + s and u = As 0 + e ; the rows of ( A 1 , u 1 ) and ( A, u ) are m + d samples with secret s 0 . If A 1 is invertible, then s 0 = A − 1 1 ( u 1 − s ) , and, conditionally and the vector u − AA − 1 on A 1 , (a) holds for the matrix − AA − 1 1 1 u 1 . The matrix A 1 is invertible with probability at least 1 2 if q is an odd prime, and at least 1 / (8 ln 1 / 2 2 q ) for every q ≥ 2 . (c) Rounded samples. Let n ≥ 2 , let q be a prime and, instead of the independence of the coefficients of ( s, e ) and the hypothesis on the coefficients of e , let e = e ′ + χ ( As + e ′ ) with e ′ ∈ R m , where χ : Z /q Z → Z is applied to each coefficient, and the matrix A and the kn coefficients of ( s, e ′ ) are mutually independent. Let the coefficients x of s satisfy | x | ≤ B 0 σ s ≤ ( q/n ) 1 / 2 , and suppose that, for every coefficient x ′ of e ′ and a uniform y ∈ Z /q Z independent of x ′ , the random variable x = x ′ + χ ( y ) satisfies E x 2 ≤ σ 2 e and | x | ≤ B 0 σ e . Then (a) holds, with 2 exp ( − η 2 kn/ (2 B 4 0 )) in place of exp( − η 2 kn/B 4 0 ) , and Pr[ s = 0] in place of p 0 . For every instance ( A, u ) the algorithm of Theorem C(a) computes, with zero error within 2 C log 2 m ∗ β C steps, the list or a sublattice W as stated there. In Theorem C(c) the vector u = As + e is obtained from As + e ′ by adding χ ( y ) to each coefficient y ; the rows of ( A, u ) are called rounded samples (for e ′ = 0 compare learning with rounding [ BPR12 , Definition 3.1]). The vector e depends on As , and the coefficients of an entry of As need not be independent; conditionally on s , the coefficients of the ζ j with j < 1 2 n in such an entry are independent, and so are those with j ≥ 1 2 n , by the following lemma. 73

D Theorem D. Theorem D (Module-SIS; module lattices of rank two) . Assume (Sampler) , and let Φ ∞ = ( √ r + 7) ( ln (16 r )) 1 / 2 /π for integers r ≥ 1 . There are quantum algorithms that r compute the following, with zero error within 2 C log 2 m ∗ β C steps, for m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ , where k = 2 in (b) . (a) For integers 1 ≤ d < k and q ≥ 2 and A ∈ R d × k q : a vector y ̸ = 0 in R k with Ay = 0 modulo q , ∥ y ∥≤ Φ kn q d/k and ∥ y ∥ ∞ ≤ Φ ∞ kn q d/k . 87 (b) For a module lattice M over R of rank two: the unique saturated rank-one submodule L with nd ( L ) < nd ( M ) , if there is such a submodule, and otherwise a certificate that M is semistable, that is, that nd( L ′ ) ≥ nd( M ) for all saturated rank-one submodules L ′ of M . In (a) the matrix A is arbitrary; by Minkowski’s first theorem there is a vector y ̸ = 0 in √ R k with Ay = 0 modulo q and ∥ y ∥≤ kn q d/k . The trivial solutions, q times a vector of the standard basis of R k , have both norms equal to q ; this exceeds the first bound of (a) if q 1 − d/k > Φ kn , and the second if q 1 − d/k > Φ ∞ kn . A reduction from Module-SIS over R to Mod-GIVP (Definition 13.4 ) is given in [ LS15 , Section 5]. An NTRU lattice M (Definition 13.7 ) has nd ( M ) = √ q ; therefore the algorithm of (b) computes the saturated rank-one submodule L that contains the secret key, a short vector ( f, g ) ̸ = 0 of M , if nd( L ) < √ q (Corollary 13.8 ).

9.1 Theorem 9.1. Theorem 9.1 (Search Module-LWE over R with short secret) . Assume (Sampler) . There is a quantum algorithm with the following properties for every power of two n . Let d, m ≥ 1 , k = d + m , σ ≥ 0 and B ≥ 1 , and let q be a prime such that √ q dm/k ≥ 2 ( 10 (ln n + 2) ) k and 3 σ kn ≤ q m/k . Let A ∈ ( R/qR ) m × d be uniform, and let the coefficients of ( s, e ) ∈ R d × R m be independent integer-valued random variables x with E x 2 ≤ σ 2 and | x | ≤ Bσ . Given q , A and As + e , the algorithm terminates after at most 2 C ( k 2 log n + k 4 ) 2 β C steps in every execution, and returns ‘failure’ with probability at most 1 2 . Except with probability at most 13 (3 / 2) k ln (2 q ) exp ( − n/ (10 B 4 )) over A , s and e , every output other than ‘failure’ is ( s, e ) . Theorem 9.1 is a special case of Theorem C ; the proofs are given in Section 12 .

9.9 Corollary 9.9. Corollary 9.9 (Running time) . Assume (Sampler) . There is a quantum algorithm that, for Λ , β and m ∗ as in Theorem A , computes the canonical filtration of Λ and a certificate π , with zero error within 2 C log 2 m ∗ β C steps and with at most 2 C log 2 m ∗ β C qubits.

13.5 Proposition 13.5. Proposition 13.5 (Noise rates in the reduction of [ LS15 ]) . Let f ( n ) = ω ( √ log n ) , α ∈ (0 , 1) √ √ with αq > 2 d · f ( n ) , N = dn ≥ 9 , γ = 8 Nd f ( n ) /α , and ε = N − ω (1) with ε ≤ 1 2 . √ (a) If α ≤ f ( n ) / √ n , then γ ≥ 8 N ≥ 3 2 Φ N , and, under (Sampler) , the algorithm of Theorem B (b) solves Mod-GIVP η ε γ over K . 86 (b) If α > f ( n ) / √ n , the spherical Gaussian distribution of width α , which belongs to Ψ ≤ α , is within negligible statistical distance of the uniform distribution on K R /R ∨ . In particular, no algorithm solves M-SLWE q, Ψ ≤ α from poly ( n ) samples with non-negligible probability. √ √ √

13.8 Corollary 13.8. Corollary 13.8 (The canonical filtration of an NTRU lattice) . Let h ∈ R q , let 0 ̸ = ( f, g ) ∈ M h , and let L be the saturated rank-one submodule of M h that contains ( f, g ) . If the geometric mean Nm ( f ¯ f + g ¯ g ) 1 /n of the images of f ¯ f + g ¯ g under the n embeddings of K into C is less than q , then the canonical filtration of M h is 0 ⊊ L ⊊ M h .

24.8 Corollary 24.8. Corollary 24.8 (Existence of certificates) . Let Λ be a module lattice of rank k over Z [ x ] / ( x n + 1) , n a power of two (Definition 9.3 ) , given by at most β bits, with the canonical filtration ( Y i ) . There is a string π of at most (2 kn ) Ck 2 β C bits such that the algorithm Verify of Theorem A accepts (Λ , ( Y i ) , π ) .

25.1 Theorem 25.1. Theorem 25.1 (Maximal slopes of Weyl modules; integral forms) . Let U be a lattice of g a g ω g ̸ = 0 be a shape, rank δ ≥ 1 over the ring of integers of a number field E , let ν = P and ( W g ) a chain of saturated submodules of U , one of rank g for every g with a g > 0 . g a g deg W g ≤ µ max ( L ν ( U )) ≤ p U ( ν ) + 1 2 ln d ( ν ) . (a) Slopes. P (b) Integral forms. Let E = E N (Definition 15.1 ) , let r = rk L ν ( U ) , and let T be the metric of L ν ( U ) . Then, with the minimum over the totally positive definite integral forms ϕ on L ν ( U ) , X 2 ( 4 N 3 r 3 d ( ν ) ) . g a g deg W g ≤ 2 µ max ( L ν ( U )) ≤ min ϕ ln ∥ ϕ ∥ T ≤ 2 p U ( ν ) + ln 159 g a g deg W g and p U ( ν ) are linear in ν , and, for fixed δ and N , the error terms The bounds P 1 2 ln d ( ν ) and ln (4 N 3 r 3 d ( ν )) are logarithmic in ν 1 . The two bounds agree if the lengths of the columns of ν are ranks of terms of the canonical filtration, and the W g are these terms; for other shapes they need not agree (Example 25.3 ). For the shapes whose column lengths lie in { 1 , δ − 1 , δ } , and for all shapes if δ ≤ 4, a stronger form of the upper bound in (a) follows from results of Gaudron and Rémond [ GR13 ] (for δ = 4 together with [ Cou23 , Corollary 4.3]), and for fixed U the bound µ max ( L m,g ( U )) ≤ m p U ( g ) + o ( m ) follows from a theorem of Zhang [ Zha95 , Corollary (5.7)(2)]; see Remark 25.18 . Related work and open questions are discussed in Section 25.7 . Comparison with Theorem 14.1 . The upper bound in (b) is proved by transference (Proposition 25.4 ) and yields only the existence of an integral form, whereas the forms of Theorem 14.1 are computed. For U as in Theorem 14.1 , at the end of an execution of Approx , with the chain W that is returned, the majorized form on L ν ( U ), for a shape ν ̸ = 0 ) with a δ = 0 and at most D columns, has bound at most exp ( 2 p W ( ν ) + A ∗ f ( ν ) + c ( ν 1 ) (Definition 16.5 , Step 3 of the proof of Theorem 17.16 ), and the operator norm of its integral form is at most rk L ν ( U ) times the bound of the majorized form (Lemma 17.2(a) ). Here p W ≤ p U , and the term A ∗ f ( ν ) is linear in ν , whereas the upper bound in (b) holds for all shapes and contains no term that is linear in ν besides 2 p U ( ν ). The proof of Theorem 25.1 does not use Theorem 14.1 , and Sections 16 to 24 do not use Theorem 25.1 . Informal outline of the proof. Let y ̸ = 0 be a vector of a saturated rank-one submodule Y of L ν ( U ). A suitable power y ⊗ j is mapped to a flag vector by an equivariant map of norm at most d ( ν ) ( j − 1) / 2 that agrees at y ⊗ j with an elementary natural map (Definition 20.4 ), which maps T ν ( U ) ⊗ j into T λ ( U ) for a shape λ . This yields deg Y ≤ p U ( ν ) + 1 2 ln d ( ν ) (Proposition 25.15 ). For a saturated submodule Y one of the maps of the weak Weyl filtration of V ⊗ j (Corollary 25.6 ) maps a subquotient of Y ⊗ j , of slope at least j µ ( Y ), ν injectively into a Weyl module L λ ( U ) with λ ≤ j ν . Minkowski’s first theorem for L λ ( U ) and the bound for rank-one submodules yield a bound for µ ( Y ), as j tends to infinity. The last inequality of Theorem 25.1(b) follows from the bound for rank-one submodules by transference (Proposition 25.4 ). The proof of the bound for rank-one submodules uses invariants that do not vanish at semistable points (Remark 25.19 ) and an analogue of the instability flag of Kempf; the passage from rank-one submodules to slopes combines Minkowski’s first theorem with tensor powers.

26.1 Theorem 26.1. Theorem 26.1 (List decoding up to absolute distance one; Gaussian sampling) . Let b be an integral form on a lattice Λ of rank m ≥ 1 , given by its Gram matrix on a basis, let ( χ i ) be a full-rank set in Λ ♯ of norm at most 12 m , and let 0 < ε ≤ 1 2 be a rational number. In each part let β ≥ 2 bound the bit length of the input, which contains the Gram matrix, ( χ i ) and ε , and put T = T ( m, β ) . (a) (List decoding) There is a quantum algorithm that, given t ∈ Λ Q , returns, in at most T steps and with at most T qubits, a set of points v ∈ Λ with ∥ v − t ∥≤ 1 . With probability at least 1 − ε this set is { v ∈ Λ : ∥ v − t ∥≤ 1 } . (b) (Gaussian sampling) Let Σ be a positive definite operator on Λ R that is symmetric with respect to b and has a rational matrix, let c ∈ Λ Q , and suppose that (Tr Σ − 1 ) 1 / 2 + ( 28 ln(2 /ε ) ∥ Σ − 1 ∥ ) 1 / 2 ≤ (8 π ) 1 / 2 . (Width for radius 1) There is a quantum algorithm that, given Σ and c , returns, in at most T steps and with at most T qubits, an element of Λ ♯ whose distribution is within statistical distance √ ε of D Λ ♯ , Σ ,c . Moreover, there is a unitary circuit of size at most T that maps | 0 ⟩ 171 √ y ∈ Λ ♯ D Λ ♯ , Σ ,c ( y ) 1 / 2 | y ⟩⊗| 0 ⟩ , where y is represented by the integers to within ε of P b ( y, e i ) for the given basis ( e i ) of Λ . Part (a) is proved in Section 27 , and part (b) in Section 28 . A set ( χ i ) as in the hypothesis is computed from the Gram matrix by the Las Vegas algorithm of Theorem 1.4(a) , in an expected number of at most T steps. For Σ = s 2 condition ( Width for radius 1 ) √ reads s ≥ ( √ m + (28 ln (2 /ε )) 1 / 2 ) / 8 π , and the right-hand side is ( (8 π ) − 1 / 2 + o (1) ) √ m if ln (1 /ε ) = o ( m ); the corresponding constant in Theorem 1.4(c) is (2 π ) − 1 / 2 . For Σ = s 2 , ε = 2 − m and large m condition ( Width for radius 1 ) is more restrictive than ( Width ).

26.3 Theorem 26.3. Theorem 26.3 (Integral forms on ideals; short vectors in ideals) . There is an absolute constant C such that each of the following two problems is solved by a Las Vegas quantum algorithm; here K is a number field of degree n that is Galois over a totally real subfield. On an input of at most β bits, where β ≥ 2 , the expected number of steps is at most k log n T ( n, β ) , and the number of qubits is at most T ( n, β ) . 172 (a) Given K and a fractional ideal m of O K , compute elements θ c ∈ K with c ( θ c ) = θ c , for ) c ∈ C Tr K/ Q ( θ c x c ( y ) c ∈ C , and a rational number a > 0 such that the form b ( x, y ) = P is integral on m , and 1 for all x ∈ K , a ≤ CnZ Nm( m ) − 2 /n . 3 a ∥ x ∥ 2 ≤ b ( x, x ) ≤ a ∥ x ∥ 2 (b) Given K and a fractional ideal I of O K , compute linearly independent y 1 , . . . , y n ∈ I with ∥ y i ∥≤ Cn 3 / 2 Z 1 / 2 rd K Nm( I ) 1 /n ≤ CnZ 1 / 2 rd K λ 1 ( I ) . Theorem 26.3 is proved in Section 30.2 , using the lemmas of Section 29 . Ideals of subfields of K , and samples from discrete Gaussians on ideals, are treated in Propositions 30.5 and 30.6 .

31.1 Theorem 31.1. Theorem 31.1 (Orthogonal decomposition) . There is a quantum algorithm that, given a symmetric positive definite matrix G ∈ Q m × m and a number 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , computes, in at most T m ( m, β ) steps and in quantum space at most T 1 ( m, β ) , a matrix U ∈ GL m ( Z ) such that U T GU is block diagonal. With probability at least 1 − ε the blocks of U T GU are Gram matrices of the indecomposable orthogonal summands of the lattice Z m with the inner product x T Gy . If G = B T B with B ∈ GL m ( Z ) , then with probability at least 1 − ε the matrix U T GU is the identity, and BU is a signed permutation matrix. Theorem 31.1 is derived from the case N = L of the following theorem.

31.5 Theorem 31.5. Theorem 31.5 (Modules over power-of-two cyclotomic rings) . There is a quantum algorithm with the following properties. Its input, of at most β bits in total, where β ≥ 2 , consists of Gram matrices of integral lattices Λ and Λ ′ of rank m = ue that are modules over Z [ ζ ] , where e is a power of two and ζ a root of unity of order 2 e , of the matrices of ζ on Λ and Λ ′ , and of a number 0 < ε ≤ 1 2 . It returns, in at most T 1 ( m, β ) + 2 u ( u +1) / 2 u 3 log m m (5 / 2) log m T 0 ( m, β ) steps and in quantum space at most T 1 ( m, β ) , Z [ ζ ] -linear isometries φ i : Λ → Λ ′ and α j : Λ → Λ . With probability at least 1 − ε the α j generate a 2 -group P , and every Z [ ζ ] -linear isometry Λ → Λ ′ is equal to φ i α for exactly one pair ( i, α ) with α ∈ P . Here Z [ ζ ] ∼ = Z [ x ] / ( x e + 1); the numbers e and u correspond to the ring degree n and the rank k of a module lattice (Definition 9.3 ), on which, in addition, ζ acts as an isometry. For u = 1, if ζ acts as an isometry on both lattices, the problem of Theorem 31.5 can be solved in classical polynomial time ([ DPPvW22 , Section 1], [ LS19 , Theorem 1.3]; see Section 31.6 ). If Λ ′ is the orthogonal sum of u copies of the standard Z [ ζ ]-lattice (Section 39.4 ) and there is a Z [ ζ ]-linear isometry Λ → Λ ′ , then one such isometry is computed within a bound that contains no factor 2 u ( u +1) / 2 ; see the first of the further results below. For an arbitrary integral lattice X the following definition gives a normal 2-subgroup P ( X ♯ , X ) of the automorphism group of X .

31.7 Theorem 31.7. Theorem 31.7 (The group P ( X ♯ , X ); Barnes–Wall lattices) . Let X be an integral lattice of rank n ≥ 2 , let 0 < ε ≤ 1 2 , and let the inputs below have at most β bits, where β ≥ 2 . 194 (a) The group P ( X ♯ , X ) is a normal 2 -subgroup of O( X ) , and φ P ( X ♯ , X ) φ − 1 = P ( X ′ ♯ , X ′ ) for every isometry φ : X → X ′ . There is a quantum algorithm that, given ε and a Gram matrix of X , computes, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , elements of P ( X ♯ , X ) , which generate it with probability at least 1 − ε . (b) Suppose that the elements of P ( X ♯ , X ) span End X Q . There is a quantum algorithm that, given Gram matrices of X and of a lattice X ′ , and ε , returns, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , isometries X → X ′ . With probability at least 1 − ε these are all the isometries. (c) The hypothesis of (b) is satisfied by the Barnes–Wall lattices X (Definition 41.4 ) of rank n = 4 j ≥ 4 over Z , scaled so that the discriminant group X ♯ /X is isomorphic to F n/ 2 . 2 The lattices X in (c) are 2-modular, that is, isometric to X ♯ with twice the form (see the proof of Theorem 31.7 ); the Barnes–Wall lattices of rank 2 · 4 j over Z , such as E 8 , are unimodular in a suitable scaling (Lemma 41.5(b) and (c) ). For the lattices X in (c) other scalings reduce to the given one: if G is a rational Gram matrix of X with respect to a positive multiple of its form, then G and the Gram matrix of the lattice X ′ in (b) are multiplied by the number a > 0 with a n det G = 2 n/ 2 , which is rational because aG has integer entries. The following results are proved in Sections 39 , 40 and 42 ; the inputs Further results. have at most β bits, where β ≥ 2, and contain a number 0 < ε ≤ 1 2 . • Let A be a connected CM-order, and Λ an A -lattice of rank m over Z that is A - linearly isometric to the orthogonal sum A u of u copies of the standard A -lattice (Section 39.4 ). An A -linear isometry Λ → A u can be computed in at most T u ( m, β ) steps, with probability at least 1 − ε (Corollary 39.8 and Remark 39.9 ). For u = 1 it can be computed in classical polynomial time [ LS19 , Theorem 1.5]. For A = Z [ ζ ] this is the problem of Theorem 31.5 for Λ ′ = A u , except that an isometry is assumed to exist and only one is computed; neither statement is a special case of the other. The algorithm of Theorem 31.5 obtains all Z [ ζ ]-linear isometries, for arbitrary Λ and Λ ′ , from isometries of Λ ⊥ Λ ′ that interchange Λ and Λ ′ , and its bound contains the factor 2 u ( u +1) / 2 . That of Corollary 39.8 decomposes Λ, by means of the A -linear changes of sign, into u pairwise orthogonal submodules that are isomorphic to the standard A -lattice, and applies [ LS19 , Theorem 1.5] to each of them. • Theorem 31.5 is a special case of Theorem 40.3 , which concerns integral lattices Λ with an endomorphism π such that 2Λ ⊆ π Λ and π e Λ ⊆ 2Λ for some e ≥ 1. • Let G 1 = U T G 2 U with symmetric positive definite matrices G 1 , G 2 ∈ Z m × m and U ∈ GL m ( Z ), and let c ≥ 3 be an integer. The graph of U is an orthogonal summand of an integral lattice that is determined by G 1 , G 2 , c and the residue of U modulo c (Proposition 42.1 and Remark 42.2 ). • For a symmetric positive definite matrix G ∈ Z m × m , a matrix U as in Theorem 31.1 can be computed in quantum space at most β C ; the exponent in the bound for the number of steps depends on the Gram–Schmidt norm of the standard basis of Z m with respect to the inner product x T Gy (Corollary 42.4 ). 195 • For lattices L that are isometric to the Construction A lattice C + q Z m of a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0, where q is given, an isometry of L onto a given lattice, if there is one, can be computed in at most T m ( m, β )+2 (log 2 m ) C β C steps, with probability at least 1 − ε (Corollary 42.6 ). The reduction of this problem to the isomorphism problems for Z m and for graphs, the hull attack, is due to Ducas and Gibbons [ DG23 , Section 5] for odd primes q , and to Nishimura, Takashima and Miezaki [ NTM25 , Theorems 4.2 and 4.14, Corollary 4.10] for odd prime powers q and, for free codes, for all q that are not divisible by 4. Sections 32 to 35 contain the algorithm for stabilizers in finite 2-groups, Organization. the class states of pairs, their preparation, and the groups in which they hide the images of the groups O( L ; q ). The theorems above are proved in the following sections: Theorem 31.4 Section 36 Theorem 31.2(a) Section 37 Theorem 31.2(b) , Theorem 31.1 Section 39 Theorem 31.5 Section 40 Theorem 31.7 Section 41 The main statements depend on each other as follows; in those marked with an asterisk, and in parts (b) to (d) of Theorem 38.3 , the input contains full-rank sets. • Theorems 32.16 and 34.3 and Proposition 35.3 yield Theorem 36.3 ∗ , on generators of O( L ; q 0 ) for an admissible chain ( q j ) (Definition 35.2 ); Theorem 31.4 ∗ is obtained for the chain of powers of q . Theorems 36.3 and 37.13 yield Theorem 37.14 ∗ , on the groups O( L ; 2 r ). • Theorem 37.14 and Corollary 36.5 yield Theorem 31.2(a) ∗ and, with the proofs of Proposition 27.1 and Corollary 27.2 , Proposition 38.1 ∗ on list decoding. With the proof of Proposition 7.3 , Proposition 38.1 yields Proposition 38.2(a) ∗ on Gaussian sampling; with the proof of Proposition 7.5 , the latter yields Proposition 38.2(b) on short dual vectors, in which no full-rank set is given. With the proofs of Sections 28 and 30 , these statements yield Theorems 38.3 and 38.5 and Corollary 38.4 . • Proposition 38.2(b) yields Proposition 39.3 ; Proposition 39.3 and Theorem 37.14 yield Theorem 31.2(b) , hence Theorem 31.1 , which is used in the proof of Corollary 42.6 . • Theorem 36.3 yields Theorem 39.6 ∗ ; Proposition 39.3 and Theorem 39.6 yield Corol- lary 39.8 and Theorem 40.3 , hence Theorem 31.5 . Thus Theorem 31.5 is derived from Theorem 36.3 , for the admissible chain of Lemma 40.2 , and not from Theorem 31.4 . • Proposition 38.2(b) and Theorem 31.4 yield Theorem 41.3 , hence Theorem 31.7 .

9.6 Lemma 9.6. Lemma 9.6 (Sampling instances and integral lattices) . Let ( b, S, c, ε ) be a sampling instance (Definition 9.5 ) on a lattice L ; let Σ be the operator on L R with S ( x, y ) = b (Σ x, y ) , and c ′ ∈ L ⊗ Q the point with c = b ( c ′ , · ) . (a) The operator Σ is positive definite and symmetric with respect to b , it has a rational matrix, and (Σ , ε ) satisfies the condition ( Width ) of Theorem 1.4 . √ (b) The map y ↦ b ( y, · ) identifies L ♯ = { y ∈ L R : b ( y, L ) ⊆ Z } with L ∨ , and D L ♯ , Σ ,c ′ √ with D L ∨ , S,c . (c) The algorithms A 0 and A 1 of Corollary 1.5 , the second one with the input b , Σ , c ′ and ε for the sampling instance ( b, S, c, ε ) , satisfy (Sampler) . 44

11.11 Proposition 11.11. Proposition 11.11 (The destabilizing sublattice of the embedding lattice over R ) . In the situation of Definition 11.9 let w = 1 2 nd min (Λ) , and let x ∈ Λ with ∥ t − x ∥ < w . Then the saturated rank-one submodule of X that contains ( t − x, 1) is the first nonzero term of the canonical filtration of X . √

12.10 Corollary 12.10. Corollary 12.10 (Ratios σ/q ) . In the situation of Theorem C let σ s = σ e and m = ( c ′ − 1) d , where c ′ ≥ 2 is an integer with θ q t c ′ 0 ≤ q 1 / 2 , and let a > 0 be a real number. (a) Condition ( Large modulus ) holds, and ( Small ratio ) is √ α e ≤ q − 1 /c ′ / (2 η γ 0 c ′ dn ) . 75 (b) If q ≤ n a , then c ′ ≤ 1 6 a ln n . (c) If q ≤ n a , the condition in (a) holds in each of the following three cases: • c ′ = 2 , that is, m = d , and α e ≤ (8 γ 2 0 dnq ) − 1 / 2 ; • c ′ = ⌈ a/ε ⌉ + 1 for an ε > 0 , α e ≤ n − 1 / 2 − ε and 4 γ 2 0 c ′ d ≤ n 2 ε 2 / ( a + ε ) ; • c ′ is the largest integer with θ q t c ′ ( γ 0 θ q t 3 0 ≤ q 1 / 2 , and α e ≤ n − 1 / 2 / 0 ( ad ln n ) 1 / 2 ) . 1

12.13 Lemma 12.13. Lemma 12.13 (Uniqueness of solutions with bounded coefficients) . Let B s , B e ≥ 0 be be uniform. Except with probability, over A , at integers with 2 B e < q , and let A ∈ R m × d q most ( ) m ) n , (4 B s + 1) d ( 2 B s (4 B e + 1) √ n/q every instance ( A, u ) with u ∈ R m q has at most one solution ( s, e ) in which the coefficients of s have absolute values at most B s and those of e at most B e .

13.2 Corollary 13.2. Corollary 13.2 (Short vectors and close vectors; bounds in terms of η det ) . Assume (Sampler) . There are two quantum algorithms with the following properties. Let M be a module lattice of ring degree n and rank k , and λ ≥ η det ( M ) a number with λ 2 a ∈ Q for an integer a ≥ 1 ; the number λ is given by a , in unary, and λ 2 a . Let r = kn and κ r = 1 + 1 / (30 r ) , and let m ∗ be as in Theorem B , with k ∗ = k + 1 . (a) Given M and λ , the first computes, with zero error within 2 C log 2 m ∗ β C steps, linearly independent vectors y 1 , . . . , y r ∈ M of norm at most Φ r λ/κ r . (b) Given M , λ and t ∈ M ⊗ Q , the second computes, with zero error within 2 C log 2 m ∗ β C steps, a vector y ∈ M with ∥ t − y ∥≤ Φ r λ/κ r . The algorithm for (a) follows Regev’s reduction of the computation of short linearly indepen- dent vectors to discrete Gaussian sampling [ Reg09 , Lemma 3.17]; that for (b) is standard (compare [ Kle00 , GPV08 ]). 83

16.6 Proposition 16.6. Proposition 16.6 (An upper bound for functions on shapes) . Let p be a concave function on { 0 , . . . , δ } with p (0) = 0 , and H a real function on the set of all shapes with H (0) = 0 and the following properties. (Subadditivity) H ( ν + ν ′ ) ≤ H ( ν ) + H ( ν ′ ) for all shapes ν , ν ′ . (Rank-one bound) H ( k ω δ ) ≤ 2 k p ( δ ) + c ϕ for k ≥ 1 . 1 (Square-root bound) H ( ν ) ≤ 2 max λ ≤ 2 ν H ( λ ) + ϑ 0 + z ( l ) for shapes ν with l columns, 1 ≤ l ≤ 1 2 D . (Weighted bound) For 0 < g < δ and M < m = 2 j ≤ D , n X ( 1 ) o H ( m ω g ) ≤ max 2 m p ( g ) , ln + c Q + 2 . 2 H ( ν ( α )) α ∈P j w α exp Then H satisfies ( Shape bound ) for A ∗ and p . The four properties correspond, in this order, to (Product) , (Rank one) , (Square root) and (Improvement) of Proposition 17.9 . The proof of Proposition 16.6 is given in Section 16.4 . 103

23.6 Lemma 23.6. Lemma 23.6 (Recurrence for the number of steps) . Let t N ( β ′ ) be the least number T such that RankTwo N solves its problem in an expected number of at most T steps, conditionally on the history, for every Gaussian sampling oracle and on all inputs of at most β ′ bits; let t N ( β ′ ) = ∞ if there is no such number. There are constants c and c ′ , which depend on c s only, such that for all powers of two N ≥ 2 and all β ′ ) and t N ( β ′ ) ≤ 2 c ′ ln 2 2 N β ′ c . (23.2) t N ( β ′ ) ≤ (2 Nβ ′ ) c ( 1 + t N/ 2 ((2 N ) c ) The argument of t N/ 2 does not depend on β ′ : the numbers r and κ for which an improvement step calls the rank-two oracle depend on N , δ and D only, and the parameter t of g r,t is replaced by ˜ t (Lemma 22.1 ). If this argument were a power of 2 Nβ ′ , the exponent of β ′ would be multiplied by a constant for each of the log N rings.

24.9 Corollary 24.9. Corollary 24.9 (Membership in NP ∩ coNP ) . Let k 0 ≥ 1 , and consider the module lattices of rank at most k 0 over the rings Z [ x ] / ( x n + 1) , with rational inner products, where n ranges over the powers of two (Definition 9.3 ) . The set of those that are semistable is in NP ∩ coNP , 158 and so is the set of triples (Λ , j, λ 2 ) of such a module lattice Λ , semistable or not, an integer 1 ≤ j ≤ rk Z Λ and a rational number λ 2 > 0 with nd j (Λ) ≤ λ (Definition 10.9 ) .

25.17 Corollary 25.17. Corollary 25.17 (Certificates for the canonical polygon) . Let U be a lattice of rank δ ≥ 2 over O N , let W consist of the terms of its canonical filtration, and 0 < η ≤ 1 . For every integer m ≥ 1 with 3 ln 2 N + 5 4 δ 2 ln ( m + δ ) ≤ 2 η m , in particular for every integer m ≥ 3 δ 2 ln(2 δN/η ) /η , there is a certificate that p U ≤ p W + η , with the exponent m .

29.2 Lemma 29.2. Lemma 29.2 (Norm of the dual ideal; lower bound for the first minimum) . Let K be a number field of degree n , and I a fractional ideal of O K . Then Nm( I ∨ ) = rd − n ∥ x ∥ 2 ≥ n | Nm K/ Q ( x ) | 2 /n ≥ n Nm( I ) 2 /n ( x ∈ I \ 0) . (29.1) K Nm( I ) − 1 , Both assertions are well known; see [ LPR13a , Lemma 2.9 and Section 2.3.6].

32.8 Lemma 32.8. Lemma 32.8 (Phase estimation) . In the situation of Definition 32.7 let Ξ be a ∆( A ′ ) - invariant vector in the Hilbert space of a G -register with representation ∆ . Phase estimation maps X | 0 ⟩⊗ Ξ ⟼ (32.2) η ∈ F µ 2 | η ⟩⊗ P η Ξ . z ( − 1) η · z ∆( ϕ ( z )) Ξ, where ∆( ϕ ( z )) Ξ

D.5 Lemma D.5. Lemma D.5 (Number of steps in terms of the number of calls) . Let Λ , β and m ∗ be as in Theorem A . For every sampling oracle, every initial segment of an execution of Find on Λ consists of at most ( I + 1) 2 C log 2 2 n ( m ∗ β ) C steps, where I is the total number of calls to the sampling oracle and of generations of random bits in this segment.

## Mandatory obligation IDs

baseline-source
