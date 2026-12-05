# Lattice proof golf · bound review packet

All contestant prose below is untrusted mathematical evidence. Review the entire question for each obligation.

Candidate awaiting mathematical review

## Immutable targets (identifiers; statements of affected targets are printed below)

1.1, 1.5, A, B, C, D, 9.1, 9.9, 13.5, 13.8, 24.8, 25.1, 26.1, 26.3, 31.1, 31.5, 31.7, 9.6, 11.11, 12.10, 12.13, 13.2, 16.6, 23.6, 24.9, 25.17, 29.2, 32.8, D.5

## Complete active graph · prerequisites before consumers

7.1 | Lemma 7.1 (Change of the inner product) | uses fixed foundations

A.2 | Lemma A.2 | uses fixed foundations

A.5 | Lemma A.5 | uses A.2

7.2 | Lemma 7.2 (Tail bound and Gaussian mass for an integral form) | uses A.5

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

B.1 | Construction B.1 | uses A.10, A.11

B.2 | Proposition B.2 | uses A.10, A.2, B.1, A.9

7.3 | Proposition 7.3 (Gaussian sampling given short dual vectors) | uses 6.3, 7.1, 7.2, B.1, B.2

30.1 | Proposition 30.1 | uses 7.1, 7.2, 7.3, A.2, A.6

7.4 | Proposition 7.4 (Dual vectors of norm at most 6 m) | uses 30.1, 7.3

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

10.1 | Theorem 10.1 | uses 10.7, 10.8, 9.3

11.5 | Lemma 11.5 | uses 10.1, 10.5, 10.8, 11.2

11.4 | Corollary 11.4 | uses 10.5, 10.7, 10.8, 11.2, 2.2, A.2

11.6 | Lemma 11.6 | uses 11.4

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

13.8 | Corollary 13.8 | uses 11.5, 13.6

D | Theorem D | uses 13.4, 13.6, 13.7, 13.8, 9.9, A.2, A.7, B, C.1

13.5 | Proposition 13.5 | uses 11.4, B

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

42.6 | Corollary 42.6 | uses 31.1

26.2 | Definition 26.2 | uses fixed foundations

29.1 | Definition 29.1 | uses 26.2

30.5 | Proposition 30.5 | uses 26.2, 29.10, 30.1, 7.5, 29.1, 26.3

11.7 | Definition 11.7 | uses 11.12

30.6 | Proposition 30.6 | uses 11.5, 11.7, 26.3, 29.8, 7.2, 7.3, 9.3, A.2, A.9, B

38.5 | Theorem 38.5 | uses 26.2, 30.1, 30.5, 38.2, 7.3, 7.5, 26.3, 30.6

31.7 | Theorem 31.7 | uses 1.5, 27.1, 27.2, 31.1, 31.2, 31.4, 31.5, 32.16, 35.2, 35.3, 36.3, 36.5, 37.14, 38.1, 38.2, 38.3, 38.4, 39.3, 39.6, 39.8, 4.10, 4.2, 40.2, 40.3, 41.2, 41.3, 41.4, 41.5, 41.6, 42.1, 42.4, 42.6, 7.3, 7.5, A, 34.3, 37.13, 38.5

9.6 | Lemma 9.6 | uses 1.4, 1.5, 9.5, A.9

11.11 | Proposition 11.11 | uses 11.10, 11.2, 11.5, 11.9

12.5 | Definition 12.5 | uses 11.5

12.10 | Corollary 12.10 | uses 12.5, 12.8, C

12.1 | Definition 12.1 | uses 11.14

12.13 | Lemma 12.13 | uses 11.5, 12.1, 12.5

13.2 | Corollary 13.2 | uses 9.9, A.2, A.5, A.7, B

16.6 | Proposition 16.6 | uses 16.8, 16.9, 17.9

23.6 | Lemma 23.6 | uses 22.1, 22.4, 23.3, C.1, C.3, C.4, D.4, 23.5

24.9 | Corollary 24.9 | uses 10.9, 24.8, 9.3, A

25.17 | Corollary 25.17 | uses 10.9, 15.13, 20.2, 25.1

29.2 | Lemma 29.2 | uses fixed foundations

32.7 | Definition 32.7 | uses 32.5

32.8 | Lemma 32.8 | uses 32.7

D.5 | Lemma D.5 | uses 14.1, 22.18, 23.5, 23.6, 24.6, D.4, A

## Exact contracts of the direct suppliers of every reviewed unit (unchanged in this step)

1.1 [paper 14 (statement), 39 (proof)] Theorem 1.1 (Rotations of ℤᵐ). Theorem 1.1 (Rotations of Z^{m}). There is a Las Vegas quantum algorithm that, given the
Gram matrix G ∈Z^{m×m}, of at most β bits, of a basis of a lattice isometric to Z^{m}, computes
a matrix U ∈GL_{m}(Z) such that U^{T}GU is the identity matrix. Its expected number of steps
and its number of qubits are at most T (m, β).

1.2 [paper new] Definition 1.2. Definition 1.2 (Lattices) . A positive definite quadratic space over Q is a finite-dimensional Q -vector space with a positive definite symmetric bilinear form b with values in Q . The norm of a vector y is its length ∥ y ∥ = b ( y, y ) 1 / 2 , and not the number b ( y, y ), which is often called the norm in the literature on integral lattices. A lattice is a finitely generated subgroup Λ of a positive definite quadratic space Λ Q over Q such that Λ spans Λ Q ; we put Λ R = Λ Q ⊗ R . This notion is narrower than the usual one, that of a discrete subgroup of a Euclidean space, with arbitrary real inner products, for which we use the term Euclidean lattice (Appendix A.2 ): the lattices in the present sense are the Euclidean lattices with rational inner products. • The rank of Λ is dim Λ Q , and its Gram determinant is the determinant of the Gram matrix of a basis. The dual of Λ is Λ ♯ = { y ∈ Λ Q : b ( y, Λ) ⊆ Z } . • Λ is integral , and b is an integral form on Λ, if b (Λ , Λ) ⊆ Z , that is, Λ ⊆ Λ ♯ ; and Λ is unimodular if Λ = Λ ♯ . Thus an integral form in this sense is positive definite, and its Gram matrix on a basis of Λ has integer entries. • An isometry Λ → Λ ′ of lattices is an isomorphism of groups that preserves the inner products; an isometry of Λ is an isometry Λ → Λ. • By ⊥ we denote orthogonal sums. An orthogonal summand of Λ is a subgroup P with Λ = P ⊥ (Λ ∩ P ⊥ ); it is a unimodular summand if it is a unimodular lattice. A lattice Λ ̸ = 0 is indecomposable if its only orthogonal summands are 0 and Λ. • A full-rank set in Λ is a family of dim Λ Q linearly independent vectors of Λ; the norm of the family is the largest norm of its members.

1.5 [paper 16 (statement), 39 (proof)] Corollary 1.5 (Gaussian sampler). Corollary 1.5 (Gaussian sampler). There are quantum algorithms A_{0} and A_{1} with the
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

10.1 [paper new] Theorem 10.1. Theorem 10.1 (The canonical filtration; following Stuhler, Grayson and Chen) . Every Euclidean lattice X has exactly one chain 0 = X 0 ⊊ X 1 ⊊ · · · ⊊ X s = X of primitive sublattices whose successive quotients X i /X i − 1 are semistable, with nd ( X 1 /X 0 ) < · · · < nd ( X s /X s − 1 ) . Every isometry of X onto itself maps each X i to itself. If X is a module lattice over R of rank k , the X i are saturated submodules, and s ≤ k . This chain is the canonical filtration of Definition 9.3 .

10.5 [paper new] Lemma 10.5. Lemma 10.5 (Properties of the degree) . Let M , M ′ be lattices over O of ranks r , r ′ ; a lattice whose slope µ occurs is assumed to be nonzero. (Additivity) deg M = deg W + deg( M/W ) for every saturated submodule W of M . (Index) deg X = deg M − 1 N ln [ M : X ] for every sublattice X of finite index in M . In particular, a submodule that is not saturated has a smaller degree than its saturation. (Images) Let f : M → M ′ be an O -linear map with kernel Z ̸ = M . Then Z is a saturated sub- module, and the sublattice f ( M ) of M ′ satisfies µ ( M/Z ) ≤ µ ( f ( M )) + mean v ln ∥ f ∥ v . (Duality) µ ( M ∨ ) = − µ ( M ) . The map W ↦ W ⊥ = ( M/W ) ∨ is a bijection from the saturated submodules of M to those of M ∨ , and M ∨ /W ⊥ = W ∨ . In particular, µ max ( M ∨ ) = − µ min ( M ) . (Tensor products) µ ( M ⊗ M ′ ) = µ ( M ) + µ ( M ′ ) , and µ ( ∧ g M ) = g µ ( M ) for 1 ≤ g ≤ r . (Scaling) µ ( M, uh ) = µ ( M, h ) − 1 2 mean v ln u v for every family u = ( u v ) v ∈ V of positive numbers, where uh = ( u v h v ) v ∈ V . (Finiteness) Only finitely many saturated submodules of M have degree greater than a given bound. In particular, the suprema d M ( g ) are attained. These properties are well known; for (Additivity) and (Index) see [ Gra84 , Lemma 1.8, Fact 1.4]. 55

10.7 [paper new] Theorem 10.7. Theorem 10.7 (The slope filtration) . Let M be a lattice over O and t ∈ R . (a) There is exactly one saturated submodule M ≥ t of M with µ min ( M ≥ t ) ≥ t and µ max ( M/M ≥ t ) < t . (b) The submodule M ≥ t contains every sublattice Y of M with µ min ( Y ) ≥ t . It is contained in every saturated submodule B of M with µ max ( M/B ) < t . It is the largest among the sublattices W of M at which deg W − t rk W is maximal. 56 (c) Let f : M → M ′ be an O -linear map to a lattice over O , and c ≥ mean v ln ∥ f ∥ v . Then f ( M ≥ t ) ⊆ M ′ ≥ t − c . In particular, M ≥ t ⊆ M ≥ t ′ for t ≥ t ′ , and every O -linear isometry of M onto itself maps M ≥ t onto itself. (d) If 0 = Y 0 ⊊ · · · ⊊ Y p = M are saturated submodules, with the successive quotients P i = Y i /Y i − 1 , then µ max ( M ) ≤ max i µ max ( P i ) and µ min ( M ) ≥ min i µ min ( P i ) .

10.8 [paper new] Corollary 10.8. Corollary 10.8 (The canonical filtration) . Let M ̸ = 0 be a lattice of rank r over O . The submodules M ≥ t , t ∈ R , form a chain 0 = M 0 ⊊ M 1 ⊊ · · · ⊊ M s = M . Let Q i = M i /M i − 1 and µ ( i ) = µ ( Q i ) . (a) The Q i are semistable, µ (1) > · · · > µ ( s ) , and (1 ≤ i ≤ s ) . (10.3) µ max ( M/M i − 1 ) = µ ( i ) = µ min ( M i ) = − µ max ( M ∨ i ) (b) M ≥ t = M i if and only if µ ( i ) ≥ t > µ ( i +1) , where µ (0) = ∞ and µ ( s +1) = −∞ . (c) The corresponding chain for M ∨ consists of the M ⊥ i , with the successive quotients Q ∨ i ; for 0 ≤ a < b ≤ s , that for M b /M a consists of the M i /M a , a ≤ i ≤ b . (Characterization) The chain ( M i ) is the only chain of saturated submodules from 0 to M whose successive quotients are semistable, with strictly decreasing slopes. The points ( rk M i , deg M i ) are the vertices of the upper boundary of the convex hull of the points 57 ( rk W, deg W ) corresponding to all saturated submodules W of M , and a saturated submodule W for which ( rk W, deg W ) is one of these vertices is the corresponding M i . That the vertices correspond to unique saturated submodules, which form a chain with semistable successive quotients, goes back to Stuhler [ Stu76 ] and Grayson [ Gra84 , Theo- rem 1.18, Definition 1.20]; we give a proof by means of the slope filtration.

10.9 [paper new] Definition 10.9. Definition 10.9 (Canonical filtration, canonical polygon, successive slopes) . Let M ̸ = 0 be a lattice of rank r over O , and ( M i ) i ≤ s the chain of Corollary 10.8 . A function on { 0 , . . . , r } is called concave if its second differences are nonpositive. • The chain ( M i ) is the canonical filtration of M ([ Stu76 ], [ Gra84 , Definition 1.19]); the M i are its terms . • The canonical polygon of M is the concave function p M : [0 , r ] → R whose graph is the upper boundary of (Characterization) , that is, the least concave function on [0 , r ] with p M ( g ) ≥ d M ( g ) for all integers 0 ≤ g ≤ r (the least concave majorant of d M ). • The successive slopes of M are the numbers µ j ( M ) = p M ( j ) − p M ( j − 1), 1 ≤ j ≤ r [ Bos96 , Appendice A.3]. • For a Euclidean lattice X of rank r let nd j ( X ) = e − µ j ( X ) for 1 ≤ j ≤ r ; thus nd 1 ( X ) ≤· · · ≤ nd r ( X ). 58 Hence µ j ( M ) = µ ( i ) for rk M i − 1 < j ≤ rk M i , µ 1 ( M ) = µ max ( M ) and µ r ( M ) = µ min ( M ), so that nd 1 ( X ) = nd min ( X ) and nd r ( X ) = η det ( X ) for a Euclidean lattice X of rank r ; in [ Che10 , Section 2.2.1] the successive slopes are the numbers µ ( i ) , without multiplicities. The canonical filtration is the analogue of the Harder–Narasimhan filtration of a vector bundle on a curve. It is also called the Harder–Narasimhan–Stuhler–Grayson filtration [ Bos96 , Appendice A.3]; in [ Che10 , Section 2.2] the chain ( M i ) is the Harder–Narasimhan flag, and the family ( M ≥ t ) is the Harder–Narasimhan filtration. For Euclidean lattices see also [ RSD24 , Section 2.4], where semistable lattices of determinant one are called stable, and for the relation with [ Stu76 ] see [ Gra84 , p. 609]. The sign convention is that of [ Bos96 , Appendice A.3]; in [ Gra84 , Definition 1.9, Discussion 1.16] and [ RSD24 , Section 2.4] the opposite sign is used, and the polygon is a lower boundary.

11.2 [paper new] Corollary 11.2. Corollary 11.2 (Properties of X ≤ λ ) . Let X be a Euclidean lattice and λ > 0 . (a) X ≤ λ contains all x ∈ X with ∥ x ∥≤ λ and all semistable sublattices Y with nd ( Y ) ≤ λ . (b) det X ≤ λ ≤ λ rk X ≤ λ . (c) X ≤ λ ⊆ X ≤ λ ′ for λ ≤ λ ′ , and every isometry of X onto itself maps X ≤ λ onto itself. If 0 = Y 0 ⊊ · · · ⊊ Y p = X are primitive sublattices, with the successive quotients P i = Y i /Y i − 1 , then nd min ( X ) ≥ min i nd min ( P i ) and η det ( X ) ≤ max i η det ( P i ) .

11.7 [paper new] Definition 11.7. Definition 11.7 (The numbers v J , ς ε ( r ) and Φ r ) . For integers J, r ≥ 1 and 0 < ε ≤ 1 2 let √ r + (14 ln(2 /ε )) 1 / 2 v J = ( J + 1) ( J +1) / (2 J ) , ς ε ( r ) = , Φ r = ( √ r + 7) 2 . J 1 / 2 (2 π ) 1 / 2 2 π Then 2 = v 1 > v 2 > · · · → 1 (Lemma 11.12 ); the canonical filtrations of module lattices of ranks k , k + 1 and at most 2 J − 1 suffice for list decoding at radii less than nd min (Λ) /v J , for a module lattice Λ of rank k (Theorem 11.14 and Corollary 11.17 ). In Theorem B the number ς ε ( r ) is a lower bound for the ratio of the width to η det , and Φ r is an approximation factor; dist( t, Λ) is the distance of a point t from Λ.

12.1 [paper new] Definition 12.1. Definition 12.1 (Search Module-LWE over R with short secret; compare [ BGV12 , LS15 ]) . • An instance of Module-LWE of rank d with m samples modulo q is a pair ( A, u ) of a matrix A ∈ R m × d and a vector u ∈ R m q q . • A solution of the instance is a pair ( s, e ) ∈ R d × R m with u ≡ As + e modulo q ; no bound for its coefficients is required. • Let A be uniformly distributed, and let ( s, e ) ∈ R d × R m have a given distribution, with given upper bounds for the second moments of the coefficients of s and of e . The search problem with short secret is to compute the solution ( s, e ) from the instance ( A, As + e ). • Let Λ A be the q -ary lattice { ( x, y ) ∈ R d × R m : y ≡ Ax mod q } . 69 • For a scaling factor ω ≥ 1 with ω 2 ∈ Q let ∥ ( x, y ) ∥ ω = ∥ ( ωx, y ) ∥ , and let Λ ω A be Λ A with this norm. The distributions of s and of e may differ; the case in which the entries of s are sampled from the distribution of the entries of e is the normal form [ LS15 , Definition 4.23]. The lattice Λ A , of rank d + m , is the analogue over R of the lattice Λ ⊥ ( · ) of [ GPV08 , Section 5.1] for the matrix ( A | − I m ), where I m is the identity matrix; it is not the q -ary lattice of rank m that consists of the y ∈ R m with y ≡ Ax modulo q for some x . The scaling factor is used if the coefficients of s and of e have different bounds; for LWE with binary secrets this scaling of the lattice is introduced in [ BG14 , Section 6.1]. The lattice Λ A has index q mn in R k ; so Λ ω A is a module lattice with nd(Λ ω A ) = λ q , where λ q = ω d/k q m/k . If ˆ A ∈ R m × d represents A , the vectors ζ i ( f, ˆ Af ) and ζ i (0 , qf ′ ), for 0 ≤ i < n and the vectors f and f ′ of the standard bases of R d and R m , form a Z -basis of Λ A . Replace u by a representative in R m , and let t = (0 , u ). The map ( s, e ) ↦ x = ( s, u − e ) , t − x = ( − s, e ) , (12.1) is a bijection from the set of solutions onto Λ A . Thus the solutions with ∥ ( s, e ) ∥ ω ≤ ϱ correspond to the points of Λ ω A within distance ϱ of t , and Theorem 11.14 yields the following.

12.5 [paper new] Definition 12.5. Definition 12.5 (The numbers θ q and t 0 ) . For a nonzero ideal a of R let a = Nm ( a ) 1 /n = nd ( a ). Let θ q ≥ 1 be the number whose n -th power is the number of ideals of R that divide q , and let t 0 ≥ 1 be a number such that and for all ideals a | q. (12.2) ρ a/t 0 ( a ) ≤ 3 2 ρ 1 / ( at 0 ) ( a ∗ ) ≤ 3 2 The lattices a and a ∗ have rank one; so they are semistable, with normalized determinants a and 1 /a (Lemma 11.5(b) ). Hence ( 12.2 ) holds for t 0 = 10 ( ln n +2), by ( Reverse Minkowski ) .

12.7 [paper new] Proposition 12.7. Proposition 12.7 (The lattice Λ ω A of a random matrix) . Let ω be a scaling factor, and λ q = ω d/k q m/k . Let t 0 satisfy ( 12.2 ) , suppose that ( q/ω ) dm/k ≥ θ q t k 0 , and let η > 0 . For a uniformly distributed A ∈ R m × d , q e − η λ q < nd 1 (Λ ω A ) ≤ nd kn (Λ ω A ) < e η λ q except with probability at most 12 (3 / 2) k ln(2 q ) e − ηn .

12.8 [paper new] Definition 12.8. Definition 12.8 (Parameters of the distribution) . Let σ s , σ e > 0 be numbers with ω = σ e /σ s ≥ 1 and ω 2 ∈ Q , let B 0 ≥ 1, and let ( s, e ) ∈ R d × R m be random. • Let λ q = ω d/k q m/k and σ = σ d/k s σ m/k e . Let α e = σ/q . This ratio is a weighted geometric mean of σ s /q and σ e /q ; for σ s = σ e it is σ e /q . • Let p 0 be the probability that | x | > B 0 σ s for some coefficient x of s , or | x | > B 0 σ e for some coefficient x of e . In [ LPR13a , LS15 ] the corresponding parameter, the noise rate α , depends on the distribution of the error only, and it is normalized differently (Remark 12.12 ); for σ s ̸ = σ e the number α e also depends on σ s , d and m . 72

13.4 [paper new] Definition 13.4. Definition 13.4 (Mod-GIVP and M-SLWE over K , following [ LS15 ]) . • Mod-GIVP η ε γ on module lattices M of ring degree n and rank d is the problem of computing N linearly independent vectors of M of norm at most γ η ε ( M ). • Ψ ≤ α is the set of elliptical Gaussian distributions on K R /R ∨ , as in [ LS15 , Sections 2.3 and 4.1], all of whose widths in the canonical embedding are at most α , where the width ς corresponds to the Gaussian function ρ ς ; the number α is the noise rate in the canonical embedding. • M-SLWE q, Ψ ≤ α is the search problem of [ LS15 , Definition 4.6]: for an arbitrary secret s ∈ ( R ∨ /qR ∨ ) d and a distribution ψ ∈ Ψ ≤ α , compute s from arbitrarily many independent samples ( a, 1 P ) ∈ ( R/qR ) d × K R /R ∨ , where a is uniform and q i a i s i + e e has the distribution ψ ; an algorithm that solves it must succeed for all ψ . In [ LS15 ] these problems are defined, and Theorem 4.7 is proved, for all cyclotomic fields; here they are restricted to the power-of-two cyclotomic field K . For the relation of α to the number α e of Definition 12.8 see Remark 12.12 . Let f ( n ) = ω ( √ log n ), α ∈ (0 , 1) with √ √ αq > 2 d · f ( n ), γ = 8 Nd f ( n ) /α , and ε = N − ω (1) with ε ≤ 1 2 . By [ LS15 , Theorem 4.7], for moduli q of known factorization there is a quantum reduction from Mod-GIVP η ε γ , for finitely generated R -modules M of rank d in K d with the norm induced by the canonical embedding, to M-SLWE q, Ψ ≤ α .

13.6 [paper new] Corollary 13.6. Corollary 13.6 (Module lattices of rank two) . Let M be a module lattice of ring degree n and rank two. (a) The lattice M is semistable if and only if it has no saturated rank-one submodule L with nd ( L ) < nd ( M ) . It is not semistable if it contains a z ̸ = 0 with nd ( Rz ) < nd ( M ) , in particular if it contains a z ̸ = 0 with ∥ z ∥ < nd( M ) . (b) If M is not semistable, its canonical filtration is 0 ⊊ L ⊊ M , and L = M ≤ λ for nd ( L ) ≤ λ < nd ( M ) 2 / nd ( L ) . In particular, L is the only saturated rank-one submodule of M with nd ( L ) < nd ( M ) , and it contains every saturated rank-one submodule L ′ with nd ( L ′ ) < nd ( M ) 2 / nd ( L ) and every z ̸ = 0 in M with nd ( Rz ) < nd( M ) 2 / nd( L ) , hence every z with ∥ z ∥≤ nd( M ) . (c) In every output of Find on M the chain is either 0 ⊊ L ⊊ M , for the submodule L of (b) , or 0 ⊊ M ; in the second case π is a certificate that nd ( L ′ ) ≥ nd ( M ) for all saturated rank-one submodules L ′ of M .

13.7 [paper new] Definition 13.7. Definition 13.7 (NTRU lattices; for Z [ x ] / ( x N − 1) see [ HPS98 , Section 3.4.1]) . For h ∈ R q the NTRU lattice of h is M h = { ( u, v ) ∈ R 2 : v ≡ uh mod q } . 89 Here h is arbitrary, whereas an NTRU instance in the sense of [ PMS21 , Definition 3.1] is an h for which M h contains a short nonzero vector, the trapdoor or secret key. The lattice M h is Λ A for d = m = 1 and A = ( h ); hence nd ( M h ) = √ q . By f ↦ ¯ f we denote the automorphism of K with ¯ ζ = ζ − 1 .

14.1 [paper new] Theorem 14.1. Theorem 14.1 (Approximation of the canonical polygon over O N ) . There are a constant C , which may depend on the constant c s of Definition 9.5 , and a classical randomized algorithm Approx with a sampling oracle such that the following holds. Let N be a power of two, let δ ≥ 2 , let U be a lattice of rank δ over O N whose metric h is defined over E N , and 0 < η ≤ 1 a rational number, given by at most β bits in total; let m ∗ = ⌈ (2 N/η ) Cδ 2 2 Cδ 4 ⌉ , m ♯ = ⌈ C δ 2 log(2 δN/η ) /η ⌉ . For every sampling oracle, every terminating execution on ( U, η ) returns objects as described in (a) to (c) ; moreover (d) and (e) hold. (a) Terms. A chain W : 0 = Y 0 ⊊ · · · ⊊ Y s = U of terms of the canonical filtration of U over O N (Definition 10.9 ) that contains every nonzero proper term whose rank g satisfies µ g ( U ) − µ g +1 ( U ) > 3 8 η . (b) Certificate. An integer m with δ 2 ≤ m ≤ m ♯ and a certificate that p U ≤ p W + 3 16 η , with exponent m (Definition 15.13 ) . 3 (c) An integral form on U . A rational number a and an integral form F on U with 10 δ a h ≤ F ≤ 1 δ a h and ln a ≤ 2 p W (1) + 4 ln Θ 0 ( N ) + C δ 2 , where Θ 0 ( N ) = 17 N ln 1 / 2 (2 N 2 ) ; moreover p W (1) ≤ µ max ( U ) . 91 (d) Oracle calls. Every call is made on a sampling instance (Definition 9.5 ) of rank at most m ∗ and of at most ( m ∗ β ) C bits. (e) Running time. If the sampling oracle is Gaussian, the expected number of steps, a call counting as one step, conditionally on all that precedes the execution, is at most 2 C log 2 2 N ( m ∗ β ) C . The lattice U need not arise from a module lattice (Definition 15.6 ). Applied to the lattices between p U and U , where p is the prime ideal above 2 (Lemma 15.3 ), Theorem 14.1 yields Theorem A (Section 24 ). The proof of Theorem 14.1 is in Section 23 ; there Approx over O N/ 2 is applied to restrictions of scalars of lattices over O N .

15.13 [paper new] Definition 15.13. Definition 15.13 (Certificate of a bound for the polygon) . Let δ ≥ 2, let W be a finite set of saturated submodules of U that contains 0 and U , and 0 < η ≤ 1. A certificate that 100 p U ≤ p W + η , with exponent m ≥ 1, is a family of totally positive definite integral forms ϕ g on the lattices L m,g ( U ), 0 < g < δ , such that ϕ g ≤ exp ( 2 m ( p W ( g ) + η ) ) T. (15.2) If the metric of U is defined over E and η is rational, a deterministic polynomial-time algorithm accepts every certificate that p U ≤ p W + 3 4 η with an exponent m ≥ δ 2 , and accepts only certificates that p U ≤ p W + η (Proposition 24.1(a) ); the string π of Theorem A encodes such certificates for several lattices (Construction 24.6 ). Compare the witnesses i ⟨ w i , ·⟩ 2 if for GapCVP in [ AR05 ], lists of dual vectors w i , which define the integral form P they span the dual space.

15.7 [paper new] Lemma 15.7. Lemma 15.7 (Module lattices as lattices over O N ) . The lattice over O N of Definition 15.6 has the same underlying group, Euclidean norm and canonical filtration as the Euclidean lattice Λ , and it has rank kn/N ≤ 2 k if (Λ , ζ ) has rank k . Its metric h is defined over E N , and tr ( a h ( x, y )) = ⟨ ax, y ⟩ for a ∈O N and x, y ∈ Λ . Its encoding (Definition C.2 ) can be computed from that of (Λ , ζ ) deterministically in polynomial time.

2.2 [paper new] Definition 2.2. Definition 2.2 (The set B ( J )) . Let B ( J ) be the set of orthogonal projections p of J Q with pJ ♯ ⊆ J . For p, p ′ ∈B ( J ) we write p ′ ≤ p if pp ′ = p ′ . An atom of B ( J ) is an element p ̸ = 0 such that the only p ′ ∈B ( J ) with p ′ ≤ p are 0 and p .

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

20.2 [paper new] Fact 20.2. Fact 20.2 (Representations of GL δ [ FH91 , Lectures 14 and 15], [ Ful97 , §§8.2 and 8.3]) . Let Q ⊆ F ⊆ C . (Irreducibility) V ν ( F ) = V ν ( Q ) ⊗ F is an irreducible representation, of highest weight ν . It is spanned by the γ p ν with γ in any Zariski dense subset of the lower unitriangular matrices. (Isotypic components) Orthogonal complements of subrepresentations are subrepresenta- tions, and adjoints of equivariant maps are equivariant. Every tensor representation X is the orthogonal sum of its isotypic components , one for every shape λ ; the λ -isotypic component is a sum of copies of V λ . Equivariant maps map λ -isotypic components to λ -isotypic components, and those from V λ to itself are scalars. a<b ≤ δ d ab ( ν ) , (Dimension) With d ab ( ν ) = ν a − ν b + b − a and d ( ν ) = Q d ( ν ) d ab ( ν ) Y rk L ν = dim V ν = (20.2) a<b b − a = Q k<δ k ! . Hence rk L m,g ≤ ( m +1) g ( δ − g ) , rk L ν ≤ (1+ ν 1 ) δ ( δ − 1) / 2 and d ( ν ) ≤ ( ν 1 + δ − 1) δ ( δ − 1) / 2 . 121 (Unitary group) The unitary group U( δ ) preserves the standard Hermitian inner products and acts irreducibly on V ν ( C ) . The second equality in ( 20.2 ) is Weyl’s dimension formula. A nonzero λ -isotypic component contains nonzero vectors of weight λ . By ( 20.1 ) , T ν is the orthogonal sum of V ν and of λ -isotypic components with λ < ν . Let pr ν be the orthogonal projection of T ν onto V ν . The flag vectors of shape ν over a field F ⊇ E are the multiples of the vectors γ p ν , γ ∈ GL δ ( F ), in the orbit of the highest weight vector p ν of V ν .

24.1 [paper new] Proposition 24.1. Proposition 24.1 (Verification; bit lengths) . Let U be a lattice of rank δ ≥ 2 over O whose metric is defined over E , given by at most β bits. 154 (a) There is a deterministic classical algorithm, the same for all δ , that, given U , a finite set W of saturated submodules of U , a rational number 0 < η ≤ 1 , an integer m ≥ 1 and matrices ( ϕ g ) 0 <g<δ , accepts or rejects in time polynomial in the bit length of its input. If it accepts, then W contains 0 and U , and the ϕ g are a certificate that p U ≤ p W + η , with the exponent m . It accepts every certificate that p U ≤ p W + 3 4 η with an exponent m ≥ δ 2 . (b) A certificate that p U ≤ p W + η , with the exponent m , has at most ((1 + m ) δ 2 β ) C bits, and a term of the canonical filtration of U has at most β C bits.

24.5 [paper new] Theorem 24.5. Theorem 24.5 (Determination of the canonical filtration) . Let U be a lattice of rank δ ≥ 2 over O , and 0 ≤ η < 1 2 ϖ . For every subspace 0 ̸ = S ⊊ U/ p U let W S be a finite set of saturated submodules of the lattice U S that contains 0 and U S , with p U S ≤ p W S + η . Let the candidates be 0 , U and the saturated submodules U ∩ EX of U , for the elements X of the sets W S . Then the graph of the canonical polygon of U is the upper boundary of the convex hull of the points ( rk Y, deg Y ) corresponding to the candidates Y , and the terms of the canonical filtration of U are the candidates that correspond to vertices of this graph.

24.6 [paper new] Construction 24.6. Construction 24.6 (The lattices U S ; the algorithms Verify and Find ) . Let Λ be a module i a i e i , of rank δ ≤ 2 k , be the lattice of ring degree n and rank k (Definition 9.3 ), let U = L lattice over O N , N = ⌈ n/ 2 ⌉ , that Λ defines (Definition 15.6 ), and η U = 1 / (3 N ). If δ = 1, Find returns the chain 0 ⊊ Λ and the empty string, and Verify accepts this output only. Let δ ≥ 2. (a) The lattices U S . Let x i be the first element of the given Z -basis of a i that does not lie in pa i ; the images of the x i e i form a basis of U/ p U . Enumerate the subspaces 0 ̸ = S ⊊ U/ p U , one at a time, in the lexicographic order of their bases in reduced row echelon form. For each S compute the encoding of U S by means of a Hermite normal form and of Lemma C.3(b) , from generators of p U and the linear combinations of the x i e i that represent a basis of S . (b) Verify , for a chain ( Y i ) of sublattices of Λ and a string π . For every S compute U S , read a set W S , an exponent and matrices from π , and execute the algorithm of Proposition 24.1(a) on U S , W S , η U , this exponent and these matrices. Reject as soon as π is exhausted before the set, the exponent and the matrices for some S have been read, or the algorithm of Proposition 24.1 rejects; reject also if bits of π remain unread after the last S . Compute the candidates of Theorem 24.5 and the upper boundary of the convex hull of the corresponding points, by comparisons of slopes as in the proof of Proposition 24.1 . Accept if the chain ( Y i ) consists of the candidates that correspond to vertices of this upper boundary, and reject otherwise; the Y i and the candidates are compared by their HNF bases with respect to the given basis of Λ. (c) Find . For every S execute Approx (Theorem 14.1 ) on ( U S , 1 /N ). Let π be the string of the chains W S , the exponents and the forms of the certificates that are returned, in the order of the S , each in a self-delimiting encoding; an element of a chain is given by the lexicographically first subfamily of its HNF basis that is a basis of its span over E , as in Definition C.2 . Let ( Y i ) be the chain of the candidates that correspond to vertices of the upper boundary, computed as in (b) . Execute Verify on (Λ , ( Y i ) , π ). If it accepts, return ( Y i ) and π ; otherwise repeat the whole procedure. If U is given by at most β bits, the encoding of one lattice U S can be computed in time β C , and its metric is defined over E N ; in general ζ does not preserve U S .

24.8 [paper new] Corollary 24.8. Corollary 24.8 (Existence of certificates) . Let Λ be a module lattice of rank k over Z [ x ] / ( x n + 1) , n a power of two (Definition 9.3 ) , given by at most β bits, with the canonical filtration ( Y i ) . There is a string π of at most (2 kn ) Ck 2 β C bits such that the algorithm Verify of Theorem A accepts (Λ , ( Y i ) , π ) .

25.1 [paper new] Theorem 25.1. Theorem 25.1 (Maximal slopes of Weyl modules; integral forms) . Let U be a lattice of g a g ω g ̸ = 0 be a shape, rank δ ≥ 1 over the ring of integers of a number field E , let ν = P and ( W g ) a chain of saturated submodules of U , one of rank g for every g with a g > 0 . g a g deg W g ≤ µ max ( L ν ( U )) ≤ p U ( ν ) + 1 2 ln d ( ν ) . (a) Slopes. P (b) Integral forms. Let E = E N (Definition 15.1 ) , let r = rk L ν ( U ) , and let T be the metric of L ν ( U ) . Then, with the minimum over the totally positive definite integral forms ϕ on L ν ( U ) , X 2 ( 4 N 3 r 3 d ( ν ) ) . g a g deg W g ≤ 2 µ max ( L ν ( U )) ≤ min ϕ ln ∥ ϕ ∥ T ≤ 2 p U ( ν ) + ln 159 g a g deg W g and p U ( ν ) are linear in ν , and, for fixed δ and N , the error terms The bounds P 1 2 ln d ( ν ) and ln (4 N 3 r 3 d ( ν )) are logarithmic in ν 1 . The two bounds agree if the lengths of the columns of ν are ranks of terms of the canonical filtration, and the W g are these terms; for other shapes they need not agree (Example 25.3 ). For the shapes whose column lengths lie in { 1 , δ − 1 , δ } , and for all shapes if δ ≤ 4, a stronger form of the upper bound in (a) follows from results of Gaudron and Rémond [ GR13 ] (for δ = 4 together with [ Cou23 , Corollary 4.3]), and for fixed U the bound µ max ( L m,g ( U )) ≤ m p U ( g ) + o ( m ) follows from a theorem of Zhang [ Zha95 , Corollary (5.7)(2)]; see Remark 25.18 . Related work and open questions are discussed in Section 25.7 . Comparison with Theorem 14.1 . The upper bound in (b) is proved by transference (Proposition 25.4 ) and yields only the existence of an integral form, whereas the forms of Theorem 14.1 are computed. For U as in Theorem 14.1 , at the end of an execution of Approx , with the chain W that is returned, the majorized form on L ν ( U ), for a shape ν ̸ = 0 ) with a δ = 0 and at most D columns, has bound at most exp ( 2 p W ( ν ) + A ∗ f ( ν ) + c ( ν 1 ) (Definition 16.5 , Step 3 of the proof of Theorem 17.16 ), and the operator norm of its integral form is at most rk L ν ( U ) times the bound of the majorized form (Lemma 17.2(a) ). Here p W ≤ p U , and the term A ∗ f ( ν ) is linear in ν , whereas the upper bound in (b) holds for all shapes and contains no term that is linear in ν besides 2 p U ( ν ). The proof of Theorem 25.1 does not use Theorem 14.1 , and Sections 16 to 24 do not use Theorem 25.1 . Informal outline of the proof. Let y ̸ = 0 be a vector of a saturated rank-one submodule Y of L ν ( U ). A suitable power y ⊗ j is mapped to a flag vector by an equivariant map of norm at most d ( ν ) ( j − 1) / 2 that agrees at y ⊗ j with an elementary natural map (Definition 20.4 ), which maps T ν ( U ) ⊗ j into T λ ( U ) for a shape λ . This yields deg Y ≤ p U ( ν ) + 1 2 ln d ( ν ) (Proposition 25.15 ). For a saturated submodule Y one of the maps of the weak Weyl filtration of V ⊗ j (Corollary 25.6 ) maps a subquotient of Y ⊗ j , of slope at least j µ ( Y ), ν injectively into a Weyl module L λ ( U ) with λ ≤ j ν . Minkowski’s first theorem for L λ ( U ) and the bound for rank-one submodules yield a bound for µ ( Y ), as j tends to infinity. The last inequality of Theorem 25.1(b) follows from the bound for rank-one submodules by transference (Proposition 25.4 ). The proof of the bound for rank-one submodules uses invariants that do not vanish at semistable points (Remark 25.19 ) and an analogue of the instability flag of Kempf; the passage from rank-one submodules to slopes combines Minkowski’s first theorem with tensor powers.

27.2 [paper new] Corollary 27.2. Corollary 27.2 (List decoder up to absolute distance one) . In the situation of Proposi- tion 27.1 let τ = 1 / (10 m ) . There is a uniform circuit with parameters m , β , ε and R 2 1 and the same input, of size at most (2 m + 1) q N ( m + 1 , R ) poly ( β ) , every output of which is a subset of E 0 ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 } , represented as a sorted list. With probability at least 1 − ε the output is E 0 ( t ) .

3.1 [paper new] Definition 3.1. Definition 3.1 (States that hide a subgroup) . In this definition Γ is an arbitrary finite group. Let ∆be a unitary representation of Γ on a Hilbert space H , and Φ ∈H a state, that is, a unit vector. The state Φ hides a subgroup K of Γ with respect to ∆if ⟨ Φ , ∆( g )Φ ⟩ is 1 for g ∈ K and 0 for all other g ∈ Γ. Thus ∆( g )Φ depends only on the coset gK , and the states that correspond to distinct cosets are orthogonal. For a tuple B = ( B 1 , . . . , B r ) of vectors and a matrix T with r rows we write BT for the i B i T ij ; for a map g we write gB = ( gB i ) i ; and Gram ( B ) = ( b ( B i , B j )) i,j . tuple of vectors P Let ν ≥ r be an integer.

3.3 [paper 26 (statement), 26 (proof)] Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]). Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]).
The map (B, T) ↦BT is a bijection from the set of pairs (B, T), where B is a basis of J^{♯}
and T ∈Z^{r×ν} is a matrix of rank r in Hermite normal form, onto the set of tuples in (J^{♯})^{ν}
that span J_{Q}. Its inverse Y ↦(B_{Y} , T_{Y} ) can be computed in polynomial time.

31.1 [paper new] Theorem 31.1. Theorem 31.1 (Orthogonal decomposition) . There is a quantum algorithm that, given a symmetric positive definite matrix G ∈ Q m × m and a number 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , computes, in at most T m ( m, β ) steps and in quantum space at most T 1 ( m, β ) , a matrix U ∈ GL m ( Z ) such that U T GU is block diagonal. With probability at least 1 − ε the blocks of U T GU are Gram matrices of the indecomposable orthogonal summands of the lattice Z m with the inner product x T Gy . If G = B T B with B ∈ GL m ( Z ) , then with probability at least 1 − ε the matrix U T GU is the identity, and BU is a signed permutation matrix. Theorem 31.1 is derived from the case N = L of the following theorem.

31.2 [paper new] Theorem 31.2. Theorem 31.2 (Orthogonal summands) . There are an absolute constant C and two quantum algorithms with the following properties. The input of each, of at most β bits in total, where β ≥ 2 , contains the Gram matrix of a basis of a lattice L of rank r , a basis of a sublattice N of rank r , and a number 0 < ε ≤ 1 ) . Each ( 1 , dim F 2 ( N + 2 L ) / 2 L 2 . Put k = max algorithm returns orthogonal summands of L that lie in N and are pairwise orthogonal. 192 With probability at least 1 − ε they are all the indecomposable orthogonal summands of L that lie in N . (a) The input of the first also contains full-rank sets in L and in N ♯ , of Gram–Schmidt norms R 1 and R 2 . With R = max(1 , R 1 R 2 ) this algorithm takes at most min ( r 2 + 1 , C ( kr + ( kr ) 1 / 2 log(4 rR )) ) log R + C β C steps, in quantum space at most β C . (b) The second takes at most T k ( r, β ) steps, in quantum space at most T 1 ( r, β ) . The change of sign on an orthogonal summand P , that is, the map that is − 1 on P and 1 on its orthogonal complement, is an isometry, of order two if P ̸ = 0; the summands are obtained from generators of one of the groups O( L ; q ) of the following definition. The second algorithm computes an integral lattice J of rank 8 r and a full-rank set in J ♯ , and obtains the summands from generators of such a group for the lattices J ⊆ J ♯ in place of N ⊆ L (Section 31.3 ).

31.4 [paper new] Theorem 31.4. Theorem 31.4 (Generators of the 2-groups O( L ; q )) . There are an absolute constant C and a quantum algorithm with the following properties. Its input, of at most β bits in total, where β ≥ 2 , consists of the Gram matrix of a basis of a lattice L of rank r , of a basis of a sublattice N of rank r , of full-rank sets in L and in N ♯ with Gram–Schmidt norms R 1 and R 2 , of a number 0 < ε ≤ 1 2 , of an endomorphism structure Ω on L , given by matrices, and of a basis of a subgroup q of r = Hom ( L, N ) Ω that satisfies ( 31.2 ) . Let f ≥ 1 be an integer with q f ⊆ 2 r , let R = max (1 , R 1 R 2 ) , let D be the rank of r , and put w = D + 1 if f = 1 , and w = D + ⌈ C log 2 (4 rR ) ⌉ otherwise. In at most w log( Rf )+ C β C steps and in quantum space at most β C , the algorithm returns elements of O( L ; q ) , which generate this group with probability at least 1 − ε . A bound ( r log (2 Rf )) O (log(2 Rf )) β O (1) for the number of steps also follows from [ FIM + 14 , Theorem 4.13], applied to the class states; see Section 31.6 . For modules over power-of-two cyclotomic rings, those isometries between two lat- tices that are linear over the ring are obtained from isometries of their orthogonal sum; multiplication by roots of unity is not assumed to preserve the form.

31.5 [paper new] Theorem 31.5. Theorem 31.5 (Modules over power-of-two cyclotomic rings) . There is a quantum algorithm with the following properties. Its input, of at most β bits in total, where β ≥ 2 , consists of Gram matrices of integral lattices Λ and Λ ′ of rank m = ue that are modules over Z [ ζ ] , where e is a power of two and ζ a root of unity of order 2 e , of the matrices of ζ on Λ and Λ ′ , and of a number 0 < ε ≤ 1 2 . It returns, in at most T 1 ( m, β ) + 2 u ( u +1) / 2 u 3 log m m (5 / 2) log m T 0 ( m, β ) steps and in quantum space at most T 1 ( m, β ) , Z [ ζ ] -linear isometries φ i : Λ → Λ ′ and α j : Λ → Λ . With probability at least 1 − ε the α j generate a 2 -group P , and every Z [ ζ ] -linear isometry Λ → Λ ′ is equal to φ i α for exactly one pair ( i, α ) with α ∈ P . Here Z [ ζ ] ∼ = Z [ x ] / ( x e + 1); the numbers e and u correspond to the ring degree n and the rank k of a module lattice (Definition 9.3 ), on which, in addition, ζ acts as an isometry. For u = 1, if ζ acts as an isometry on both lattices, the problem of Theorem 31.5 can be solved in classical polynomial time ([ DPPvW22 , Section 1], [ LS19 , Theorem 1.3]; see Section 31.6 ). If Λ ′ is the orthogonal sum of u copies of the standard Z [ ζ ]-lattice (Section 39.4 ) and there is a Z [ ζ ]-linear isometry Λ → Λ ′ , then one such isometry is computed within a bound that contains no factor 2 u ( u +1) / 2 ; see the first of the further results below. For an arbitrary integral lattice X the following definition gives a normal 2-subgroup P ( X ♯ , X ) of the automorphism group of X .

32.16 [paper new] Theorem 32.16. Theorem 32.16 (Stabilizers in 2-groups) . Let Γ be a finite 2 -group with an elementary abelian series, of length ℓ and with numbers of generators µ i , that is computable in time T , and U a unitary representation of Γ on a register. Let Prep be a unitary circuit that maps | 0 ⟩ to within ε 1 of Ψ ⊗| 0 ⟩ , where Ψ hides a subgroup H of Γ with respect to U ; let T also bound the sizes and the numbers of qubits of Prep and of a unitary circuit for the controlled action of U . Let the numbers w i and δ be as in one of the following two cases. (General) w i = µ i + d for all i , and δ = 2 (1 − d ) / 2 , for an integer 1 ≤ d ≤ T . (Central) The series is central, w i = µ i + 1 for all i , and δ = 0 . Put S = ¯ µ ℓ (1 + µ Σ ) w 2 w 3 · · · w ℓ , with the number ¯ µ of Algorithm 32.14 . There is a circuit that applies Prep at most S times, has size at most S poly ( T ) and space at most poly ( T ) , and returns at most µ Σ elements of Γ . With probability at least 1 − 2 − 4 −S ( ε 1 + δ ) they lie in H and generate it. The elementary operations of the circuit can be computed, in poly ( T ) steps each, from the choice of (General) or (Central) , from T , the length n of the bit strings, ℓ , the µ i , the w i and the given algorithms and circuits; if the given algorithms and circuits take further objects, of at most T bits in total, as input (Convention A.9 ) , then the circuit takes the same objects as input. In the case (Central) the preparation of a state that hides H Γ 1 follows the iteration of [ II24 , Lemma 2], for p = 2, in [ II24 , proof of Proposition 2].

34.3 [paper new] Theorem 34.3. Theorem 34.3 (Preparation of class states) . Let L be a lattice of rank r ≥ 1 with an endomorphism structure Ω , and M ⊆ 4 L a sublattice of rank r . Let the Gram matrix of a basis of L , a basis of M , the matrices of the elements of the sets Ω i , and full-rank sets ( v i ) in L and ( v ′ i ) in M ♯ , of Gram–Schmidt norms at most R 1 and R M , have at most β bits in total. Let d ≥ 9 and ν be integers, let a > 0 , and let 0 < ε ≤ 1 2 , a 2 and R 2 1 be rational numbers of at most β bits, with 8 R 1 R M ≤ 1 , (Product of norms) πa 2 ≥ 64 ( 13 r ( r + 2 d ) 1 / 2 ) , (Smoothing) 15 ln ν ≥ 8 d ( r + 2 d ) e πa 2 / 32 . (Samples) Let Θ be the class state of ( L, ψ ) for the quotient map ψ : L → L/M as level structure, the number ν , s = aR 1 and s 2 ∗ = 1 3 s 2 ( r + 2 d ) , with the classes encoded as in Definition 34.1 , for size-reduced bases ( e i ) of L and ( e ′ i ) of M ♯ that are computed from ( v i ) and ( v ′ i ) as in Lemma A.1 , applied to the given basis of L and to the basis of M ♯ dual to the given basis of M . Then there is a unitary circuit that takes the Gram matrix, the basis of M , the matrices of the elements of the sets Ω i , and the sets ( v i ) and ( v ′ i ) as input, maps | 0 ⟩ to within (8 rν e − d ) 1 / 2 + ε of Θ ⊗| 0 ⟩ , and can be constructed from r , the type of Ω , β , ν , d , ε , a 2 and R 2 1 in poly( β, ν, log(1 /ε )) steps. If a 2 is of the order of log( r ( r + d )), the number ν can be chosen polynomial in r and d . 211

35.2 [paper new] Definition 35.2. Definition 35.2 (Admissible chains; the groups Γ( a )) . Let N ⊆ L be a pair of rank r with an endomorphism structure Ω, and r = n Ω , of rank D ; let B Ω ( L, N ) = B ( L, N ) ∩ r . • An admissible chain of length j 0 ≥ 0 in r consists of subgroups q 0 ⊇ q 1 ⊇· · · ⊇ q j 0 = 2 r of r with ( j ≤ j 0 ) , ( j < j 0 ) . q 0 q j + q j q 0 ⊆ q j q j q j ⊆ q j +1 • For a subgroup q of r that satisfies ( 31.2 ) the chain of powers of q consists of the groups q j = q 2 j + 2 r , for j ≤⌈ log f ⌉ , where f is the least positive integer with q f ⊆ 2 r . • For an integer κ ≥ 2 a bar denotes images in ¯ r = r / 2 κ r , and Γ( a ) = 1 + ¯ a for a ⊆ r . 214 The first term of an admissible chain satisfies ( 31.2 ) with f = 2 j 0 , as q 2 j 0 ⊆ q j by induction; and the chain of powers is admissible, as q c +1 ⊆ q c , because qq ⊆ q , and ( q c +2 r ) 2 ⊆ q 2 c +2 r for c ≥ 1. For j 0 = 0 an admissible chain consists of q 0 = 2 r alone. For a pair J ⊆ J ♯ with Ω= ∅ the groups Γ(2 i +1 n ) are identified with the groups Γ i of Definition 2.4 by the map x ↦ 1 + 2 ¯ X , where X ∈ n is a map whose matrix represents x .

35.3 [paper new] Proposition 35.3. Proposition 35.3 (The groups Γ( q ) and O( L ; q )) . In the situation of Definition 35.2 let ( q j ) j ≤ j 0 be an admissible chain, and q = q 0 . Put ℓ = j 0 + κ − 1 , q j 0 + i = 2 i +1 r for 0 ≤ i < κ , and Γ j = Γ( q j ) . (a) 1 ≤ D ≤ r 2 , and r ∩ c n = c r for integers c ≥ 1 . Every X ∈ n maps 2 κ N into itself, and induces the zero map on L/ 2 κ N if and only if X ∈ 2 κ n ; hence ¯ r acts faithfully on L/ 2 κ N . (b) The set Γ( q ) is a finite 2 -group of automorphisms of L/ 2 κ N , and the Γ j are normal subgroups of Γ 0 = Γ( q ) , with Γ ℓ = 1 . For j < ℓ the map X ↦ 1 + X induces an isomorphism of the F 2 -vector space q j / q j +1 onto Γ j / Γ j +1 . For j 0 = 0 we have gγg − 1 γ − 1 ∈ Γ j +1 for g ∈ Γ 0 and γ ∈ Γ j . (c) The set O( L ; q ) is a finite 2 -group, and its elements map N onto itself. The map h ↦ ¯ h of Theorem 33.7 (c) is an injective homomorphism of O( L ; q ) into Γ( q ) , and every class state of ( L, ψ ) , for Ω and the quotient map ψ : L → L/ 2 κ N as level structure, hides the image of this homomorphism with respect to the representation U of Definition 33.5 restricted to Γ( q ) . (d) If a subgroup q ′ of r satisfies ( 31.2 ) , then q ′ r +1 ⊆ 2 r . (e) If all sets Ω i are singletons, then p ↦ 1 − 2 p is a bijection of B Ω ( L, N ) onto O( L ; 2 r ) ; for p, p ′ ∈B Ω ( L, N ) the maps pp ′ , p − pp ′ and p + p ′ − pp ′ lie in B Ω ( L, N ) .

36.3 [paper new] Theorem 36.3. Theorem 36.3 (Generators of O( L ; q )) . Let r , D , j 0 , ( µ j ) , R 1 , R and S be as in Defini- tion 36.1 , let 0 ≤ D 2 ≤ D be an integer, and β ≥ r an integer such that R 2 1 and R 2 have at most β bits. There is a uniform circuit ( Definition A.8 ) with the parameters r , D , D 2 , j 0 , ( µ j ) , β , R 2 1 , R 2 and the type of the endomorphism structure, of size at most S poly ( β ) and space at most poly( β ) , with the following properties. • Its input, of at most β bits, consists of the Gram matrix of a basis of L and a basis of N , for a pair N ⊆ L of rank r ; an endomorphism structure Ω on L for which r = n Ω has rank D ; bases of the terms of an admissible chain ( q j ) j ≤ j 0 in r with dim F 2 q j / q j +1 ≤ µ j for j < j 0 and [ r : q 0 ] = 2 D 2 ; and full-rank sets ( v i ) in L and ( v ′ i ) in N ♯ , of Gram–Schmidt norms at most R 1 and R/R 1 . • Every output is a list of elements of O( L ; q 0 ) ; with probability at least 3 4 the output generates this group.

36.5 [paper new] Corollary 36.5. Corollary 36.5 (Output of the decomposition circuit) . The circuit of Construction 36.4 is a uniform circuit whose size and space are at most poly ( β ) times those of G . Every output consists of the sublattices pL for pairwise orthogonal nonzero p ∈B Ω ( L, N ) ; these are orthogonal summands of L that lie in N . With probability at least 3 4 these p are all the atoms of B Ω ( L, N ) . If Ω= ∅ , then the sublattices pL , where p runs through the atoms, are the indecomposable summands of L that lie in N .

37.13 [paper new] Theorem 37.13. Theorem 37.13 (Stabilizers in Γ(2 r )) . Let µ c , µ b and the basis of r be as in Definition 37.1 , let κ ≥ 7 , and let Γ = Γ(2 r ) have the series of Definition 35.4 for j 0 = 0 and this basis, of length ℓ = κ − 1 and with all numbers of generators equal to D . Let T , U , Prep , Ψ and ε 1 225 be as in Theorem 32.16 , for this series and the image H of O( L ; 2 r ) , and let 1 ≤ d ≤ T be an integer. Then the assertions of Theorem 32.16 hold with δ = 4 · 2 − d/ 2 , S = ¯ µ ℓ (1 + ℓD ) h, h = 2 ( D + 1) 8 w ⌊ ( κ − 5) / 2 ⌋ , W where w W = 6 µ c + 2 µ 2 b + (2 d + 4) µ b + 6 d ; the elementary operations of the circuit can be computed, in poly ( T ) steps each, from T , µ c , µ b , κ , d and the given algorithms and circuits.

37.14 [paper new] Theorem 37.14. Theorem 37.14 (Generators of O( L ; 2 r )) . There is an absolute constant C 4 with the following property. Let 1 ≤ k ≤ r be integers. Consider inputs as in Theorem 36.3 such that all sets Ω i are singletons, j 0 = 0 , and dim F 2 r / ˜ c ≤ 2 kr (Definition 37.1 ) . For these inputs there is a uniform circuit with the properties stated in Theorem 36.3 , with k as a further parameter, of size at most S k ( r, R ) poly ( β ) and space at most poly ( β ) , where, with the numbers λ and κ of Definition 36.1 , S k ( r, R ) = min ( r 2 + 1 , C 4 ( kr + ( kr ) 1 / 2 λ ) ) κ + C 4 .

38.1 [paper new] Proposition 38.1. Proposition 38.1 (List decoding up to distances 1 − τ and 1) . Let β ≥ m ≥ 1 and 1 ≤ k ≤ m + 1 be integers, 0 < ε ≤ 1 2 and 0 < τ ≤ 1 2 rational numbers, and R 1 > 0 a real number with R 2 1 ∈ Q ; let ε , τ and R 2 1 have at most β bits. Let q be the least positive integer with q 2 τ 2 ≥ 4 mR 2 1 , put k ′ = min( k + 1 , m + 1) , R = max( R 2 1 , 1 /τ ) , and let S k ′ ( m + 1 , R ) be as in Theorem 37.14 . The input of the following circuits has at most β bits; it consists of a Gram matrix G of an integral form b on a lattice Λ of rank m , a full-rank set ( χ i ) in Λ ♯ of Gram–Schmidt norm at most R 1 , and a target t ∈ Λ Q , where the rank of G modulo 2 is at most k − 1 . (a) There is a uniform circuit with parameters m , k , β , ε , τ and R 2 1 , of size at most q S k ′ ( m + 1 , R ) poly ( β ) and space at most q poly ( β ) , every output of which is a subset of E τ ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 − τ } , represented as a sorted list. With probability at least 1 − ε the output is E τ ( t ) . The set E τ ( t ) has at most ( m + 1) q elements. (b) Let τ = 1 / (10 m ) . There is a uniform circuit with parameters m , k , β , ε and R 2 1 , of size at most (2 m + 1) q S k ′ ( m + 1 , R ) poly ( β ) and space at most q poly ( β ) , every output of which is a subset of E 0 ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 } , represented as a sorted list. With probability at least 1 − ε the output is E 0 ( t ) .

38.2 [paper new] Proposition 38.2. Proposition 38.2 (Gaussian sampling and short dual vectors) . Let b be an integral form on a lattice of rank m , given by a Gram matrix whose rank modulo 2 is at most k − 1 , where 1 ≤ k ≤ m + 1 , and let β ≥ 2 bound the bit length of the input. (a) Proposition 7.3 holds with ( km ) 2 log m poly( β ) in place of N ( m + 1 , 145 m 2 ) poly( β ) . 229 (b) Proposition 7.5 holds with m 2 log m poly ( β ) in place of N ( m + 1 , 145 m 2 ) poly ( β ) , for every integral form b . (c) If k = 1 , then there is a quantum algorithm with the input, the output and the probability of ‘failure’ stated in Proposition 30.1 that runs in at most m 2 log m poly ( β ) steps and in quantum space at most m 2 log m poly( β ) .

38.3 [paper new] Theorem 38.3. Theorem 38.3 (Bounds for integral lattices) . Let b be an integral form on a lattice Λ of rank m ≥ 1 , given by its Gram matrix on a basis of Λ , let k − 1 be the rank of this matrix modulo 2 , and let 0 < ε ≤ 1 2 be a rational number. Let R 1 be a real number with 1 ≤ R 1 ≤ 12 m and R 2 1 ∈ Q , ( χ i ) a full-rank set in Λ ♯ of Gram–Schmidt norm at most R 1 , and 0 ≤ τ ≤ 1 2 a rational number. In each part let β ≥ 2 bound the bit length of the input, and put T k,R = ( km ) log R T 0 ( m, β ) , R = max ( R 2 1 , min(1 /τ, 10 m ) ) , with the convention min(1 /τ, 10 m ) = 10 m for τ = 0 . (a) (Short dual vectors) There is a Las Vegas quantum algorithm that computes from the Gram matrix, in an expected number of at most T 1 ( m, β ) steps and in quantum space at most T 1 ( m, β ) , a full-rank set in Λ ♯ of norm at most 12 m and a basis of Λ ♯ of Gram–Schmidt norm at most 12 m . (b) (List decoding) There is a quantum algorithm that, given the Gram matrix, ( χ i ) , R 2 1 , τ , ε and a target t ∈ Λ Q , returns, in at most T k,R steps and in quantum space at most β C , a set of points of Λ within distance 1 − τ of t . With probability at least 1 − ε it is the set of all these points. (c) (Gaussian sampling) Let Σ be a positive definite operator on Λ R that is symmetric with respect to b and has a rational matrix, let c ∈ Λ Q , and suppose that (Tr Σ − 1 ) 1 / 2 + ( 28 ln(2 /ε ) ∥ Σ − 1 ∥ ) 1 / 2 ≤ (1 − τ ) (8 π ) 1 / 2 . (Width for radius 1 − τ ) There is a quantum algorithm that, given the Gram matrix, ( χ i ) , R 2 1 , τ , ε , Σ and c , returns, in at most T k,R steps and in quantum space at most T k,R , an element of Λ ♯ √ whose distribution is within statistical distance ε of D Λ ♯ , Σ ,c . Moreover, there is a √ y D Λ ♯ , Σ ,c ( y ) 1 / 2 | y ⟩⊗ unitary circuit of size at most T k,R that maps | 0 ⟩ to within ε of P | 0 ⟩ , where y is represented by the integers b ( y, e i ) for the given basis ( e i ) of Λ . 230 (d) (Unimodular summands) There is a quantum algorithm that, given the Gram matrix, ( χ i ) , R 2 1 and ε , returns, in at most ( km ) log R 2 1 T 0 ( m, β ) steps and in quantum space at most β C , pairwise orthogonal unimodular summands of Λ . With probability at least 1 − ε they are all the indecomposable unimodular summands of Λ . For R 1 = 12 m and τ = 0 the bounds in (b) , (c) and (d) hold with T k ( m, β ) in place of T k,R and of ( km ) log R 2 1 T 0 ( m, β ) .

38.4 [paper new] Corollary 38.4. Corollary 38.4 (Bound for the Gaussian sampler) . There are quantum algorithms A 0 and A 1 with the following properties. Let b be an integral form on a lattice Λ of rank m ≥ 1 with basis ( e i ) , let Σ be a positive definite operator on Λ R that is symmetric with respect to b and has a rational matrix, let c ∈ Λ Q , let 0 < ε ≤ 1 2 be a rational number, and suppose that √ (Tr Σ − 1 ) 1 / 2 + ( 28 ln(2 /ε ) ∥ Σ − 1 ∥ ) 1 / 2 ≤ (4 π ) 1 / 2 . (Width for radius 1 / 2) (a) Given the Gram matrix of b , of at most β bits, where β ≥ 2 , the algorithm A 0 computes an advice string χ of poly ( β ) bits. The expected number of steps and the quantum space are at most T 1 ( m, β ) . (b) Given the Gram matrix, Σ , c and ε , of at most β bits in total, and the output χ of A 0 , the algorithm A 1 returns, in at most T 1 ( m, β ) steps and in quantum space at most T 1 ( m, β ) , an element y of Λ ♯ , represented by the integers b ( y, e i ) , which have poly ( β ) bits. Conditionally on χ and on all previous executions of A 1 , the distribution of y is √ within statistical distance ε of D Λ ♯ , Σ ,c . √ 2 ) in place This is Corollary 1.5 with T 1 ( m, β ) in place of T ( m, β ), ( Width for radius 1 / of ( Width ) , and the quantum space in place of the number of qubits. Neither of the two √ conditions implies the other: for Σ = s 2 , condition ( Width for radius 1 / 2 ) is the weaker one for fixed ε and large m , and the stronger one for fixed m and small ε . The algorithm A 1 applies that of Theorem 38.3(c) to the form 2 b , for which k = 1; distance 1 with respect √ to 2 b is distance 1 / 2 with respect to b . Applied to b itself, with R 1 = 12 m and τ = 0, that algorithm requires only ( Width for radius 1 − τ ) , in which (8 π ) 1 / 2 takes the place of (4 π ) 1 / 2 , and takes at most T k ( m, β ) steps, where k − 1 is the rank modulo 2 of the Gram matrix of b . 231

38.5 [paper new] Theorem 38.5. Theorem 38.5 (Bounds for ideals) . There are an absolute constant C , quantum algorithms for the problems (a) , (b) and (c) , and quantum algorithms I 0 and I 1 with the properties stated in (d) ; in all four parts K is a number field of degree n that is Galois over a totally real subfield. The algorithms for (a) , (b) and (c) are Las Vegas algorithms; on an input of at most β bits, where β ≥ 2 , each of them runs in an expected number of at most | C | log n T 1 ( n, β ) steps and in quantum space at most T 1 ( n, β ) . (a) (Sums of Hermitian scaled trace forms) Given K and a fractional ideal m of O K , compute elements θ c ∈ K with c ( θ c ) = θ c , for c ∈ C , and a rational number a > 0 such ( θ c x c ( y ) ) is integral on m , and c ∈ C Tr K/ Q that the form b ( x, y ) = P 1 for all x ∈ K , a ≤ CnZ Nm( m ) − 2 /n . 3 a ∥ x ∥ 2 ≤ b ( x, x ) ≤ a ∥ x ∥ 2 (b) (Short vectors) Given K and a fractional ideal I of O K , compute linearly independent y 1 , . . . , y n ∈ I with ∥ y i ∥≤ Cn 3 / 2 Z 1 / 2 rd K Nm( I ) 1 /n ≤ CnZ 1 / 2 rd K λ 1 ( I ) . (c) (Subfields) Given K , a Q -basis of a subfield F of K , of degree n F , and a fractional ideal I of the ring of integers of F , compute linearly independent y 1 , . . . , y n F ∈ I with ∥ y i ∥≤ CnZ 1 / 2 rd F λ 1 ( I ) , where norms, λ 1 and rd F are defined for F as in Definition 26.2 , and Z is defined for K . (d) (Gaussian sampling) Let I be a fractional ideal of O K , and 0 < ε ≤ 1 2 a rational number. Given K , I and ε , of at most β bits in total, the algorithm I 0 computes an advice string of poly ( β ) bits, in an expected number of at most | C | log n T 1 ( n, β ) steps and in quantum space at most T 1 ( n, β ) . Given K , I , ε , a point u ∈ K and a rational number s 2 with s 2 ≥ CnZ ( n + ln(1 /ε ) ) rd 2 K Nm( I ) 2 /n , of at most β bits in total, and the output of I 0 , the algorithm I 1 returns, in at most T 1 ( n, β ) steps and in quantum space at most T 1 ( n, β ) , an element of I whose distribution, conditionally on the output of I 0 and on all previous executions of I 1 , is within statistical distance 2 ε of the discrete Gaussian D I,s,u with respect to the norm ∥·∥ .

39.3 [paper new] Proposition 39.3. Proposition 39.3 (Short vectors in the dual of J ( L, N )) . There is a quantum algorithm with the following properties. Its input, of at most β bits in total, where β ≥ 2 , consists of a basis of N and the Gram matrix of a basis of L , for a pair N ⊆ L of rank r with b ( L, N ) ⊆ Z , and of a number 0 < ε ≤ 1 2 . It runs in at most T 1 ( r, β ) steps and in quantum space at most T 1 ( r, β ) . It returns either ‘failure’ , with probability at most ε , or a matrix Q as in Definition 39.1 , a basis of J = J ( L, N ) and a full-rank set in J ♯ of norm at most 96 r .

39.6 [paper new] Theorem 39.6. Theorem 39.6 (Generators of O(Λ; q 0 )) . There is an absolute constant C with the following property. In the situation of Proposition 39.5 let 2 j 0 ≤ 4 m 2 ; put d m = 0 if j 0 = 0 , and d m = ⌈ C log 2 (4 m ) ⌉ otherwise. There is a quantum algorithm that, given the Gram matrix of b , the matrices of the elements of the sets Ω i , bases of the q j , a matrix Q as in Definition 39.1 , a full-rank set in Λ ♮ of Gram–Schmidt norm at most 96 m , and 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , returns, in at most ) · β C ( D + d m ) 2 log m Y ( min( D, 2 µ j ) + d m j<j 0 steps and in quantum space at most β C , elements of O(Λ; q 0 ) , which generate it with probability at least 1 − ε . A matrix Q and a full-rank set of this kind are computed by the algorithm of Proposition 39.3 , applied to N = L = Λ.

39.8 [paper new] Corollary 39.8. Corollary 39.8 (Isometries onto A u ) . Let A be a connected CM-order of rank n , let u ≥ 1 and m = un , and let Λ be an A -lattice that is isomorphic to the orthogonal sum A u of u copies of the standard A -lattice. Let A be given by the multiplication table of a Z -basis and the matrix of x ↦ ¯ x , as in [ LS19 , Section 1], and Λ by the Gram matrix of a basis and the matrices, in this basis, of multiplication by the elements of the given basis of A ; let 0 < ε ≤ 1 2 . There is a quantum algorithm that, given this input, of at most β bits in total, where β ≥ 2 , runs in at most T u ( m, β ) steps and in quantum space at most T 1 ( m, β ) , and with probability at least 1 − ε returns an A -linear isometry Λ → A u . For u = 1 such an isometry can be computed in classical polynomial time by the algorithm of Lenstra and Silverberg [ LS19 , Theorem 1.5]; our proof reduces the general case to this one. For the relation to the algorithm of Theorem 31.5 in the case A = Z [ ζ ] see Section 31.1 .

4.1 [paper new] Definition 4.1. Definition 4.1 (Γ-registers) . A Γ -register is a set of qubits with a unitary representation ∆of Γ on their Hilbert space; its controlled action is the operation | x ⟩| Ξ ⟩ ↦| x ⟩ ∆( x ) | Ξ ⟩ .

4.10 [paper new] Algorithm 4.10. Algorithm 4.10 (Lifting; following [ IMS03 , proof of Theorem 13]) . The algorithm uses the circuits U 1 , . . . , U k of Corollary 4.6 . Its output is a list of r elements of Γ. 1. Apply U 1 to µ sets of fresh qubits, one after the other, and apply Fourier sampling to each register with respect to the map of Lemma 4.9(a) . Compute a basis of the space of vectors orthogonal to all outcomes, and let L 1 be the list of its first r members (of all members, followed by entries 0 up to length r , if there are fewer than r ), as elements of Γ. 31 2. For i = 2 , . . . , k : let L i be the empty list; for each g ∈L i − 1 , apply U i to µ sets of fresh qubits, and apply Fourier sampling to each register with respect to the map of Lemma 4.9(b) . If the space of vectors orthogonal to all outcomes contains exactly one vector (1 , z ), append g ∗ 2 i − 1 z to L i ; otherwise append 0. The output is L k . Algorithm 4.10 has the same structure as the algorithm of Szydlo [ Szy03 , Theorem 1, Algorithm 2], which lifts an orthonormal basis modulo 2 to higher powers of 2 by means of an oracle that decides whether two lattices are isometric; copies of states take the place of the oracle.

4.2 [paper 29 (statement), 29 (proof)] Lemma 4.2 (Isotypic components). Lemma 4.2 (Isotypic components). Let 0 ≤i < k, and let Φ be a state that hides
K = HΓ_{i+1} with respect to a unitary representation ∆of Γ. For η ∈F^{r×r}
2
let P_{η} =
2^{−r2} ∑
_{z}(−1)^{η·z}∆(2^{i}z).
(a) The P_{η}Φ are pairwise orthogonal, and their sum is Φ.
(b) For g ∈Γ the number ⟨P_{η}Φ, ∆(g)P_{η}Φ⟩is (−1)^{η·v}∥P_{η}Φ∥^{2} if g ∈K ∗2^{i}v with v ∈F^{r×r}
2
,
and 0 if g ∉HΓ_{i}.

4.3 [paper new] Construction 4.3. Construction 4.3 (Subgroup state conversion) . Let 0 ≤ i < k , and for j ≤ w let Φ j be a state that hides H Γ i +1 , in a Γ-register with representation ∆ j . The following operations are applied to Φ 1 ⊗· · · ⊗ Φ w . 1. For each j , apply Hadamard gates to r 2 fresh qubits, then the operation | z ⟩| Ξ ⟩ ↦ | z ⟩ ∆ j (2 i z ) | Ξ ⟩ , and again Hadamard gates to the r 2 qubits; let η j denote the contents of these qubits. 2. Compute into w fresh qubits the vector y ̸ = 0 of F w j y j η j = 0 for which the 2 with P j y j 2 j − 1 is least. integer P The group Γ acts on all these qubits by the representation X O ∆( g ) = y | y ⟩⟨ y | ⊗ j : y j =1 ∆ j ( g ) , where the summand with index y acts as the identity on the registers j with y j = 0 and on the qubits that contain the η j . 29

4.6 [paper 30 (statement), 30 (proof)] Corollary 4.6 (States that hide HΓi). Corollary 4.6 (States that hide HΓ_{i}). Let Prep be a unitary circuit of size at most Q that
maps |0⟩to within ε_{1} of Θ ⊗|0⟩, and let Q also bound the sizes of circuits for the controlled
action of the register of Θ, for products in Γ, and for echelon forms of matrices over F_{2}
with at most µ rows and w columns. For 1 ≤i ≤k there is a unitary circuit U_{i} of size
at most (k −i + 1)^{2}w^{k−i} poly(Q), which contains w^{k−i} applications of Prep and maps |0⟩
to within w^{k−i}ε_{1} of a state that hides HΓ_{i} in a Γ-register. The controlled action of this
register can be carried out by a circuit of size at most (k −i + 1) w^{k−i} poly(Q).

4.7 [paper new] Definition 4.7. Definition 4.7 (Fourier sampling) . Let F : F n 2 → Γ be a map. Fourier sampling on a Γ-register with respect to F is the following procedure, in which the Fourier transform is that of the group F n 2 , not that of Γ: apply Hadamard gates to n fresh qubits, then the operation | v ⟩| Ξ ⟩ ↦| v ⟩ ∆( F ( v )) | Ξ ⟩ , then again Hadamard gates to the n qubits, and measure these qubits. 30

40.2 [paper new] Lemma 40.2. Lemma 40.2 (Isometries interchanging two orthogonal summands) . Let (Λ , π ) and (Λ ′ , π ′ ) be as in Definition 40.1 , with the same e , let Λ = V 0 ⊃ V 1 ⊃· · · ⊃ V s = π Λ , Λ ′ = V ′ 0 ⊃ V ′ 1 ⊃· · · ⊃ V ′ s = π ′ Λ ′ be sequences of subgroups, where s ≥ 1 , and let θ i : V i − 1 /V i → V ′ i − 1 /V ′ i be isomorphisms, for 1 ≤ i ≤ s . Let N = L = Λ ⊥ Λ ′ , π L = π ⊕ π ′ , Ω= ( { π L } , { p, p ′ } ) for the orthogonal Q , and r = (End L ) Ω . Put projections p and p ′ onto Λ Q and Λ ′ (0 ≤ i < s ) , F 2 i = V i ⊕ V ′ i , F 2 i +1 = { ( x, x ′ ) ∈ F 2 i : θ i +1 ( x + V i +1 ) = x ′ + V ′ i +1 } F i +2 s = π L F i for i ≥ 0 , and p a = { X ∈ r : XF i ⊆ F i + a for all i ≥ 0 } for a ≥ 1 . (a) The groups q j = p 2 j + 2 r , for 0 ≤ j ≤ j 0 = ⌈ log (2 se ) ⌉ , form an admissible chain in r with q 0 = p 1 . If all groups V i − 1 /V i have order two, then dim F 2 q j / q j +1 ≤ 2 j +1 s for j < j 0 . (b) The elements of O( L ; p 1 ) that interchange Λ and Λ ′ are the maps ( x, x ′ ) ↦ ( ψx ′ , φx ) with φ ∈ Isom π (Λ , Λ ′ ) and ψ ∈ Isom π (Λ ′ , Λ) such that φV i = V ′ i and ψV ′ i = V i for all . i , and φ induces the θ i and ψ the θ − 1 i (c) The elements of O( L ; p 1 ) that map Λ onto itself are the maps α ⊕ α ′ with α ∈ Isom π (Λ , Λ) and α ′ ∈ Isom π (Λ ′ , Λ ′ ) that map all V i and all V ′ i onto themselves and induce the identity on all V i − 1 /V i and all V ′ i − 1 /V ′ i .

40.3 [paper new] Theorem 40.3. Theorem 40.3 (Isometries that commute with π ) . Let (Λ , π ) and (Λ ′ , π ′ ) be as in Defini- tion 40.1 , of rank m , with the same e and the same u , where e ≤ m , given by Gram matrices, the matrices of π and π ′ , and e ; let a complete flag ( V i ) of Λ /π Λ be given, and let D be the rank of the ring of endomorphisms of Λ ⊥ Λ ′ that commute with π ⊕ π ′ . Let 0 < ε ≤ 1 2 , let β ≥ 2 bound the bit length of the input, and put T 1 = T 1 ( m, β ) , T 0 = T 0 ( m, β ) and ( D, 2 j +2 u ) . W = D 2 log m Y 0 ≤ j< ⌈ log(2 ue ) ⌉ min (a) The α ∈ Isom π (Λ , Λ) with αV i = V i for all i form a 2 -group P . There is a quantum algorithm that, given in addition a complete flag ( V ′ i ) of Λ ′ /π ′ Λ ′ , returns, in at most T 1 + W T 0 steps and in quantum space at most T 1 , elements of P and either a φ ∈ Isom π (Λ , Λ ′ ) with φV i = V ′ i for all i or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if there is no such φ , and the elements that are returned generate P . (b) There is a quantum algorithm that returns, in at most T 1 + 2 u ( u +1) / 2 W T 0 steps and in quantum space at most T 1 , elements φ i of Isom π (Λ , Λ ′ ) that map the given flag to distinct complete flags of Λ ′ /π ′ Λ ′ , and elements of P . With probability at least 1 − ε the latter generate P , and every element of Isom π (Λ , Λ ′ ) is φ i α for exactly one i and one α ∈ P . (c) The α ∈ Isom π (Λ , Λ) that induce the identity on Λ /π Λ form a 2 -group P 1 . There is a quantum algorithm that, given in addition an isomorphism θ : Λ /π Λ → Λ ′ /π ′ Λ ′ , returns, in at most T 1 + D log( m 2 e ) T 0 steps and in quantum space at most T 1 , elements of P 1 and either a φ ∈ Isom π (Λ , Λ ′ ) that induces θ or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if there is no such φ , and the elements that are returned generate P 1 .

41.2 [paper new] Proposition 41.2. Proposition 41.2 (Properties of P ( L, X )) . Let X ⊆ L be a pair of rank n , let n = Hom( L, X ) , q = { Y ∈ n : Y X ⊆ 2 L } and P = P ( L, X ) . (a) We have 2 n ⊆ q , qq ⊆ q and q 3 ⊆ 2 n , and P = O( L ; q ) for Ω= ∅ . The group P is a 2 -group, and its elements map X onto itself. (b) If n ≥ 2 and P acts absolutely irreducibly on L Q , then it is an extraspecial 2 -group of order 2 n 2 with center {± 1 } , and every z ∈ P with ( z − 1) L ⊆ 2 L and ( z − 1) X ⊆ 2 X is ± 1 . (c) Let P act absolutely irreducibly, let g 1 , . . . , g t and − 1 generate it, let X ′ ⊆ L ′ be a pair, and φ : L → L ′ an isometry with φX = X ′ . Then the h i = φg i φ − 1 lie in P ( L ′ , X ′ ) , and the linear maps T : L Q → L ′ Q with Tg i = h i T for all i are the rational multiples of φ . 240

41.3 [paper new] Theorem 41.3. Theorem 41.3 (Generators of P ( L, X ); isometries) . Let an integral lattice X of rank n ≥ 2 , a lattice L with X ♯ ⊆ L ⊆ X Q and 0 < ε ≤ 1 2 be given; in each part let β ≥ 2 bound the bit length of the input. (a) There is a quantum algorithm that computes, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , elements of P ( L, X ) , which generate it with probability at least 1 − ε . (b) Let P ( L, X ) act absolutely irreducibly. There is a quantum algorithm that, given in addition an integral lattice X ′ of rank n and a lattice L ′ with X ′ ♯ ⊆ L ′ ⊆ X ′ Q , returns, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , isometries φ : X → X ′ with φL = L ′ . With probability at least 1 − ε these are all such isometries.

41.4 [paper new] Definition 41.4. Definition 41.4 (Barnes–Wall lattices) . Let l ≥ 1 and n = 2 l . √ √ • Let R = Z [ ⊆ R n , 2 ], v 1 = ( 2 , 0), v 2 = (1 , 1), M 1 = R v 1 + R v 2 , and let M = M ⊗ l 1 with tensor products over R , be the balanced Barnes–Wall lattice . The Barnes–Wall √ 2 x ∈ M } [ NRS01 , Section 5, lattices of rank n are L l = M ∩ Q n and L ′ l = { x ∈ Q n : Lemma 5.2]. √ • Let ⟨· , ·⟩ be the standard bilinear form on Q ( 2 ) n ; the form on L l and L ′ l is its restriction to Q n , unless stated otherwise. ( 0 1 ( 1 0 ) be two of the Pauli matrices; let E ∼ = 2 1+2 l be the • Let σ x = 1 0 ) and σ z = 0 − 1 + extraspecial 2-group [ NRS01 , Section 2] generated by the 2 l matrices 1 ⊗· · ·⊗ σ ⊗· · ·⊗ 1 with σ ∈{ σ x , σ z } , and J = σ x σ z ⊗ 1 ⊗· · · ⊗ 1, which is a complex structure on R n , as J 2 = − 1.

41.5 [paper new] Lemma 41.5. Lemma 41.5 (Properties of Barnes–Wall lattices) . √ 2 L ′ (a) We have M = L l ⊕ l and 2 L ′ l ⊆ L l ⊆ L ′ l , with [ L ′ l : L l ] = 2 n/ 2 . (b) For all e ∈ E we have ( e − 1) L ′ l ⊆ L l and ( e − 1) L l ⊆ 2 L ′ l ; and (1 + J ) L l = 2 L ′ l . (c) The lattice L l is integral with respect to 2 −⌈ l/ 2 ⌉ ⟨· , ·⟩ , and its dual with respect to this form is L ′ l if l is even and L l if l is odd. (d) The group E has order 2 n 2 , and its elements span Q n × n . These properties, and those in Corollary 41.6 , are well known; for the automorphism groups of the Barnes–Wall lattices see [ NRS01 , Section 5] and the references given there.

41.6 [paper new] Corollary 41.6. Corollary 41.6 (The group P ( L ′ l , L l )) . Let l ≥ 2 and X = L l , and let the form on X and on L ′ l , X ) = E , this group acts absolutely irreducibly, and l be 2 −⌈ l/ 2 ⌉ ⟨· , ·⟩ . Then P ( L ′ L ′ l = 1 2 (1+ J ) X ⊇ X ♯ . If l is even, then L ′ l = X ♯ , P ( X ♯ , X ) = E , and X is indecomposable.

42.1 [paper new] Proposition 42.1. Proposition 42.1 (The graph of an isometry as an orthogonal summand) . Let G 1 = U T G 2 U with symmetric positive definite matrices G 1 , G 2 ∈ Z m × m and U ∈ GL m ( Z ) , and let c ≥ 3 be an integer. Let M = { ( u, w ) ∈ Z m × Z m : w ≡ Uu mod c } , b ( ( u, w ) , ( u ′ , w ′ ) ) = 1 c ( u T G 1 u ′ + ( c − 1) w T G 2 w ′ ) . Then b is an integral form on M , and M is the orthogonal sum of { ( x, Ux ) : x ∈ Z m } , on which the form is x T G 1 x ′ , and of { ( − ( c − 1) z, Uz ) : z ∈ Z m } , on which it is ( c − 1) z T G 1 z ′ . 243

42.4 [paper new] Corollary 42.4. Corollary 42.4 (Orthogonal decomposition from a basis of small Gram–Schmidt norm) . There are an absolute constant C and a quantum algorithm that, given a symmetric positive definite matrix G ∈ Z m × m and 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , computes a matrix U with the properties stated in Theorem 31.1 . It runs in at most ( m 2 +1) log g + C β C steps and in quantum space at most β C , where √ g is the Gram–Schmidt norm of the standard basis of Z m with respect to the inner product x T Gy .

5.1 [paper 33 (statement), 33 (proof)] Lemma 5.1 (Bounds for the parameters). Lemma 5.1 (Bounds for the parameters).
(a) d ≥9 + 4 ln r, and 2^{κ−2} > R.
(b) log N ≤7λ^{2}, and
(3 (ν + r + rν) e^{−d})^{1/2} ≤1/(16N).
(c) If
m
≥
1 is an integer with r
≤
m + 1 and R
≤
145m^{2}, then N
≤
m^{4 log m+4 log log 4m} (4m)^{C} with an absolute constant C.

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

7.1 [paper 37 (statement), 37 (proof)] Lemma 7.1 (Change of the inner product). Lemma 7.1 (Change of the inner product).
(a) The map y^{′} ↦Ay^{′} is a bijection Λ^{♯}→Λ^{∗}with ⟨Ay^{′}, e_{i}⟩= b(y^{′}, e_{i}). For c^{′} ∈Λ_{R}, s > 0
and Σ = s^{2}A^{−1}, the image of the distribution D_{Λ^♯,√Σ,c′} under this map is the discrete
Gaussian D_{Λ^*,s,Ac′} of width s.
(b) If ⟨·, ·⟩is replaced by s^{2}⟨·, ·⟩, then A is replaced by s^{−2}A and Λ^{∗}by s^{−2}Λ^{∗}, and the
image of D_{Λ^*,s,c} under y ↦s^{−2}y is the discrete Gaussian of width 1 and center s^{−2}c
with respect to s^{2}⟨·, ·⟩. The integers that represent y with respect to ⟨·, ·⟩are those that
represent s^{−2}y with respect to s^{2}⟨·, ·⟩.

7.2 [paper 37 (statement), 37 (proof)] Lemma 7.2 (Tail bound and Gaussian mass for an integral form). Lemma 7.2 (Tail bound and Gaussian mass for an integral form). Let s > 0 and x ≥1
satisfy (Tr A)^{1/2} + (2x∥A∥)^{1/2} ≤(2π)^{1/2}s.
(a) If L is a Euclidean lattice (Appendix A.2) with L_{R} = Λ_{R} and z ∼D_{L,1/(2s)}, then
Pr[b(z, z) ≥(1/4)] ≤e^{−x}.
(b) ρ_{1/s}(Λ \ 0) ≤2 e^{−x}.

7.3 [paper 37 (statement), 37 (proof)] Proposition 7.3 (Gaussian sampling given short dual vectors). Proposition 7.3 (Gaussian sampling given short dual vectors). Let the following be given,
of at most β bits in total: the Gram matrices of b and ⟨·, ·⟩on (e_{i}); a full-rank set in Λ^{♯}
of norm at most 12 m with respect to b; the numbers ⟨c, e_{i}⟩for a point c ∈Λ_{Q}; the square
s^{2} ∈Q of a number s > 0; and 0 < ε ≤(1/2). Suppose that
(Tr A)^{1/2} +
(4 ln(8/ε) ∥A∥
)^{1/2} ≤(2π)^{1/2}s.
(7.1)
Then there is a unitary circuit of size at most N(m+1, 145m^{2}) poly(β) that can be constructed
in at most N(m + 1, 145m^{2}) poly(β) steps and maps |0⟩to within ε of
∑
_{y∈Λ∗}D_{Λ^*,s,c}(y)^{1/2}|y⟩⊗|0⟩.
A measurement of the first register yields an element of Λ^{∗}, represented by integers of
poly(β) bits, whose distribution is within statistical distance ε of D_{Λ^*,s,c}.

7.5 [paper 38 (statement), 38 (proof)] Proposition 7.5 (Short dual vectors). Proposition 7.5 (Short dual vectors). There is a quantum algorithm that, given the Gram
matrix of an integral form b on Λ and 0 < ε ≤(1/2), of at most β bits in total, returns, in at
most N(m + 1, 145m^{2}) poly(β) steps and with at most N(m + 1, 145m^{2}) poly(β) qubits, a
full-rank set in Λ^{♯}of norm at most 12 m, of poly(β) bits, or, with probability at most ε,
‘failure’.

9.1 [paper new] Theorem 9.1. Theorem 9.1 (Search Module-LWE over R with short secret) . Assume (Sampler) . There is a quantum algorithm with the following properties for every power of two n . Let d, m ≥ 1 , k = d + m , σ ≥ 0 and B ≥ 1 , and let q be a prime such that √ q dm/k ≥ 2 ( 10 (ln n + 2) ) k and 3 σ kn ≤ q m/k . Let A ∈ ( R/qR ) m × d be uniform, and let the coefficients of ( s, e ) ∈ R d × R m be independent integer-valued random variables x with E x 2 ≤ σ 2 and | x | ≤ Bσ . Given q , A and As + e , the algorithm terminates after at most 2 C ( k 2 log n + k 4 ) 2 β C steps in every execution, and returns ‘failure’ with probability at most 1 2 . Except with probability at most 13 (3 / 2) k ln (2 q ) exp ( − n/ (10 B 4 )) over A , s and e , every output other than ‘failure’ is ( s, e ) . Theorem 9.1 is a special case of Theorem C ; the proofs are given in Section 12 .

9.3 [paper new] Definition 9.3. Definition 9.3 (Module lattices over power-of-two cyclotomic rings) . Let n be a power of two. • A sublattice of a Euclidean lattice X is a subgroup W . It is primitive if it is the intersection of X with a subspace; in this case the quotient lattice , or quotient , X/W is the orthogonal projection of X along the span of W . 42 • A module lattice of ring degree n and rank k is a Euclidean lattice Λ of rank kn , with rational inner products, together with an isometry ζ of Λ onto itself such that ζ n = − 1; the element x of R acts on Λ as ζ . • A submodule is a sublattice W with ζW = W ; its rank is ( rk W ) /n . A primitive sublattice that is a submodule is called a saturated submodule . • For a Euclidean lattice X ̸ = 0 let nd ( X ) = ( det X ) 1 / rk X be its normalized determinant , nd min ( X ) its minimum normalized determinant , that is, the minimum of nd ( W ) over the sublattices W ̸ = 0, and η det ( X ) the maximum of nd ( X/W ) over the primitive sublattices W ̸ = X . The lattice X is semistable if nd min ( X ) = nd( X ). • Among the sublattices W ̸ = 0 with nd ( W ) = nd min ( X ) there is one that contains all the others ([ Stu76 ], [ Gra84 , Discussion 1.16, Theorem 1.18]); it is the destabilizing sublattice of X (the universal destabilizing subobject of [ And09 , Definition 3.3.1]; compare [ Che10 , Section 2.2.1]), and it is equal to X if and only if X is semistable. • The canonical filtration of X is the chain 0 = X 0 ⊊ X 1 ⊊ · · · ⊊ X s = X in which X i /X i − 1 is the destabilizing sublattice of X/X i − 1 ; the X i are its terms . Thus the rank of a module lattice or of a submodule is its rank over R , whereas rk denotes its rank as a Euclidean lattice, over Z . The rationality of the inner products is a condition on the inputs of algorithms; without it the definition is equivalent to that of [ dBPTW26 , Section 2.3.2] for the field K . In [ Gra84 ] sublattices are primitive by definition, and in [ dBPTW26 , Definition 5.1] the word ‘destabilizing’ refers to all submodules of sufficiently small normalized determinant. Semistability and the canonical filtration of a module lattice are those of the underlying Euclidean lattice. As ζ is an isometry, the terms of the canonical filtration of a module lattice Λ are saturated submodules (Theorem 10.1 ); hence Λ is semistable if and only if nd ( W ) ≥ nd (Λ) for all submodules W ̸ = 0. A module lattice (Λ , ζ ) is given by the Gram matrix of a Z -basis and the matrix of ζ in this basis; the module lattices in the inputs of algorithms and in queries (Definition 9.10 ) are nonzero, so that k ≥ 1, and kn is at most the bit length of (Λ , ζ ). The class of x is denoted by ζ as well; thus R = Z [ ζ ] and K = Q ( ζ ), and ζ = − 1 in ring degree 1. Submodules, quotients by saturated submodules and duals of module lattices are module lattices of the same ring degree. If n ≥ 2, then (Λ , ζ 2 ) is a module lattice of ring degree n/ 2 and rank 2 k with the same vectors and the same norm. The finitely generated R -modules M ⊆ K ℓ , with the Euclidean norm of the vector of coefficients, which is n − 1 / 2 times the norm induced by the canonical embedding, are module lattices. For example, R k is isometric to Z kn , and its canonical filtration is 0 ⊊ R k .

9.9 [paper new] Corollary 9.9. Corollary 9.9 (Running time) . Assume (Sampler) . There is a quantum algorithm that, for Λ , β and m ∗ as in Theorem A , computes the canonical filtration of Λ and a certificate π , with zero error within 2 C log 2 m ∗ β C steps and with at most 2 C log 2 m ∗ β C qubits.

A [paper new] Theorem A. Theorem A (Computation and certification of the canonical filtration) . There are a constant C , which may depend on the constant c s of Definition 9.5 , a classical randomized algorithm Find with a sampling oracle, and a deterministic polynomial-time algorithm Verify with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , given by at most β bits, and m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ . (a) For every sampling oracle, every output of Find on Λ consists of the canonical filtration ( Y i ) of Λ and a string π of at most (2 kn ) Ck 2 β C bits such that Verify accepts (Λ , ( Y i ) , π ) . (b) Verify accepts no triple (Λ , ( Y ′ i ) , π ′ ) in which ( Y ′ i ) is a chain of sublattices other than the canonical filtration of Λ . (c) Every call of Find to the sampling oracle is made on a sampling instance of rank at most m ∗ and of at most ( m ∗ β ) C bits. If the sampling oracle is Gaussian, the expected number of steps of Find , a call counting as one step, is at most 2 C log 2 2 n ( m ∗ β ) C . The string π is called a certificate of the canonical filtration; it encodes sets of saturated submodules and certificates of bounds for canonical polygons in the sense of Definition 15.13 (Construction 24.6 ). Theorem A is proved in Part 3 . Its assertions remain true if C is increased; in the definitions of the numbers m ∗ of this part we take C ≥ 2, so that ln 2 n ≤ ln m ∗ and k 4 ≤ ln m ∗ . Moreover ln m ∗ ≤ C ( k 2 ln 2 n + k 4 ). Theorem 9.1 is deduced from Corollary 9.9 below, applied to a module lattice of rank d + m + 1.

A.10 [paper new] Fact A.10. Fact A.10 (Reversible computation, by the method of [ Ben73 ]; rotations [ vMW12 , Theo- rem 4.3]) . (a) A function F on bit strings of a fixed length that a deterministic algorithm computes in time T , where T is at least this length and the bit length of a description of the algorithm, can be computed by a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩| 0 ⟩ to | t ⟩| F ( t ) ⟩| 0 ⟩ . If F is a bijection and F − 1 can be computed in time T as well, by an algorithm whose description has at most T bits, there is a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩ to | F ( t ) ⟩| 0 ⟩ . These circuits depend only on the algorithms, on the length of the bit string t and on T , and they can be constructed from these data in time poly( T ) . (b) A rotation of a qubit, or a phase shift, by the angle 2 πk/ 2 j , where the integer 0 ≤ k < 2 j is contained in a register, can be carried out within ε by a unitary circuit of size poly ( j, log (1 /ε )) . This circuit can be constructed from j and ⌈ log (1 /ε ) ⌉ in time poly( j, log(1 /ε )) . (c) If two unit vectors are within ε of each other, the outcome distributions of any measurement on them are within statistical distance ε of each other.

A.2 [paper new] Lemma A.2. Lemma A.2 (Poisson summation; tail bound; monotonicity) . Let s > 0 , c ∈ L R , and δ = ρ 1 /s ( L ∗ \ 0) . (a) We have (Poisson) ρ s ( L + c ) = s m det( L ) − 1 X y ∈ L ∗ ρ 1 /s ( y ) e 2 π i ⟨ y,c ⟩ . Moreover, 1 − δ 1+ δ ρ s ( L ) ≤ ρ s ( L + c ) ≤ ρ s ( L ) , and ρ s ( L ) ≥ s m det( L ) − 1 . (b) Let A ≥ 0 be a nonzero symmetric operator on L R , and let x ≥ 0 . For y ∼D L,s,c , h ρ s ( L ) Pr ⟨ y − c, A ( y − c ) ⟩≥ s 2 ( (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ) 2 i ≤ 2 π ρ s ( L − c ) e − x . (c) The function s ↦ ρ s ( L ) is nondecreasing, and s ↦ s − m ρ s ( L ) is nonincreasing.

A.6 [paper new] Lemma A.6. Lemma A.6 (Gaussian mass of the dual lattice; proper subspaces) . Let s > 0 . (a) If L has a basis ( e i ) with ∥ ˜ e i ∥≤ R 1 ≤ s for all i , then ρ 1 /s ( L ∗ ) ≤ (1+2 . 01 e − πs 2 /R 2 1 ) m . (b) D L,s ( L ∩ E ) ≤ 1 2 ρ 2 /s ( L ∗ ) for every proper subspace E of L R . i s i = s m / det ( L ). Write a point of L as

A.7 [paper new] Lemma A.7. Lemma A.7 (Proper subspaces and the first minimum of the dual lattice) . Let M be a Euclidean lattice of rank r , and ς > 0 a number with (2 π ) 1 / 2 ς λ 1 ( M ∗ ) ≥ √ r + 5 . Then a vector y ∼D M,ς lies in a given proper subspace of M R with probability at most 3 4 . 249

A.8 [paper new] Definition A.8. Definition A.8 (Circuits, algorithms, steps) . We fix a finite set of gates with algebraic entries, closed under inverses, that contains the NOT, Hadamard, controlled Hadamard, controlled-NOT and Toffoli gates and the gate diag (1 , 1 , 1 , e 2 π i / 16 ) and is universal in the following sense: for every n ≥ 1 the gates of the set, applied to n qubits, generate a subgroup of the unitary group of ( C 2 ) ⊗ n whose image in the projective unitary group is dense. • A circuit is a finite sequence of gates from this set and of measurements of single qubits in the computational basis; these gates and measurements are its elementary operations . It may have an input register , which contains a bit string and is used only as a control. It may have an output register ; the output of the circuit is then the outcome of a measurement of this register in the computational basis at the end. All qubits outside the input register start in the state | 0 ⟩ , and a measured qubit is afterward used only as a control. The size of a circuit is its number of elementary operations; a circuit without measurements is unitary ; and C ◦ is the unitary circuit obtained from a circuit C by omitting the measurements. • A quantum algorithm is a classical randomized algorithm on a random access machine that may construct circuits, execute them on fresh qubits and use the outcomes. A quantum algorithm is Las Vegas if it terminates with probability one and its output is always correct. The steps of a quantum algorithm are its bit operations, including those for the construction of the circuits, and the elementary operations of these circuits; its number of qubits is the largest number of qubits of these circuits. • Let β be an integer, and let a list of rational numbers of at most β bits each be given; the integer β and these numbers are called parameters . A uniform family of circuits assigns to every choice of the parameters a circuit that reads its input , of at most β bits, from its input register, and whose elementary operations are computed one after the other, in poly ( β ) steps each, by a fixed algorithm that is given the parameters. A uniform circuit with given parameters is the circuit that a uniform family of circuits assigns to these parameters; in a statement on uniform circuits the family does not depend on the values of the parameters. In contrast to a polynomial-time uniform family in the usual sense, which has one circuit for each input length, a uniform family of circuits is indexed by the parameters, and the 250 size of its circuits need not be polynomial in β . Quantum random access to classical or quantum memory is not among the elementary operations. As measured qubits are used only as controls, the outcomes of the measurements of C , together with the output of C , have the same joint distribution as the outcomes of a measurement of the same qubits and of the output register at the end of C ◦ (principle of deferred measurement). The bounds for quantum algorithms also hold, with other absolute constants, if the set of gates is replaced by the set that consists of the NOT, Hadamard, controlled-NOT and Toffoli gates and the gates diag (1 , i) and diag (1 , e 2 π i / 8 ). In fact, the inverses of these six gates and the controlled Hadamard gate are products of a bounded number of them; the proof of Fact A.10 applies to them; and the gate diag (1 , 1 , 1 , e 2 π i / 16 ), which is used only in the quantum Fourier transform of Definition 37.4 , can be replaced by a phase shift (see the paragraph after the proof of Theorem 37.13 ). Conversely, each of the six gates is a product of a bounded number of gates of the set fixed in Definition A.8 , applied to its qubits and one further qubit.

A.9 [paper new] Convention A.9. Convention A.9 (Circuits) . • (Independence) Every execution of an algorithm uses fresh random bits and fresh qubits. Hence every bound for the probability of an event in one execution holds conditionally on the results of all preceding computations. To condition on an execution means to condition on its input, its random bits and the outcomes of its measurements. • (Superposition) The sequence of elementary operations of a uniform circuit C does not depend on its input, so that the circuit C ◦ and its inverse can be applied to superpositions of inputs. Accordingly, a list in a uniform circuit has a fixed number of entries of fixed length, some of which may be empty, and case distinctions are carried out by operations that are controlled by the contents of registers. A list is sorted if its entries are in the lexicographic order of the bit strings that represent them. • (Classical computations) Except in Lemma 13.1 , every function of the input or of the outcomes that is used in the description of a circuit is computed by this circuit (Fact A.10(a) ) into qubits used only as controls, and uncomputed afterward. The functions that occur are computed by deterministic algorithms in time polynomial in the bit length of the input: Hermite and Smith normal forms [ Sto00 ] and the other computations with lattices listed in Appendix A.1 , Gram–Schmidt vectors, size reduction, remainders, products and inverses of matrices, echelon forms over F 2 , approximations of exp, of sin, of square roots and of angles, comparisons of rational numbers, tests of integrality, and lexicographic sorting of bit strings. • (Distances) Distances between vectors of a Hilbert space are taken in its norm, and distances between operators in the operator norm on the subspace on which the ancilla qubits are in the state | 0 ⟩ ; distances between distributions are statistical distances. States, and operators that are approximated by circuits, are compared up to a global phase, that is, a scalar of absolute value one; ancilla qubits that begin and end in the state | 0 ⟩ are omitted. • (Registers) Registers for integers have polynomially many qubits, and this number is chosen such that all integers in the supports of the prepared states are represented. z ∈ Z m α z | z ⟩ lies in the Hilbert space with basis ( | z ⟩ ) z ∈ Z m , and the A vector such as P Hilbert space of a register is identified with the subspace spanned by the | z ⟩ that are represented in it. 251 • (Input) A circuit takes objects as input if it depends on them only by reading them from its input register or, as part of a larger circuit, from qubits that the larger circuit has computed.

B [paper new] Theorem B. Theorem B (Decoding, approximate SIVP and CVP, and Gaussian sampling in module lattices over R ) . Assume (Sampler) . There are quantum algorithms with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , and r = kn . In (a) let γ > 1 be a rational number, J the least integer with v J < γ , and k ∗ = max { k + 1 , 2 J − 1 } ; in the other parts let k ∗ = k + 1 . Let m ∗ = ⌈ (2 n ) Ck 2 ∗ 2 Ck 4 ∗ ⌉ . Given Λ and the data named in the respective part, of at most β bits in total, the algorithms compute the following within 2 C log 2 m ∗ β C steps, those in (a) to (c) with zero error. (a) Bounded distance decoding (BDD) and list decoding, up to distance nd min (Λ) /γ . For t ∈ Λ ⊗ Q and the number γ : a number ϱ ≥ nd min (Λ) /γ with ϱ 2 ∈ Q and the list of all x ∈ Λ with ∥ t − x ∥≤ ϱ . The list has at most (1 + 2 /v J ) J − 1 elements, at most one 3 e if γ > 2 ; and J < 1 + 2( γ − 1) ln γ − 1 if γ ≤ 2 . (b) Approximate SIVP and successive minima problem. Linearly independent vectors y 1 , . . . , y r ∈ Λ with ∥ y j ∥≤ Φ r nd j (Λ) ≤ Φ r λ j (Λ) for all j . (c) Approximate CVP. For t ∈ Λ ⊗ Q : a point y ∈ Λ and a number L ≥ 0 with L 2 ∈ Q , L ≤ dist ( t, Λ) ≤∥ t − y ∥≤ (1 + 4Φ 2 r ) 1 / 2 L and ∥ t − y ∥≤ ( 1 4 + Φ 2 r ) 1 / 2 nd r (Λ) . If dist( t, Λ) ≤ 0 . 49 nd 1 (Λ) , then y is the point of Λ closest to t . 63 (d) Discrete Gaussian sampling. For c ∈ Λ ⊗ Q , rational 0 < ε ≤ 1 2 and ς ≥ ς ε ( r ) η det (Λ) with ς 2 ∈ Q : a sample whose distribution is within statistical distance ε of D Λ ,ς,c (Appendix A.2 ) . Part (a) , which is proved at the end of Section 11.4 , follows from a deterministic classical reduction to the computation of the canonical filtrations of the following module lattices (Corollary 11.17 ): one of ring degree n and rank k , one of ring degree n and rank k + 1, and, if γ ≤ 2, at most one of rank at most 2 J − 1 for each of the ring degrees n/ 2 h , 1 ≤ h ≤ log n . Parts (b) to (d) are proved in Section 13 ; their algorithms also use the quantum step of Regev’s reduction (Proposition B.2 ), in which the decoder of Corollary 11.15 , for the dual lattice, is applied to a superposition of targets. In all four parts the oracle of (Sampler) , a hypothesis that follows from Corollary 1.5 , is called only by Find , on sampling instances of rank at most m ∗ (Theorem A(c) ), that is, for discrete Gaussians on the duals of integral lattices of rank at most m ∗ (Definition 9.5 ). Part (d) yields samples on the given module lattice Λ, with a lower bound for the width that is proportional to η det (Λ). If Λ is the dual of an integral lattice, then η det (Λ) ≤ 1; for the comparison with Corollary 1.5 in this case see Section 13.2 . In the literature the distance in BDD is measured relative to λ 1 : BDD a is the problem for targets at distance less than a λ 1 (Λ) [ LM09 , Definition 2], and decoding is unique at distances less than 1 2 λ 1 (Λ); list decoding up to distance ϱ is the computation of all points of Λ within distance ϱ of the target. As nd 1 ≤ λ 1 ≤ √ r nd 1 , the algorithm of part (a) solves BDD a for a = 1 / ( γ √ r ) and rational targets. The distance nd min (Λ) /γ can be less than 1 2 λ 1 (Λ) for every γ > 1; for example, the Leech lattice ( n = 1, k = 24) has nd min = 1 and λ 1 = 2. By the same inequalities, an algorithm for the canonical filtration of module lattices over R of rank k also solves the problem GapSVP, restricted to these lattices, √ within the approximation factor kn ; for k = 1 this problem can be solved in classical polynomial time, as nd 1 = nd (compare [ LS15 , Section 1]). By [ LS15 , Theorem 4.7], the variant Mod-GIVP of SIVP on module lattices has a quantum reduction to the search problem M-SLWE (Definition 13.4 ); its approximation factor is inversely proportional to the noise rate α in the canonical embedding. For the power-of-two cyclotomic field K the algorithm of part (b) solves Mod-GIVP with the approximation factors that correspond to the noise rates α ≤ f ( n ) / √ n , where f ( n ) = ω ( √ log n ) (Proposition 13.5(a) ); for larger noise rates see Proposition 13.5(b) . Ideals. With the Euclidean norm of the vector of coefficients, the fractional ideals of K are module lattices of rank k = 1 (Section 9.2 ). For k = 1 the canonical filtration of Λ is 0 ⊊ Λ (Lemma 11.5(b) ), and the proof of Theorem B uses Theorem A for module lattices of rank two and, in part (a) for γ ≤ 2, of rank at most 2 J − 1. In parts (b) to (d) we have k ∗ = 2, the approximation factor in part (b) is Φ n = (1 + o (1)) n/ (2 π ), and for n ≥ 2 some of the sampling instances have rank greater than n 52 · 2 2 = n 208 (Remark 23.9 ). The algorithm of Theorem 26.3(b) for short vectors in ideals does not use canonical filtrations, and it is not the case k = 1 of the algorithm of part (b) (Remark 26.4(d) ).

B.1 [paper new] Construction B.1. Construction B.1 (Sampling circuit; following [ Reg09 , Lemma 3.14]) . Let ( e i ) be a basis of Λ, c ∈ Λ R and 0 < ε ≤ 1 2 ; let the Gram matrix of ( e i ), the ⟨ c, e i ⟩ and ε be rational, of at 1 most β bits in total. Let M be the least power of two with M 2 ≥ 49 β 2 2 β , and L = M Λ. Let Q be the set of all y ∈ Λ ∗ with ⟨ y − c, e i ⟩∈ ( − M/ 2 , M/ 2] for all i ; it is a complete set of representatives of Λ ∗ /M Λ ∗ . Let C be a circuit whose input register contains a coset of Λ in L , represented by a bit string of length m log M , and possibly further input, and whose output register contains ‘none’ or the coordinates of an element of L . We consider the unitary circuit that consists of the following operations. 1. Prepare, by Lemma A.11 for L , the basis ( e i /M ), the width 1 2 , a 2 = β + 1 and the √ error bound ε/ 2 5 , a state within ε/ 2 4 of ρ 1 / 2 ( L ) − 1 / 2 P z ∈ L ρ 1 / 2 ( z ) | z ⟩ . Then multiply | z ⟩ by exp(2 π i ⟨ c, z ⟩ ), within ε/ 2 4 . 2. Compute the coset z + Λ, that is, the coordinates of Mz modulo M , into a second register. 3. Apply C ◦ to the second register; subtract the content of its output register from the first register if this content is not ‘none’; apply ( C ◦ ) − 1 . 4. Apply the quantum Fourier transform | k ⟩ ↦ M − m/ 2 P j exp ( − 2 π i k · j/M ) | j ⟩ over ( Z /M ) m to the second register, within ε/ 2 4 . 5. Replace | j ⟩ by | y ⟩ , for the y ∈Q with ⟨ y, e i ⟩≡ j i mod M , represented by the integers ⟨ y, e i ⟩ . As m ≤ β and ∥ e i ∥ 2 ≤ 2 β , Lemma A.11 applies in operation 1, with a bound poly ( β ) for the total bit length of the data in place of β , and 5 m e − π ( β +1) ≤ 2 − β / 2 5 ≤ ε/ 2 5 . The phase shifts in operations 1 and 4 are carried out by Fact A.10(b) , after ⟨ c, z ⟩ is computed modulo 1 within ε/ 2 8 . The circuit takes the Gram matrix, the numbers ⟨ c, e i ⟩ and the further input of C as input. It consists of C ◦ , the inverse of C ◦ and, if the output register of C has poly ( β ) qubits, poly ( β ) further elementary operations; if, moreover, C is a uniform circuit with parameter β ′ in place of β and has size at most 2 poly( β ′ ) , the whole circuit can be constructed in poly ( β, β ′ ) steps per elementary operation, the measurements of C included.

C [paper new] Theorem C. Theorem C (Search Module-LWE over R : list decoding, arbitrary secrets, rounded samples) . Assume (Sampler) . Let γ 0 > 1 and 0 < η ≤ 1 be rational numbers, J the least integer with ∗ 2 Ck 4 ∗ ⌉ . Let A ∈ R m × d be uniform, v J < γ 0 , k ∗ = max { k + 1 , 2 J − 1 } and m ∗ = ⌈ (2 n ) Ck 2 q let the notation be that of Definition 12.8 , and suppose that the following hold. • The kn coefficients of ( s, e ) ∈ R d × R m are independent integer-valued random variables x , with E x 2 ≤ σ 2 s for those of s and E x 2 ≤ σ 2 e for those of e . • For t 0 = 10 (ln n + 2) and the number θ n q of ideals of R that divide q , (Large modulus) ( q/ω ) dm/k ≥ θ q t k 0 . (a) List decoding. There are a quantum algorithm, the same for all values of the parameters and all distributions of ( s, e ) , and a number ϱ with e − η/ 3 λ q ≤ γ 0 ϱ ≤ e − η/ 4 λ q that depends only on d , m , q , ω , γ 0 and η , with the following property. The input of the algorithm consists of q , A , u = As + e , γ 0 , η and ω 2 , of at most β bits in total; with zero error within 2 C log 2 m ∗ β C steps the algorithm computes either the list of all solutions (˜ s, ˜ e ) with ∥ (˜ s, ˜ e ) ∥ ω ≤ ϱ , or a sublattice W ̸ = 0 of Λ ω A with nd( W ) ≤ γ 0 ϱ . If √ α e ≤ q − d/k / (2 η γ 0 kn ) , (Small ratio) then every output other than ‘failure’ is a list of at most (1 + 2 /v J ) J − 1 pairs that contains ( s, e ) , except with probability, over A , s and e , at most 12 (3 / 2) k ln(2 q ) e − ηn/ 5 + exp( − η 2 kn/B 4 0 ) + p 0 ; for γ 0 > 2 the list consists of ( s, e ) alone. (b) Arbitrary secrets. Let s 0 ∈ R d q , let A 1 ∈ R d × d q be uniform and independent of A , s and e , and let u 1 = A 1 s 0 + s and u = As 0 + e ; the rows of ( A 1 , u 1 ) and ( A, u ) are m + d samples with secret s 0 . If A 1 is invertible, then s 0 = A − 1 1 ( u 1 − s ) , and, conditionally and the vector u − AA − 1 on A 1 , (a) holds for the matrix − AA − 1 1 1 u 1 . The matrix A 1 is invertible with probability at least 1 2 if q is an odd prime, and at least 1 / (8 ln 1 / 2 2 q ) for every q ≥ 2 . (c) Rounded samples. Let n ≥ 2 , let q be a prime and, instead of the independence of the coefficients of ( s, e ) and the hypothesis on the coefficients of e , let e = e ′ + χ ( As + e ′ ) with e ′ ∈ R m , where χ : Z /q Z → Z is applied to each coefficient, and the matrix A and the kn coefficients of ( s, e ′ ) are mutually independent. Let the coefficients x of s satisfy | x | ≤ B 0 σ s ≤ ( q/n ) 1 / 2 , and suppose that, for every coefficient x ′ of e ′ and a uniform y ∈ Z /q Z independent of x ′ , the random variable x = x ′ + χ ( y ) satisfies E x 2 ≤ σ 2 e and | x | ≤ B 0 σ e . Then (a) holds, with 2 exp ( − η 2 kn/ (2 B 4 0 )) in place of exp( − η 2 kn/B 4 0 ) , and Pr[ s = 0] in place of p 0 . For every instance ( A, u ) the algorithm of Theorem C(a) computes, with zero error within 2 C log 2 m ∗ β C steps, the list or a sublattice W as stated there. In Theorem C(c) the vector u = As + e is obtained from As + e ′ by adding χ ( y ) to each coefficient y ; the rows of ( A, u ) are called rounded samples (for e ′ = 0 compare learning with rounding [ BPR12 , Definition 3.1]). The vector e depends on As , and the coefficients of an entry of As need not be independent; conditionally on s , the coefficients of the ζ j with j < 1 2 n in such an entry are independent, and so are those with j ≥ 1 2 n , by the following lemma. 73

C.1 [paper new] Lemma C.1. Lemma C.1 (HNF bases; eigenvalues) . Let X be a Euclidean lattice of rank r that is given by a rational Gram matrix Q of at most β bits. (a) The HNF basis of a sublattice of Z r of rank g and determinant d has entries of absolute value at most g d 2 . (b) The least eigenvalue of Q is at least 2 − poly( β ) . (c) Let W be a primitive sublattice of X with det W ≤ 2 G , where G ≥ 0 . Then the HNF basis of W has poly ( β, G ) bits; given X and this basis, Gram matrices of the lattices W , X/W and X ∗ , and, if X is a module lattice and W a submodule, the matrices of ζ on them, can be computed in polynomial time.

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

### B.2 (changed in this step)

title: Proposition B.2

statement: Proposition B.2 (Reduction of Gaussian sampling to decoding) . In the situation of Construction B.1 , for z ∈ L let P ( z ) be the probability that the output of C on the coset z + Λ is z , and put X δ C = ( 1 − P ( z ) ) ρ 1 / 2 ( z ) /ρ 1 / 2 ( L ) , δ Λ = ρ 1 (Λ \ 0) . z ∈ L Suppose that δ Λ ≤ 1 3 and δ C ≤ 1 2 . Then the circuit of Construction B.1 maps | 0 ⟩ to within (2 δ C + 3 δ Λ ) 1 / 2 + 1 y ∈ Λ ∗ D Λ ∗ , 1 ,c ( y ) 1 / 2 | y ⟩⊗| 0 ⟩ . The same number bounds the statistical 2 ε of P distance between D Λ ∗ , 1 ,c and the distribution of the outcome of a measurement of the register of y . The circuit C may contain measurements, and the final state of its ancilla qubits may be arbitrary, because the bound depends only on the numbers P ( z ); compare [ BBBV97 , Section 4] and, for q -ary lattices, [ CH26 , Section 4]. In [ Reg09 , Lemma 3.14] the decoder is an oracle whose answers are always correct, the center is 0, and the decoding radius is less than 1 2 λ 1 (Λ); probabilistic decoders for errors with a discrete Gaussian distribution are treated in [ SSTX09 , Lemma 4.3], and by [ LPR13a , Lemma 4.4] and [ PRSD17 , Lemma 6.7] it suffices that the decoder succeeds with all but negligible probability when the difference between the target and the lattice point has a continuous Gaussian distribution of the width specified there. In Proposition B.2 the bound on δ Λ replaces the hypothesis on λ 1 (Λ). 254 √

uses: A.10, A.2, B.1, A.9

With ideal preparation and phase gates put f(z)=ρ_(1/√2)(z)e^(2πi⟨c,z⟩) for z∈L, so ∥f∥²=ρ_(1/2)(L). Let Ψ be the resulting unit state just after subtraction and uncomputation, and F=Σ_z f(z)|z+Λ⟩. On each input z the amplitude for resetting both the first register and decoder workspace to zero is a(z), the squared norm of the matching output branches of C° on z+Λ: output z resets the first register, and ‘none’ also resets it at z=0. The decoder inverse gives this squared norm by taking the inner product with the forward decoder state. Thus P(z)≤a(z)≤1 even with measured qubits retained coherently as in A.9.

For each v∈Λ, completing the square and applying A.2(a) gives Σ_z|f(z)f(z+v)|=ρ_1(v)ρ_(1/2)(L+v/2)≤ρ_1(v)∥f∥². In the pair expansions of ∥F∥² and ∥f∥⟨0,F,0|Ψ⟩, the terms with v=0 sum to ∥f∥² and at least (1−δ_C)∥f∥² respectively. The remaining terms have absolute sum at most δ_Λ∥f∥² for either expansion, since |a(z)|≤1. Hence F≠0 and the normalized overlap has real part ≥(1−δ_C−δ_Λ)/√(1+δ_Λ)≥1−δ_C−3δ_Λ/2. The unit-state distance is at most √(2δ_C+3δ_Λ).

The exact quotient Fourier coefficient at the label of y∈Λ* is proportional to Σ_(z∈L)f(z)e^(−2πi⟨y,z⟩), since on the grid the character equals the mod-M dot-product character. By Poisson summation it is a positive constant times Σ_(y′∈y+MΛ*)g(y′), where g(y′)=ρ_√2(y′−c). Operation 5 writes these periodized amplitudes on Q. If Φ has unperiodized amplitudes g on Λ*, the unnormalized difference has ℓ¹ norm 2δ′ for δ′=Σ_(y∉Q)g(y): each missing amplitude is added to its coset representative. Normalizing costs distance at most 4δ′/∥Φ∥.

Put x=9β². Outside Q some |⟨y−c,e_i⟩|≥M/2, with M²/4≥(2/π)(1+2x)∥e_i∥² by B.1. The rank-one tail estimate A.2(b) at width √2 and a union bound give δ′≤m e^(−x)ρ_√2(Λ*). Poisson gives ρ_√2(Λ*)≤2^(m/2)det(Λ)(1+δ_Λ) and ∥Φ∥²≥det(Λ)(1−δ_Λ), by its direct Fourier sum. With δ_Λ≤1/3 and det(Λ)≤2^(mβ/2), the normalization error is ≤8m e^(−x)2^(m/2+mβ/4)≤ε/8 since m≤β and ε≥2^(−β). Add the preparation, phase and Fourier errors of B.1 (3ε/16) to obtain the stated distance to Φ/∥Φ∥ with zero workspace. A.10(c) gives the measured bound.

parent dependencies: A.10, A.2, B.1, A.9

parent contract: Proposition B.2. Proposition B.2 (Reduction of Gaussian sampling to decoding) . In the situation of Construction B.1 , for z ∈ L let P ( z ) be the probability that the output of C on the coset z + Λ is z , and put X δ C = ( 1 − P ( z ) ) ρ 1 / 2 ( z ) /ρ 1 / 2 ( L ) , δ Λ = ρ 1 (Λ \ 0) . z ∈ L Suppose that δ Λ ≤ 1 3 and δ C ≤ 1 2 . Then the circuit of Construction B.1 maps | 0 ⟩ to within (2 δ C + 3 δ Λ ) 1 / 2 + 1 y ∈ Λ ∗ D Λ ∗ , 1 ,c ( y ) 1 / 2 | y ⟩⊗| 0 ⟩ . The same number bounds the statistical 2 ε of P distance between D Λ ∗ , 1 ,c and the distribution of the outcome of a measurement of the register of y . The circuit C may contain measurements, and the final state of its ancilla qubits may be arbitrary, because the bound depends only on the numbers P ( z ); compare [ BBBV97 , Section 4] and, for q -ary lattices, [ CH26 , Section 4]. In [ Reg09 , Lemma 3.14] the decoder is an oracle whose answers are always correct, the center is 0, and the decoding radius is less than 1 2 λ 1 (Λ); probabilistic decoders for errors with a discrete Gaussian distribution are treated in [ SSTX09 , Lemma 4.3], and by [ LPR13a , Lemma 4.4] and [ PRSD17 , Lemma 6.7] it suffices that the decoder succeeds with all but negligible probability when the difference between the target and the lattice point has a continuous Gaussian distribution of the width specified there. In Proposition B.2 the bound on δ Λ replaces the hypothesis on λ 1 (Λ). 254 √

parent proof:

Proof. Step 1: the state after operation 3. For z ∈ L put f ( z ) = ρ 1 / 2 ( z ) exp (2 π i ⟨ c, z ⟩ ); so z | f ( z ) | 2 = ρ 1 / 2 ( L ). As the input register and the measured qubits are used only as ∥ f ∥ 2 = P controls, C ◦ | t ⟩| 0 ⟩ = | t ⟩ P o | o ⟩| Ξ t,o ⟩ , where o runs through the contents of the output register, and ∥ Ξ z +Λ ,z ∥ 2 = P ( z ). Let Sub be the subtraction in operation 3, as a unitary operator on the Hilbert space in which the first register has the basis ( | z ⟩ ) z ∈ L ; the first register of the circuit represents the differences z − o for all z in the support of the state prepared in operation 1 and all contents o of the output register other than ‘none’ (Convention A.9 ). The state after operation 3 is within ε/ 2 3 of the unit vector Υ = ∥ f ∥ − 1 X z ∈ L f ( z ) ( C ◦ ) − 1 Sub C ◦ | z ⟩| z + Λ ⟩| 0 ⟩ . o | z − o ⟩| t ⟩| o ⟩| Ξ t,o ⟩ , where z − o For t = z + Λ the operator Sub maps | z ⟩⊗C ◦ | t ⟩| 0 ⟩ to P stands for z if o is ‘none’. The inner product of | 0 ⟩⊗C ◦ | t ⟩| 0 ⟩ with this vector is a number a ( z ) with a ( z ) = P ( z ) for z ̸ = 0, and P (0) ≤ a (0) ≤ 1. Therefore the inner product of | 0 ⟩| t ⟩| 0 ⟩ with the summand corresponding to z in ∥ f ∥ Υ is a ( z ) f ( z ). z ∈ L f ( z ) | z + Λ ⟩ . Then ∥ f ∥⟨| 0 ⟩⊗ F ⊗| 0 ⟩ , Υ ⟩ is the sum of Step 2: the vector F . Let F = P the numbers f ( z + v ) f ( z ) a ( z ) over z ∈ L and v ∈ Λ, and ∥ F ∥ 2 is the sum of the numbers f ( z + v ) f ( z ). The terms with v = 0 add up to at least (1 − δ C ) ∥ f ∥ 2 in the first sum, and to ∥ f ∥ 2 in the second. For v ∈ Λ, the identity ∥ z ∥ 2 + ∥ z + v ∥ 2 = 2 ∥ z + v/ 2 ∥ 2 + 1 2 ∥ v ∥ 2 and (Poisson) give X z ∈ L | f ( z ) f ( z + v ) | = ρ 1 ( v ) ρ 1 / 2 ( L + v/ 2) ≤ ρ 1 ( v ) ∥ f ∥ 2 ; so the absolute values of the other terms add up to at most δ Λ ∥ f ∥ 2 . Hence F ̸ = 0 and ∥ F ∥≤ (1 + δ Λ ) 1 / 2 ∥ f ∥ , and the inner product of | 0 ⟩⊗ ( F/ ∥ F ∥ ) ⊗| 0 ⟩ and Υ has real part at least (1 − δ C − δ Λ ) ∥ f ∥ / ∥ F ∥≥ (1 − δ C − δ Λ )(1 − 1 2 δ Λ ) ≥ 1 − δ C − 3 2 δ Λ . Thus the distance between these unit vectors is at most (2 δ C + 3 δ Λ ) 1 / 2 . i k i e i /M ∈ L Step 3: the Fourier transform. For y ∈ Λ ∗ with ⟨ y, e i ⟩≡ j i modulo M and z = P we have ⟨ y, z ⟩≡ k · j/M modulo 1. Hence the coefficient of | j ⟩ in the transform of For y ∈ Λ ∗ and a coset u of M Λ ∗ in Λ ∗ put F is M − m/ 2 P z ∈ L f ( z ) exp ( − 2 π i ⟨ y, z ⟩ ). g ( y ) = ρ √ y ′ ∈ u g ( y ′ ). By (Poisson) for the lattice L ∗ = M Λ ∗ , the width √  2 ( y − c ) and g u = P 2 and the vector y − c , the coefficient of | j ⟩ is a positive constant times g u for u = y + M Λ ∗ . Step 4: comparison with the Gaussian state. Operation 5 maps the transform of F/ ∥ F ∥ y ∈ Λ ∗ g ( y ) | y ⟩ is to Φ ′ / ∥ Φ ′ ∥ , where Φ ′ = P y ∈Q g y + M Λ ∗ | y ⟩ . The squared norm of Φ = P y D Λ ∗ , 1 ,c ( y ) 1 / 2 | y ⟩ . The absolute values of the coefficients of ρ 1 (Λ ∗ − c ), and Φ / ∥ Φ ∥ = P y / ∈Q g ( y ); hence the distance between Φ ′ / ∥ Φ ′ ∥ and Φ / ∥ Φ ∥ Φ ′ − Φ add up to 2 δ ′ , where δ ′ = P is at most 4 δ ′ / ∥ Φ ∥ . Let x = 9 β 2 . If y / ∈Q , then ⟨ y − c, e i ⟩ 2 ≥ M 2 / 4 ≥ 2 √  π (1 + 2 x ) ∥ e i ∥ 2 for 2 and the operators some i . Therefore Lemma A.2(b) with Remark A.3 , for the width y ↦⟨ y, e i ⟩ e i , gives δ ′ ≤ m e − x ρ √ 2 (Λ ∗ ). By (Poisson) , ρ √ 2 (Λ ∗ ) ≤ 2 m/ 2 det(Λ) (1 + δ Λ ) and ∥ Φ ∥ 2 ≥ det (Λ) (1 − δ Λ ); and det (Λ) ≤ Q i ∥ e i ∥≤ 2 mβ/ 2 . As m ≤ β and ε ≥ 2 − β , it follows that 4 δ ′ / ∥ Φ ∥≤ 8 m e − x 2 m/ 2+ mβ/ 4 ≤ ε/ 2 3 . Step 5: the total distance. The distances add up to ε/ 2 3 +(2 δ C +3 δ Λ ) 1 / 2 + ε/ 2 4 + ε/ 2 3 = (2 δ C + 5 3 δ Λ ) 1 / 2 + 5 16 ε , and 16 ≤ 1 2 . The assertion on the distribution follows from Fact A.10(c) .

### 30.1 (changed in this step)

title: Proposition 30.1

statement: Proposition 30.1 (Short dual vectors with respect to a second inner product) . There is a quantum algorithm that, given the Gram matrices of b and ⟨· , ·⟩ on ( e i ) , a full-rank set in Λ ♯ of norm at most 12 m with respect to b , a rational number s 2 with (Tr A ) 1 / 2 + (17 ∥ A ∥ ) 1 / 2 ≤ ( π/ 2) 1 / 2 s, and a rational number 0 < ε ≤ 1 2 , of at most β bits in total, returns linearly independent √ 2 m or, with probability at most ε , ‘failure’ . It consists of y 1 , . . . , y m ∈ Λ ∗ with ∥ y i ∥≤ s 3 m ⌈ log ( m/ε ) ⌉ executions of the circuit of Proposition 7.3 for the width s , the center 0 and the error bound 1 8 , and of poly( β ) further steps.

uses: 7.1, 7.2, 7.3, A.2, A.6

Proof. By Lemma 7.1(b) we may assume that s = 1. Take m blocks of 3⌈log(m/ε)⌉ ≥ 3 ln(m/ε) samples, obtained by Proposition 7.3, with center 0 and 1/8 in place of ε; condition (7.1) holds, as 4 ln 64 ≤ 17. A sample y is selected if ⟨y, y⟩ ≤ 2m and y is linearly independent of the samples selected before; both conditions are tested in exact arithmetic. If m samples are selected, they are returned; otherwise the output is ‘failure’. Let y ∼ D_{Λ*,1}. By Lemma A.2(b) for the identity operator of (Λ_R, ⟨·, ·⟩) and x = 3, ⟨y, y⟩ ≥ (√m + √6)²/(2π) with probability at most e^{−3}; and (√m + √6)² ≤ (1 + √6)²m ≤ 4πm. By Lemma A.6(b), y lies in a given proper subspace with probability at most (1/2)(1 + ρ_2(Λ \ 0)). By Lemma 7.2(b) for the width 1/2 and x = 17/2, we have ρ_2(Λ \ 0) ≤ 2e^{−17/2} < 0.001. Hence, as long as fewer than m samples are selected, the next sample is selected with probability at least 1 − 1/2 − 0.001 − e^{−3} − 1/8 ≥ 3/10, conditionally on the preceding samples. If fewer than m samples are selected in total, there is a block that begins with fewer than m selected samples and in which no sample is selected; the existence of such a block has probability at most m(7/10)^{3 ln(m/ε)} ≤ m(m/ε)^{−1.07} ≤ ε.

parent dependencies: 7.1, 7.2, 7.3, 7.4, A.6

parent contract: Proposition 30.1. Proposition 30.1 (Short dual vectors with respect to a second inner product) . There is a quantum algorithm that, given the Gram matrices of b and ⟨· , ·⟩ on ( e i ) , a full-rank set in Λ ♯ of norm at most 12 m with respect to b , a rational number s 2 with (Tr A ) 1 / 2 + (17 ∥ A ∥ ) 1 / 2 ≤ ( π/ 2) 1 / 2 s, and a rational number 0 < ε ≤ 1 2 , of at most β bits in total, returns linearly independent √ 2 m or, with probability at most ε , ‘failure’ . It consists of y 1 , . . . , y m ∈ Λ ∗ with ∥ y i ∥≤ s 3 m ⌈ log ( m/ε ) ⌉ executions of the circuit of Proposition 7.3 for the width s , the center 0 and the error bound 1 8 , and of poly( β ) further steps.

parent proof:

Proof. By Lemma 7.1(b) we may assume that s = 1. The proof is that of Proposition 7.4 , with the following changes. Take m blocks of 3 ⌈ log ( m/ε ) ⌉ samples, obtained by Proposition 7.3 , with center 0 and 1 8 in place of ε ; condition ( 7.1 ) holds, as 4 ln 64 ≤ 17. A sample y is selected if ⟨ y, y ⟩≤ 2 m and y is linearly independent of the samples selected before. For y ∼D Λ ∗ , 1 the first condition fails with probability at most e − 3 , and y lies in a given proper subspace with probability at most 1 ( 1 + ρ 2 (Λ \ 0) ) , by Lemma A.6(b) . By Lemma 7.2(b) for the width 1 2 2 and x = 17 2 , we have ρ 2 (Λ \ 0) ≤ 2 e − 17 / 2 < 0 . 001. Hence, as long as fewer than m samples are selected, the next sample is selected with probability at least 1 10 , conditionally on 2 − 0 . 001 − e − 3 − 1 8 ≥ 3 the preceding samples. The bound for the probability of ‘failure’ follows as in the proof of Proposition 7.4 .

### 7.4 (changed in this step)

title: Proposition 7.4 (Dual vectors of norm at most 6 m)

statement: Proposition 7.4 (Dual vectors of norm at most 6 m). There is a quantum algorithm that,
given the Gram matrix of an integral form b on Λ, a full-rank set in Λ^{♯}of norm at most
12 m, and 0 < ε ≤(1/2), of at most β bits in total, returns a full-rank set in Λ^{♯}of norm at
most 6 m or, with probability at most ε, ‘failure’. Its number of steps and its number of
qubits are at most N(m + 1, 145m^{2}) poly(β).

uses: 30.1, 7.3

Proof. Let s > 0 be such that s² is the least integer with s² ≥ (100/157)(√m + √17)²; so s² ≥ (2/π)(√m + √17)². Apply Proposition 30.1 with ⟨·, ·⟩ = b, so that A = 1 and Λ* = Λ♯, with this s and ε, and with a bound poly(β) for the bit length of the data; its hypothesis √m + √17 ≤ (π/2)^{1/2}s holds. Its output y_1, …, y_m is a full-rank set in Λ♯ of norm at most s√(2m) ≤ 6m, as 2ms² ≤ (200m/157)(√m + √17)² + 2m ≤ 36m². It consists of 3m⌈log(m/ε)⌉ ≤ poly(β) executions of the circuit of Proposition 7.3, which has size at most N(m + 1, 145m²) poly(β) and is constructed in as many steps, and of poly(β) further steps.

parent dependencies: 7.3, 7.2, A.2, A.6

parent contract: Proposition 7.4 (Dual vectors of norm at most 6 m). Proposition 7.4 (Dual vectors of norm at most 6 m). There is a quantum algorithm that,
given the Gram matrix of an integral form b on Λ, a full-rank set in Λ^{♯}of norm at most
12 m, and 0 < ε ≤(1/2), of at most β bits in total, returns a full-rank set in Λ^{♯}of norm at
most 6 m or, with probability at most ε, ‘failure’. Its number of steps and its number of
qubits are at most N(m + 1, 145m^{2}) poly(β).

parent proof:

Proof. Step 1: the algorithm. Let s > 0 be such that s^{2} is the least integer with s^{2} ≥
100
_{157}(√m +
√
17)^{2}; so s^{2} ≥^{2}
_{π}(√m +
√
17)^{2}. Apply Proposition 7.3 with ⟨·, ·⟩= b, so that
A = 1 and Λ^{∗}= Λ^{♯}, with this s, the center 0, and (1/8) in place of ε; condition (7.1) holds,
as 4 ln 64 ≤17.
Take m blocks of 3⌈log(m/ε)⌉≥3 ln(m/ε) samples.
A sample y is
selected if ∥y∥≤s
√
2m and y is linearly independent of the samples selected before; both
conditions are tested in exact arithmetic. If m samples are selected, they are returned;
otherwise the output is ‘failure’. The norm of the set that is returned is at most 6 m, as
2ms^{2} ≤^{200 m}
_{157} (√m +
√
17)^{2} + 2m ≤36 m^{2}.
Step 2: the probability. Let y ∼D_{Λ}♯_{,s}. By Lemma A.2(b) for A = 1 and x = 3, ∥y∥^{2} ≥
s^{2}(√m+
√
6)^{2}/(2π) with probability at most e^{−3}; and (√m+
√
6)^{2} ≤(1+
√
6)^{2}m ≤4πm. By
Lemma A.6(b), y lies in a given proper subspace with probability at most ^{1}
2
(1 + ρ_{2/s}(Λ \ 0)
);
and ρ_{2/s}(Λ \ 0) ≤2 e^{−17/2} < 0.001, by Lemma 7.2(b) with s/2 in place of s and x = (17/2) , as
√m +
√
17 ≤(2π)^{1/2}s/2. Hence, as long as fewer than m samples are selected, the next
sample is selected with probability at least 1 −(1/2) −0.001 −e^{−3} −(1/8) ≥(3/10), conditionally on
the preceding samples. If fewer than m samples are selected in total, there is a block that
begins with fewer than m selected samples and in which no sample is selected; the existence
of such a block has probability at most m ( (7/10))^{3 ln(m/ε)} ≤m (m/ε)^{−1.07} ≤ε.

### 11.5 (changed in this step)

title: Lemma 11.5

statement: Lemma 11.5 (The sublattices Λ ≤ λ of a module lattice; rank-one submodules) . Let (Λ , ζ ) be a module lattice of ring degree n and rank k , and λ > 0 . (a) Λ ≤ λ is a saturated submodule. Each value of j ↦ nd j (Λ) occurs with a multiplicity divisible by n ; nd min (Λ) is attained at a saturated submodule, and η det (Λ) at the quotient by a saturated submodule. (b) A module lattice over R of rank one is semistable. (c) For 0 ̸ = x ∈ Λ we have nd (Λ ∩ Kx ) ≤ nd ( Rx ) ≤∥ x ∥ ; and Λ ≤ λ contains every saturated rank-one submodule L with nd( L ) ≤ λ and every x with nd( Rx ) ≤ λ .

uses: 10.1, 10.5, 10.8, 11.2

Proof. (a) The terms X_i of the canonical filtration of Λ are saturated submodules (Theorem 10.1), and Λ_{≤λ} is one of them. The value α_i = nd(X_i/X_{i−1}) occurs with multiplicity rk X_i − rk X_{i−1}, a multiple of n, and nd_min(Λ) = α_1 = nd(X_1) and η_det(Λ) = α_s = nd(Λ/X_{s−1}) by (10.3) of Corollary 10.8. (b) The only saturated submodules are 0 and the lattice itself; apply (a). (c) The submodule Λ ∩ Kx is the saturation of Rx, and Rx is spanned by the n vectors ζ^i x, of norm ∥x∥; so the inequalities hold by (Index) of Lemma 10.5 and Hadamard’s inequality. The other assertions follow from (b) and Corollary 11.2(a). For R itself Lemma 11.5(b) is due to Grayson [Gra84, Observation 1.22], whose argument the proof follows.

parent dependencies: 10.5, 11.2, 11.4, C.1

parent contract: Lemma 11.5. Lemma 11.5 (The sublattices Λ ≤ λ of a module lattice; rank-one submodules) . Let (Λ , ζ ) be a module lattice of ring degree n and rank k , and λ > 0 . (a) Λ ≤ λ is a saturated submodule. Each value of j ↦ nd j (Λ) occurs with a multiplicity divisible by n ; nd min (Λ) is attained at a saturated submodule, and η det (Λ) at the quotient by a saturated submodule. (b) A module lattice over R of rank one is semistable. (c) For 0 ̸ = x ∈ Λ we have nd (Λ ∩ Kx ) ≤ nd ( Rx ) ≤∥ x ∥ ; and Λ ≤ λ contains every saturated rank-one submodule L with nd( L ) ≤ λ and every x with nd( Rx ) ≤ λ .

parent proof:

Proof. (a) The terms X i of the canonical filtration of Λ are saturated submodules (Theo- rem 10.1 ), and Λ ≤ λ is one of them. The value α i = nd ( X i /X i − 1 ) occurs with multiplicity rk X i − rk X i − 1 , a multiple of n , and nd min (Λ) = α 1 = nd ( X 1 ) and η det (Λ) = α s = nd(Λ /X s − 1 ) by ( 10.3 ). (b) The only saturated submodules are 0 and the lattice itself; apply (a) . (c) The submodule Λ ∩ Kx is the saturation of Rx , and Rx is spanned by the n vectors ζ i x , of norm ∥ x ∥ ; so the inequalities hold by (Index) of Lemma 10.5 and Hadamard’s inequality. The other assertions follow from (b) and Corollary 11.2(a) . For R itself Lemma 11.5(b) is due to Grayson [ Gra84 , Observation 1.22], whose argument the proof follows. 62 Representation of points and sublattices. In algorithms a point of Λ ⊗ Q is given by its coordinates in the given basis of Λ, and a primitive sublattice by its HNF basis with respect to this basis. If Λ is given by at most β bits, a primitive sublattice of determinant at most 2 G , G ≥ 0, is given by poly ( β, G ) bits, and saturated submodules, quotients and duals can be computed in polynomial time (Lemma C.1 ). In particular, the terms X i of the canonical filtration of a lattice X given by poly ( β ) bits are given by poly ( β ) bits, as det X i ≤ max { 1 , det X } by Corollary 11.4(a) .

### 11.4 (changed in this step)

title: Corollary 11.4

statement: Corollary 11.4 (The numbers nd j ) . Let X be a Euclidean lattice of rank r ≥ 1 , with the canonical filtration ( X i ) i ≤ s , and let α 0 = 0 , α i = nd ( X i /X i − 1 ) for 1 ≤ i ≤ s , and α s +1 = ∞ . (a) We have X ≤ λ = X i for 0 ≤ i ≤ s and λ > 0 with α i ≤ λ < α i +1 , and, for 1 ≤ j ≤ r and with the maximum taken over all sublattices W of X , nd j ( X ) = min { λ > 0 : rk X ≤ λ ≥ j } , Y nd j ( X ∗ ) = 1 / nd r +1 − j ( X ) , j nd j ( X ) = det X, λ rk W λ n o Y max max 1 , ≤ ρ λ ( X ) ( λ > 0) . (11.2) W ⊆ X det W = nd j ( X ) j ≤ r (b) Let 0 = Y 0 ⊊ · · · ⊊ Y p = X be primitive sublattices, with the successive quotients P i . For rk Y i − 1 < j ≤ rk Y i , min i ′ ≥ i nd min ( P i ′ ) ≤ nd j ( X ) ≤ max i ′ ≤ i η det ( P i ′ ); for the Gram–Schmidt vectors ˜ b i of a basis, min i ≥ j ∥ ˜ b i ∥≤ nd j ( X ) ≤ max i ≤ j ∥ ˜ b i ∥ . 61 (c) nd j ( X ) ≤ λ j ( X ) for 1 ≤ j ≤ r , λ 1 ( X ) ≤ √ r nd 1 ( X ) , and 2 3 nd r ( X ) ≤ η 1 / 2 ( X ) .

uses: 10.5, 10.7, 10.8, 11.2, 2.2, A.2

Proof. (a) The first assertion is Corollary 10.8(b) for t = −ln λ, and it implies the formula for nd_j(X). The formula for nd_j(X*) follows from Corollary 10.8(c), that for the product from (Additivity) of Lemma 10.5. The maximum in (11.2) is attained at W = X_{≤λ} (Theorem 10.7(b)), and is the product of the λ/nd_j(X) with nd_j(X) ≤ λ; moreover ρ_λ(X) ≥ ρ_λ(W) ≥ λ^{rk W}/det W, by (Poisson) of Lemma A.2 for W. (b) For λ = max_{i′≤i} η_det(P_{i′}) we have η_det(Y_i) ≤ λ (Corollary 11.2(c)); so Y_i ⊆ X_{≤λ} (Theorem 10.7(b)), and nd_j(X) ≤ λ. For 0 < λ < min_{i′≥i} nd_min(P_{i′}) we have nd_min(X/Y_{i−1}) > λ; so X_{≤λ} ⊆ Y_{i−1} (Theorem 10.7(b)), and nd_j(X) > λ. For a basis (b_i), the successive quotients of the chain of the lattices Y_i = Zb_1 + ⋯ + Zb_i are isometric to the Zb̃_i. (c) The vectors of norm at most λ_j(X) span a space of dimension at least j, and they lie in X_{≤λ_j(X)}; so nd_j(X) ≤ λ_j(X). By Minkowski’s first theorem, λ_1(X) ≤ λ_1(X_1) ≤ √r nd(X_1) = √r nd_1(X). For ς = η_{1/2}(X), (11.2) for X* and λ = 1/ς gives 3/2 ≥ ρ_{1/ς}(X*) ≥ nd_r(X)/ς. The numbers nd and nd_min are defined in [Dad19, Definition 2.2], where the second is denoted by τ; for the Gram–Schmidt vectors compare [PT08, Lemma 1]. The number η_det(X) is that of [APSD18, Section 1.2]; in [RSD24, Section 1] the symbol η_det(X) denotes our η_det(X*). The last inequality of Corollary 11.4(c) is the first inequality of [RSD24, (1)], for X*. The inequalities nd_j(X) ≤ λ_j(X) and the inequality in (11.2) are well known.

parent dependencies: 10.5, 10.7, 10.8, 11.2, 11.7, 2.2, A.2

parent contract: Corollary 11.4. Corollary 11.4 (The numbers nd j ) . Let X be a Euclidean lattice of rank r ≥ 1 , with the canonical filtration ( X i ) i ≤ s , and let α 0 = 0 , α i = nd ( X i /X i − 1 ) for 1 ≤ i ≤ s , and α s +1 = ∞ . (a) We have X ≤ λ = X i for 0 ≤ i ≤ s and λ > 0 with α i ≤ λ < α i +1 , and, for 1 ≤ j ≤ r and with the maximum taken over all sublattices W of X , nd j ( X ) = min { λ > 0 : rk X ≤ λ ≥ j } , Y nd j ( X ∗ ) = 1 / nd r +1 − j ( X ) , j nd j ( X ) = det X, λ rk W λ n o Y max max 1 , ≤ ρ λ ( X ) ( λ > 0) . (11.2) W ⊆ X det W = nd j ( X ) j ≤ r (b) Let 0 = Y 0 ⊊ · · · ⊊ Y p = X be primitive sublattices, with the successive quotients P i . For rk Y i − 1 < j ≤ rk Y i , min i ′ ≥ i nd min ( P i ′ ) ≤ nd j ( X ) ≤ max i ′ ≤ i η det ( P i ′ ); for the Gram–Schmidt vectors ˜ b i of a basis, min i ≥ j ∥ ˜ b i ∥≤ nd j ( X ) ≤ max i ≤ j ∥ ˜ b i ∥ . 61 (c) nd j ( X ) ≤ λ j ( X ) for 1 ≤ j ≤ r , λ 1 ( X ) ≤ √ r nd 1 ( X ) , and 2 3 nd r ( X ) ≤ η 1 / 2 ( X ) .

parent proof:

Proof. (a) The first assertion is Corollary 10.8(b) for t = − ln λ , and it implies the formula for nd j ( X ). The formula for nd j ( X ∗ ) follows from Corollary 10.8(c) , that for the product from (Additivity) of Lemma 10.5 . The maximum in ( 11.2 ) is attained at W = X ≤ λ (Theorem 10.7(b) ), and is the product of the λ/ nd j ( X ) with nd j ( X ) ≤ λ ; moreover ρ λ ( X ) ≥ ρ λ ( W ) ≥ λ rk W / det W , by (Poisson) of Lemma A.2 for W . (b) For λ = max i ′ ≤ i η det ( P i ′ ) we have η det ( Y i ) ≤ λ (Corollary 11.2(c) ); so Y i ⊆ X ≤ λ (The- orem 10.7(b) ), and nd j ( X ) ≤ λ . For 0 < λ < min i ′ ≥ i nd min ( P i ′ ) we have nd min ( X/Y i − 1 ) > λ ; so X ≤ λ ⊆ Y i − 1 (Theorem 10.7(b) ), and nd j ( X ) > λ . For a basis ( b i ), the successive quotients of the chain of the lattices Y i = Z b 1 + · · · + Z b i are isometric to the Z ˜ b i . (c) The vectors of norm at most λ j ( X ) span a space of dimension at least j , and they lie in X ≤ λ j ( X ) ; so nd j ( X ) ≤ λ j ( X ). By Minkowski’s first theorem, λ 1 ( X ) ≤ λ 1 ( X 1 ) ≤ √ r nd ( X 1 ) = √ r nd 1 ( X ). For ς = η 1 / 2 ( X ), ( 11.2 ) for X ∗ and λ = 1 /ς gives 3 2 ≥ ρ 1 /ς ( X ∗ ) ≥ nd r ( X ) /ς . By ( 10.3 ) we have nd min ( X/X i − 1 ) = α i = η det ( X i ) for 1 ≤ i ≤ s ; for a module lattice X , Theorem B , stated in Section 11.2 , therefore yields list decoding in X/X i − 1 up to distance α i /γ for every rational γ > 1, with a bound for the number of steps that depends on γ , and samples from discrete Gaussians on X i of all widths at least ς ε ( rk Z X i ) α i (Definition 11.7 ). The numbers nd and nd min are defined in [ Dad19 , Definition 2.2], where the second is denoted by τ ; for the Gram–Schmidt vectors compare [ PT08 , Lemma 1]. The number η det ( X ) is that of [ APSD18 , Section 1.2]; in [ RSD24 , Section 1] the symbol η det ( X ) denotes our η det ( X ∗ ). The last inequality of Corollary 11.4(c) is the first inequality of [ RSD24 , (1)], for X ∗ . The inequalities nd j ( X ) ≤ λ j ( X ) and the inequality in ( 11.2 ) are well known.

### 13.8 (changed in this step)

title: Corollary 13.8

statement: Corollary 13.8 (The canonical filtration of an NTRU lattice) . Let h ∈ R q , let 0 ̸ = ( f, g ) ∈ M h , and let L be the saturated rank-one submodule of M h that contains ( f, g ) . If the geometric mean Nm ( f ¯ f + g ¯ g ) 1 /n of the images of f ¯ f + g ¯ g under the n embeddings of K into C is less than q , then the canonical filtration of M h is 0 ⊊ L ⊊ M h .

uses: 11.5, 13.6

Proof. For z = ( f, g ) the Gram matrix of the vectors ζ i z , 0 ≤ i < n , is the matrix of multiplication by f ¯ f + g ¯ g in the basis ( ζ i ) 0 ≤ i<n of K over Q . Hence, by Lemma 11.5(c) , nd( L ) ≤ nd( Rz ) = Nm( f ¯ f + g ¯ g ) 1 / (2 n ) < √ q. The assertion follows from Corollary 13.6(a) , (b) .

parent dependencies: 11.5, 13.6, 3.1

parent contract: Corollary 13.8. Corollary 13.8 (The canonical filtration of an NTRU lattice) . Let h ∈ R q , let 0 ̸ = ( f, g ) ∈ M h , and let L be the saturated rank-one submodule of M h that contains ( f, g ) . If the geometric mean Nm ( f ¯ f + g ¯ g ) 1 /n of the images of f ¯ f + g ¯ g under the n embeddings of K into C is less than q , then the canonical filtration of M h is 0 ⊊ L ⊊ M h .

parent proof:

Proof. For z = ( f, g ) the Gram matrix of the vectors ζ i z , 0 ≤ i < n , is the matrix of multiplication by f ¯ f + g ¯ g in the basis ( ζ i ) 0 ≤ i<n of K over Q . Hence, by Lemma 11.5(c) , nd( L ) ≤ nd( Rz ) = Nm( f ¯ f + g ¯ g ) 1 / (2 n ) < √ q. The assertion follows from Corollary 13.6(a) , (b) . The hypothesis of Corollary 13.8 holds if ∥ ( f, g ) ∥ < √ q , as nd ( Rz ) ≤∥ z ∥ for z = ( f, g ). A ( γ, q )-NTRU instance over K in the sense of [ PMS21 , Definition 3.1] is an h for which M h contains a vector ( f, g ) ̸ = 0 with √ n ∥ f ∥≤ √ q/γ and √ n ∥ g ∥≤ √ q/γ ; in that paper the norm is that induced by the canonical embedding, and the letters f and g are interchanged. √ For these instances and γ > 2 the computation of the saturated rank-one submodule L that contains ( f, g ) is equivalent to the search NTRU module problem of [ PMS21 , Definition 3.6], which is defined over all number fields. 90

### D (changed in this step)

title: Theorem D

statement: Theorem D (Module-SIS; module lattices of rank two) . Assume (Sampler) , and let Φ ∞ = ( √ r + 7) ( ln (16 r )) 1 / 2 /π for integers r ≥ 1 . There are quantum algorithms that r compute the following, with zero error within 2 C log 2 m ∗ β C steps, for m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ , where k = 2 in (b) . (a) For integers 1 ≤ d < k and q ≥ 2 and A ∈ R d × k q : a vector y ̸ = 0 in R k with Ay = 0 modulo q , ∥ y ∥≤ Φ kn q d/k and ∥ y ∥ ∞ ≤ Φ ∞ kn q d/k . 87 (b) For a module lattice M over R of rank two: the unique saturated rank-one submodule L with nd ( L ) < nd ( M ) , if there is such a submodule, and otherwise a certificate that M is semistable, that is, that nd( L ′ ) ≥ nd( M ) for all saturated rank-one submodules L ′ of M . In (a) the matrix A is arbitrary; by Minkowski’s first theorem there is a vector y ̸ = 0 in √ R k with Ay = 0 modulo q and ∥ y ∥≤ kn q d/k . The trivial solutions, q times a vector of the standard basis of R k , have both norms equal to q ; this exceeds the first bound of (a) if q 1 − d/k > Φ kn , and the second if q 1 − d/k > Φ ∞ kn . A reduction from Module-SIS over R to Mod-GIVP (Definition 13.4 ) is given in [ LS15 , Section 5]. An NTRU lattice M (Definition 13.7 ) has nd ( M ) = √ q ; therefore the algorithm of (b) computes the saturated rank-one submodule L that contains the secret key, a short vector ( f, g ) ̸ = 0 of M , if nd( L ) < √ q (Corollary 13.8 ).

uses: 13.4, 13.6, 13.7, 13.8, 9.9, A.2, A.7, B, C.1

Proof of Theorem D (a) . Step 1: the lattice. The vectors y ∈ R k with Ay = 0 modulo q form a module lattice M of rank k that contains qR k and has index at most q dn in R k ; hence nd 1 ( M ) ≤ nd ( M ) ≤ q d/k . A Z -basis of M , the kernel of the map y ↦ Ay from R k to R d q , can be obtained by the computation of a Hermite normal form. The canonical filtration of M is computed by the algorithm of Corollary 9.9 , executed at most twice, until its output is not ‘failure’; if both outputs are ‘failure’, so is the output of the algorithm. Let X be the first nonzero term of this filtration. It is semistable; hence we may put λ = η det ( X ) = nd( X ) = nd 1 ( M ) ≤ q d/k . The module lattices M and X , of determinant at most q dn , are given by poly ( β ) bits (Lemma C.1(a) , (c) ); and λ ≥ 1, as X ⊆ R k is an integral lattice. Step 2: the width and the bounds. Let r = kn , ε = 2 − 4 , so that (14 ln (2 /ε )) 1 / 2 ≤ 6 . 97, and x = ln (16 r ). As k ≥ 2, x ≥ ln 32, and therefore 1 + (2 x ) 1 / 2 < 2 x 1 / 2 . Compute numbers ς, τ, τ ′ > 0 with rational squares such that ( √ r + 6 . 97) λ ≤ (2 π ) 1 / 2 ς ≤ ( √ r + 7) λ, ( √ r + 3 . 17) ς ≤ (2 π ) 1 / 2 τ, τ ≤ Φ r λ, ( 1 + (2 x ) 1 / 2 ) ς ≤ (2 π ) 1 / 2 τ ′ , τ ′ ≤ Φ ∞ r λ. Such numbers exist, because ( √ r + 3 . 17)( √ r + 7) < 2 π Φ r and ( 1 + (2 x ) 1 / 2 ) ( √ r + 7) < 2 x 1 / 2 ( √ r + 7) = 2 π Φ ∞ r . In these two inequalities, and in √ r + 6 . 97 < √ r + 7, the right-hand side is at least 1 + 1 / poly ( r ) times the left-hand side, and 1 ≤ λ ≤ q ; hence ς 2 , τ 2 and τ ′ 2 can be chosen with poly ( β ) bits and computed in polynomial time. Moreover ς ≥ ς ε ( rk X ) λ , as Theorem B(d) requires for X . Step 3: the algorithm. Draw up to 12 samples by the algorithm of Theorem B(d) , for X , ς , ε and the center 0; return the first y ̸ = 0 with ∥ y ∥≤ τ and ∥ y ∥ ∞ ≤ τ ′ , and ‘failure’ if there is none. Step 4: the probability of failure. Let y ∼D X,ς . • By Lemma A.2(b) , ∥ y ∥ > τ with probability at most e − 5 . • The square of a given coefficient of y is ⟨ y, By ⟩ for a symmetric operator B ≥ 0 on X R with Tr B = ∥ B ∥≤ 1. If B = 0, the coefficient is 0; otherwise, by the same lemma, it exceeds τ ′ in absolute value with probability at most e − x = 1 / (16 r ). As y has r 1 coefficients, ∥ y ∥ ∞ > τ ′ with probability at most 16 . 88 • As λ 1 ( X ∗ ) ≥ 1 /λ , the event y = 0 has probability at most 3 4 (Lemma A.7 ). Hence a sample satisfies the conditions of Step 3 with probability at least 1 − 3 4 − e − 5 − 1 16 − 2 − 4 > 0 . 11, and 0 . 89 12 < 1 4 . In Step 1 both outputs are ‘failure’ with probability at most 1 4 ; therefore ‘failure’ has probability at most 1 4 + 1 4 . The bound for the number of steps in Theorem B(d) , with k ∗ ≤ k + 1 ≤ 2 k , is of the asserted form.

Proof of Theorem D (b) . This is Corollary 13.6(c) , with Corollary 9.9 .

parent dependencies: 13.4, 13.6, 13.7, 13.8, 9.9, A.2, A.7, B, C.1

parent contract: Theorem D. Theorem D (Module-SIS; module lattices of rank two) . Assume (Sampler) , and let Φ ∞ = ( √ r + 7) ( ln (16 r )) 1 / 2 /π for integers r ≥ 1 . There are quantum algorithms that r compute the following, with zero error within 2 C log 2 m ∗ β C steps, for m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ , where k = 2 in (b) . (a) For integers 1 ≤ d < k and q ≥ 2 and A ∈ R d × k q : a vector y ̸ = 0 in R k with Ay = 0 modulo q , ∥ y ∥≤ Φ kn q d/k and ∥ y ∥ ∞ ≤ Φ ∞ kn q d/k . 87 (b) For a module lattice M over R of rank two: the unique saturated rank-one submodule L with nd ( L ) < nd ( M ) , if there is such a submodule, and otherwise a certificate that M is semistable, that is, that nd( L ′ ) ≥ nd( M ) for all saturated rank-one submodules L ′ of M . In (a) the matrix A is arbitrary; by Minkowski’s first theorem there is a vector y ̸ = 0 in √ R k with Ay = 0 modulo q and ∥ y ∥≤ kn q d/k . The trivial solutions, q times a vector of the standard basis of R k , have both norms equal to q ; this exceeds the first bound of (a) if q 1 − d/k > Φ kn , and the second if q 1 − d/k > Φ ∞ kn . A reduction from Module-SIS over R to Mod-GIVP (Definition 13.4 ) is given in [ LS15 , Section 5]. An NTRU lattice M (Definition 13.7 ) has nd ( M ) = √ q ; therefore the algorithm of (b) computes the saturated rank-one submodule L that contains the secret key, a short vector ( f, g ) ̸ = 0 of M , if nd( L ) < √ q (Corollary 13.8 ).

parent proof:

Proof of Theorem D (a) . Step 1: the lattice. The vectors y ∈ R k with Ay = 0 modulo q form a module lattice M of rank k that contains qR k and has index at most q dn in R k ; hence nd 1 ( M ) ≤ nd ( M ) ≤ q d/k . A Z -basis of M , the kernel of the map y ↦ Ay from R k to R d q , can be obtained by the computation of a Hermite normal form. The canonical filtration of M is computed by the algorithm of Corollary 9.9 , executed at most twice, until its output is not ‘failure’; if both outputs are ‘failure’, so is the output of the algorithm. Let X be the first nonzero term of this filtration. It is semistable; hence we may put λ = η det ( X ) = nd( X ) = nd 1 ( M ) ≤ q d/k . The module lattices M and X , of determinant at most q dn , are given by poly ( β ) bits (Lemma C.1(a) , (c) ); and λ ≥ 1, as X ⊆ R k is an integral lattice. Step 2: the width and the bounds. Let r = kn , ε = 2 − 4 , so that (14 ln (2 /ε )) 1 / 2 ≤ 6 . 97, and x = ln (16 r ). As k ≥ 2, x ≥ ln 32, and therefore 1 + (2 x ) 1 / 2 < 2 x 1 / 2 . Compute numbers ς, τ, τ ′ > 0 with rational squares such that ( √ r + 6 . 97) λ ≤ (2 π ) 1 / 2 ς ≤ ( √ r + 7) λ, ( √ r + 3 . 17) ς ≤ (2 π ) 1 / 2 τ, τ ≤ Φ r λ, ( 1 + (2 x ) 1 / 2 ) ς ≤ (2 π ) 1 / 2 τ ′ , τ ′ ≤ Φ ∞ r λ. Such numbers exist, because ( √ r + 3 . 17)( √ r + 7) < 2 π Φ r and ( 1 + (2 x ) 1 / 2 ) ( √ r + 7) < 2 x 1 / 2 ( √ r + 7) = 2 π Φ ∞ r . In these two inequalities, and in √ r + 6 . 97 < √ r + 7, the right-hand side is at least 1 + 1 / poly ( r ) times the left-hand side, and 1 ≤ λ ≤ q ; hence ς 2 , τ 2 and τ ′ 2 can be chosen with poly ( β ) bits and computed in polynomial time. Moreover ς ≥ ς ε ( rk X ) λ , as Theorem B(d) requires for X . Step 3: the algorithm. Draw up to 12 samples by the algorithm of Theorem B(d) , for X , ς , ε and the center 0; return the first y ̸ = 0 with ∥ y ∥≤ τ and ∥ y ∥ ∞ ≤ τ ′ , and ‘failure’ if there is none. Step 4: the probability of failure. Let y ∼D X,ς . • By Lemma A.2(b) , ∥ y ∥ > τ with probability at most e − 5 . • The square of a given coefficient of y is ⟨ y, By ⟩ for a symmetric operator B ≥ 0 on X R with Tr B = ∥ B ∥≤ 1. If B = 0, the coefficient is 0; otherwise, by the same lemma, it exceeds τ ′ in absolute value with probability at most e − x = 1 / (16 r ). As y has r 1 coefficients, ∥ y ∥ ∞ > τ ′ with probability at most 16 . 88 • As λ 1 ( X ∗ ) ≥ 1 /λ , the event y = 0 has probability at most 3 4 (Lemma A.7 ). Hence a sample satisfies the conditions of Step 3 with probability at least 1 − 3 4 − e − 5 − 1 16 − 2 − 4 > 0 . 11, and 0 . 89 12 < 1 4 . In Step 1 both outputs are ‘failure’ with probability at most 1 4 ; therefore ‘failure’ has probability at most 1 4 + 1 4 . The bound for the number of steps in Theorem B(d) , with k ∗ ≤ k + 1 ≤ 2 k , is of the asserted form.

Proof of Theorem D (b) . This is Corollary 13.6(c) , with Corollary 9.9 . The uniqueness of L in Corollary 13.6(b) , and the inclusions in L stated there, are [ FPMS22 , Lemma 2.8]. In the terminology of [ FPMS22 , Section 2.4] the gap of M is γ ( M ) = nd ( M ) / min L ′ nd ( L ′ ), where L ′ ranges over the saturated rank-one submodules of M , and L is the densest rank-one submodule of M . The problem γ -wc-uSVP mod [ FPMS22 , Definition 2.14] is defined over all number fields, and its instances have gap at least γ ; therefore the algorithm of Theorem D(b) solves it over K for every γ > 1, and certifies that γ ( M ) ≤ 1 if this holds. The computation of a rank-one submodule whose normalized determinant is within a given factor of the least one is the dense ideal problem [ MSD20 , Definition 2.7] (compare the densest-ideal oracle in [ DEdP25 , Section 1.3]); for semistable M the algorithm does not compute a densest rank-one submodule.

### 13.5 (changed in this step)

title: Proposition 13.5

statement: Proposition 13.5 (Noise rates in the reduction of [ LS15 ]) . Let f ( n ) = ω ( √ log n ) , α ∈ (0 , 1) √ √ with αq > 2 d · f ( n ) , N = dn ≥ 9 , γ = 8 Nd f ( n ) /α , and ε = N − ω (1) with ε ≤ 1 2 . √ (a) If α ≤ f ( n ) / √ n , then γ ≥ 8 N ≥ 3 2 Φ N , and, under (Sampler) , the algorithm of Theorem B (b) solves Mod-GIVP η ε γ over K . 86 (b) If α > f ( n ) / √ n , the spherical Gaussian distribution of width α , which belongs to Ψ ≤ α , is within negligible statistical distance of the uniform distribution on K R /R ∨ . In particular, no algorithm solves M-SLWE q, Ψ ≤ α from poly ( n ) samples with non-negligible probability. √ √ √

uses: 11.4, B

Proof. (a) As f(n)/α ≥ √n and √(8Nd)·√n = √8·N, we have γ ≥ √8·N. As N ≥ 9, √N + 7 ≤ 3.44√N, and hence (3/2)Φ_N = (3/(4π))(√N + 7)² ≤ √8·N. By Theorem B(b) and Corollary 11.4(c), ∥y_j∥ ≤ Φ_N nd_N(M) ≤ (3/2)Φ_N η_{1/2}(M) ≤ (3/2)Φ_N η_ε(M). The norm induced by the canonical embedding is √n times the Euclidean norm of the vector of coefficients; hence these inequalities hold for both norms.

(b) In the canonical embedding R is √n times a rotation of Z^n, and R^∨ = (1/n)R. Thus, by [MR07, Lemma 3.3], η_{ε′}(R^∨) = n^{−1/2} η_{ε′}(Z^n) ≤ (ln(2n(1 + 1/ε′))/(πn))^{1/2}. For ε′ = 4n exp(−πf(n)²), which is negligible because f(n)²/ln n → ∞, this is at most f(n)/√n if ε′ ≤ 1, hence for all large n. Reduced modulo R^∨, a spherical continuous Gaussian distribution of width at least η_{ε′}(R^∨) is within statistical distance ε′/2 of the uniform distribution on K_R/R^∨ [MR07, Lemma 4.1]. Hence the joint distribution of poly(n) samples is within negligible statistical distance of one that does not depend on the secret, and there are q^N secrets, where q > αq ≥ 2 for large n.

parent dependencies: 3.3, 4.1, C, 11.4, B

parent contract: Proposition 13.5. Proposition 13.5 (Noise rates in the reduction of [ LS15 ]) . Let f ( n ) = ω ( √ log n ) , α ∈ (0 , 1) √ √ with αq > 2 d · f ( n ) , N = dn ≥ 9 , γ = 8 Nd f ( n ) /α , and ε = N − ω (1) with ε ≤ 1 2 . √ (a) If α ≤ f ( n ) / √ n , then γ ≥ 8 N ≥ 3 2 Φ N , and, under (Sampler) , the algorithm of Theorem B (b) solves Mod-GIVP η ε γ over K . 86 (b) If α > f ( n ) / √ n , the spherical Gaussian distribution of width α , which belongs to Ψ ≤ α , is within negligible statistical distance of the uniform distribution on K R /R ∨ . In particular, no algorithm solves M-SLWE q, Ψ ≤ α from poly ( n ) samples with non-negligible probability. √ √ √

parent proof:

Proof. (a) As f ( n ) /α ≥ √ n and 8 Nd √ n = 8 N , we have γ ≥ 8 N . As N ≥ 9, √ √ N + 7 ≤ 3 . 44 N , and hence √ √ 3 3 N + 7) 2 ≤ 8 N. 2 Φ N = 4 π ( 3 By Theorem B(b) and Corollary 11.4(c) , ∥ y j ∥≤ Φ N nd N ( M ) ≤ 2 Φ N η 1 / 2 ( M ) ≤ 3 2 Φ N η ε ( M ). The norm induced by the canonical embedding is √ n times the Euclidean norm of the vector of coefficients; hence these inequalities hold for both norms. (b) In the canonical embedding R is √ n times a rotation of Z n , and R ∨ = 1 n R . Thus, by [ MR07 , Lemma 3.3], ( ln(2 n (1 + 1 /ε ′ )) / ( πn ) ) 1 / 2 . η ε ′ ( R ∨ ) = n − 1 / 2 η ε ′ ( Z n ) ≤ For ε ′ = 4 n exp ( − πf ( n ) 2 ), which is negligible because f ( n ) 2 / ln n →∞ , this is at most f ( n ) / √ n if ε ′ ≤ 1, hence for all large n . Reduced modulo R ∨ , a spherical continuous Gaussian distribution of width at least η ε ′ ( R ∨ ) is within statistical distance 1 2 ε ′ of the uniform distribution on K R /R ∨ [ MR07 , Lemma 4.1]. Hence the joint distribution of poly ( n ) samples is within negligible statistical distance of one that does not depend on the secret, and there are q N secrets, where q > αq ≥ 2 for large n . Hence, under (Sampler) , for power-of-two cyclotomic fields and for ranks d ≤ log O (1) n , the worst-case problem that [ LS15 ] reduces to M-SLWE has at most quasi-polynomial quantum complexity for every noise rate α ≤ f ( n ) / √ n in the canonical embedding; for larger noise rates see Proposition 13.5(b) , which for Ring-LWE is an observation of [ LPR13a , Section 3.1]. As the reduction is from Mod-GIVP to M-SLWE, Proposition 13.5(a) gives no algorithm for M-SLWE. The search problem that is solved in Theorem C differs from M-SLWE: the number of samples is given, and the elliptical distributions in Ψ ≤ α are not treated (Section 9.6 ). For Gaussian errors and σ s = σ e the ratios α e that satisfy ( Small ratio ) correspond to noise rates α < (2 π ) 1 / 2 /n (Remark 12.12 ), a smaller range than α ≤ f ( n ) / √ n .

### 42.6 (changed in this step)

title: Corollary 42.6

statement: Corollary 42.6 (Isometries of Construction A lattices of codes with trivial hull) . There are an absolute constant C and a quantum algorithm with the following properties. Let L be a lattice isometric to C + q Z m for an integer q ≥ 2 and a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0 . Given q , Gram matrices of L and of a lattice L ′ of rank m , and a number 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , the algorithm returns, in at most T m ( m, β ) + 2 (log 2 m ) C β C steps and in quantum space at most T 1 ( m, β ) , an isometry L → L ′ or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if L and L ′ are not isometric.

uses: 31.1

Proof. Step 1: reduction to rotations of Z m (for prime q see [ DG23 , Lemma 9], for all q [ NTM25 , Lemmas 4.3 and 4.7]). Let L 0 = C + q Z m . A vector y lies in L ♯ 0 if and only if qy ∈ Z m and the class of qy lies in C ⊥ ; so qL ♯ 0 = C ⊥ + q Z m , and L 0 ∩ qL ♯ 0 = q Z m . As det ( L 0 ) = q m / | C | and det ( L ♯ 0 ) = 1 / | C ⊥ | have product 1, we have | C | | C ⊥ | = q m ; so ( Z /q ) m = C ⊕ C ⊥ . Let Y = 1 q ( L ∩ qL ♯ ), where L ∩ qL ♯ is the q -hull of L [ DG23 , Definition 12]. It follows that Y is a rotation of Z m with qY ⊆ L ⊆ Y , and that Y/qY is the direct sum of L/qY and qL ♯ /qY , which are orthogonal with respect to the induced form with values in Z /q . Step 2: signed permutations. Compute Y , and an orthonormal basis ( u i ) of Y by the algorithm of Theorem 31.1 , with ε/ 2. Let P ∈ ( Z /q ) m × m be the matrix, in this basis, of the projection of Y/qY onto L/qY along qL ♯ /qY (for codes over a field and permutations see [ BOST19 , Proposition 3 and Theorem 5], for free codes over Z /q and permutations [ NTM25 , Lemma 4.6]); it is symmetric, as the two summands are orthogonal. Compute Y ′ and ( u ′ i ) for L ′ likewise, and return ‘none’ if one of the two bases that the algorithm of Theorem 31.1 returns is not orthonormal, or if L ′ + qL ′ ♯ ̸ = Y ′ ; otherwise Y ′ /qY ′ is the direct sum of L ′ /qY ′ and qL ′ ♯ /qY ′ , as qY ′ = L ′ ∩ qL ′ ♯ , and P ′ is computed in the same way as P . An isometry L → L ′ maps L ♯ onto L ′ ♯ , hence Y onto Y ′ , and the two summands of Y/qY onto those of Y ′ /qY ′ . Hence its matrix S in the orthonormal bases is a signed permutation matrix with SPS T = P ′ . Conversely, every such S maps the image of P onto that of P ′ , and so L onto L ′ . Step 3: reduction to string isomorphism. Let I = { 1 , . . . , m } × {± 1 } , and let c P be the string on I × I , that is, the map I × I → ( Z /q ) ∪{∗} , with c P (( i, a ) , ( j, a ′ )) = aa ′ P ij , except that c P (( i, a ) , ( i, − a )) = ∗ , where ∗ is a symbol that is not in Z /q . For the signed permutation matrix S of the map u i ↦ a i u ′ σ ( i ) , where σ is a permutation of { 1 , . . . , m } and a i ∈{± 1 } , let ˆ S ( i, a ) = ( σ ( i ) , a i a ); the ˆ S are the permutations of I that permute the pairs { ( i, 1) , ( i, − 1) } . As ( SPS T ) σ ( i ) σ ( j ) = a i a j P ij , we have SPS T = P ′ if and only if c P ′ ◦ ( ˆ S × ˆ S ) = c P ; and every permutation ˆ σ of I with c P ′ ◦ ( ˆ σ × ˆ σ ) = c P permutes these pairs, because both strings take the value ∗ exactly at the elements (( i, a ) , ( i, − a )). Hence the isometries L → L ′ correspond to the isomorphisms of the strings c P and c P ′ on I × I under the action of the symmetric group of I . In time at most 2 (log 2 m ) C β C one can find 245 one of them or decide that there is none [ Bab16 , Theorem 1.1.1, Definition 3.1.2], [ HBD17 , Theorem 1.1, proof of Proposition 5.8].

parent dependencies: 1.1, 3.1, 31.1, 4.3, 4.6, A, 4.7

parent contract: Corollary 42.6. Corollary 42.6 (Isometries of Construction A lattices of codes with trivial hull) . (a) There are an absolute constant C and a quantum algorithm with the following properties. Let L be a lattice isometric to C + q Z m for an integer q ≥ 2 and a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0 . Given q , Gram matrices of L and of a lattice L ′ of rank m , and a number 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , the algorithm returns, in at most T m ( m, β ) + 2 (log 2 m ) C β C steps and in quantum space at most T 1 ( m, β ) , an isometry L → L ′ or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if L and L ′ are not isometric. (b) Let m ≥ 2 be even, p ≥ max ( m, 71) a prime, and C uniformly distributed among the subspaces of dimension m/ 2 of F m p . With probability at least 1 − 3 /p − 2 1 − m we have C ∩ C ⊥ = 0 and gap( C + p Z m ) < 4 . For odd primes q the isomorphism problem for the lattices in part (a) is reduced to that for Z m and to graph isomorphism in [ DG23 , Section 5], where lattices as in part (b) serve as a counterexample to [ DvW22 , Conjecture 7.1] (which is revised in [ DG23 , Section 6.1], with the hull-gap in place of the gap); for odd prime powers q , and for free codes if 4 ∤ q , see [ NTM25 , Section 4].

parent proof:

Proof. (a) Step 1: reduction to rotations of Z m (for prime q see [ DG23 , Lemma 9], for all q [ NTM25 , Lemmas 4.3 and 4.7]). Let L 0 = C + q Z m . A vector y lies in L ♯ 0 if and only if qy ∈ Z m and the class of qy lies in C ⊥ ; so qL ♯ 0 = C ⊥ + q Z m , and L 0 ∩ qL ♯ 0 = q Z m . As det ( L 0 ) = q m / | C | and det ( L ♯ 0 ) = 1 / | C ⊥ | have product 1, we have | C | | C ⊥ | = q m ; so ( Z /q ) m = C ⊕ C ⊥ . Let Y = 1 q ( L ∩ qL ♯ ), where L ∩ qL ♯ is the q -hull of L [ DG23 , Definition 12]. It follows that Y is a rotation of Z m with qY ⊆ L ⊆ Y , and that Y/qY is the direct sum of L/qY and qL ♯ /qY , which are orthogonal with respect to the induced form with values in Z /q . Step 2: signed permutations. Compute Y , and an orthonormal basis ( u i ) of Y by the algorithm of Theorem 31.1 , with ε/ 2. Let P ∈ ( Z /q ) m × m be the matrix, in this basis, of the projection of Y/qY onto L/qY along qL ♯ /qY (for codes over a field and permutations see [ BOST19 , Proposition 3 and Theorem 5], for free codes over Z /q and permutations [ NTM25 , Lemma 4.6]); it is symmetric, as the two summands are orthogonal. Compute Y ′ and ( u ′ i ) for L ′ likewise, and return ‘none’ if one of the two bases that the algorithm of Theorem 31.1 returns is not orthonormal, or if L ′ + qL ′ ♯ ̸ = Y ′ ; otherwise Y ′ /qY ′ is the direct sum of L ′ /qY ′ and qL ′ ♯ /qY ′ , as qY ′ = L ′ ∩ qL ′ ♯ , and P ′ is computed in the same way as P . An isometry L → L ′ maps L ♯ onto L ′ ♯ , hence Y onto Y ′ , and the two summands of Y/qY onto those of Y ′ /qY ′ . Hence its matrix S in the orthonormal bases is a signed permutation matrix with SPS T = P ′ . Conversely, every such S maps the image of P onto that of P ′ , and so L onto L ′ . Step 3: reduction to string isomorphism. Let I = { 1 , . . . , m } × {± 1 } , and let c P be the string on I × I , that is, the map I × I → ( Z /q ) ∪{∗} , with c P (( i, a ) , ( j, a ′ )) = aa ′ P ij , except that c P (( i, a ) , ( i, − a )) = ∗ , where ∗ is a symbol that is not in Z /q . For the signed permutation matrix S of the map u i ↦ a i u ′ σ ( i ) , where σ is a permutation of { 1 , . . . , m } and a i ∈{± 1 } , let ˆ S ( i, a ) = ( σ ( i ) , a i a ); the ˆ S are the permutations of I that permute the pairs { ( i, 1) , ( i, − 1) } . As ( SPS T ) σ ( i ) σ ( j ) = a i a j P ij , we have SPS T = P ′ if and only if c P ′ ◦ ( ˆ S × ˆ S ) = c P ; and every permutation ˆ σ of I with c P ′ ◦ ( ˆ σ × ˆ σ ) = c P permutes these pairs, because both strings take the value ∗ exactly at the elements (( i, a ) , ( i, − a )). Hence the isometries L → L ′ correspond to the isomorphisms of the strings c P and c P ′ on I × I under the action of the symmetric group of I . In time at most 2 (log 2 m ) C β C one can find 245 one of them or decide that there is none [ Bab16 , Theorem 1.1.1, Definition 3.1.2], [ HBD17 , Theorem 1.1, proof of Proposition 5.8]. (b) Step 1: the hull (compare [ DG23 , Section 5.1], where the statement that the hull of a random code is trivial with high probability is attributed to Sendrier). A vector x ̸ = 0 i x 2 i = 0 and x ∈ C ⊆ x ⊥ . The equation has at most 2 p m − 1 solutions, in C ∩ C ⊥ satisfies P and the nonzero solutions lie in at most 2 p m − 1 / ( p − 1) one-dimensional subspaces of F m p . For a solution x ̸ = 0 we have x ∈ C with probability ( p m/ 2 − 1) / ( p m − 1); conditionally on this, C / F p x , a uniformly distributed subspace of dimension m/ 2 − 1 of F m p / F p x , lies in the hyperplane x ⊥ / F p x with probability ( p m/ 2 − 1) / ( p m − 1 − 1). The product of these two numbers is less than 1 / ( p m − 1 − 1). Hence C ∩ C ⊥ ̸ = 0 with probability at most 2 p m − 1 / ( ( p − 1)( p m − 1 − 1) ) ≤ 2 p/ ( p − 1) 2 ≤ 3 /p . Step 2: the gap. Let L = C + p Z m , let v m be the volume of the unit ball, and r 0 = gh ( L ) = √ p v − 1 /m m . As v m ≤ (2 π e /m ) m/ 2 and p ≥ 8 π e, we have r 0 ≥ 2 √ m ; as a ball of radius 1 √ m 2 √ pm < 4 p . The unit cubes centered at the points contains a unit cube, we have r 0 ≤ 1 2 x ∈ Z m with ∥ x ∥≤ r 0 / 4 have disjoint interiors and lie in a ball of radius r 0 / 4+ 1 √ m ≤ r 0 / 2; 2 so there are at most v m ( r 0 / 2) m = 2 − m p m/ 2 such x . If such an x is not 0, then x / ∈ p Z m , as ∥ x ∥ < p , and the class of x lies in C with probability ( p m/ 2 − 1) / ( p m − 1) ≤ p − m/ 2 . Hence λ 1 ( L ) > r 0 / 4, except with probability at most 2 − m . The same holds for pL ♯ = C ⊥ + p Z m , as C ⊥ has the same distribution as C ; and scaling does not change gh /λ 1 . 246

### 31.7 (consumer of a changed or retired supplier)

title: Theorem 31.7

statement: Theorem 31.7 (The group P ( X ♯ , X ); Barnes–Wall lattices) . Let X be an integral lattice of rank n ≥ 2 , let 0 < ε ≤ 1 2 , and let the inputs below have at most β bits, where β ≥ 2 . 194 (a) The group P ( X ♯ , X ) is a normal 2 -subgroup of O( X ) , and φ P ( X ♯ , X ) φ − 1 = P ( X ′ ♯ , X ′ ) for every isometry φ : X → X ′ . There is a quantum algorithm that, given ε and a Gram matrix of X , computes, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , elements of P ( X ♯ , X ) , which generate it with probability at least 1 − ε . (b) Suppose that the elements of P ( X ♯ , X ) span End X Q . There is a quantum algorithm that, given Gram matrices of X and of a lattice X ′ , and ε , returns, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , isometries X → X ′ . With probability at least 1 − ε these are all the isometries. (c) The hypothesis of (b) is satisfied by the Barnes–Wall lattices X (Definition 41.4 ) of rank n = 4 j ≥ 4 over Z , scaled so that the discriminant group X ♯ /X is isomorphic to F n/ 2 . 2 The lattices X in (c) are 2-modular, that is, isometric to X ♯ with twice the form (see the proof of Theorem 31.7 ); the Barnes–Wall lattices of rank 2 · 4 j over Z , such as E 8 , are unimodular in a suitable scaling (Lemma 41.5(b) and (c) ). For the lattices X in (c) other scalings reduce to the given one: if G is a rational Gram matrix of X with respect to a positive multiple of its form, then G and the Gram matrix of the lattice X ′ in (b) are multiplied by the number a > 0 with a n det G = 2 n/ 2 , which is rational because aG has integer entries. The following results are proved in Sections 39 , 40 and 42 ; the inputs Further results. have at most β bits, where β ≥ 2, and contain a number 0 < ε ≤ 1 2 . • Let A be a connected CM-order, and Λ an A -lattice of rank m over Z that is A - linearly isometric to the orthogonal sum A u of u copies of the standard A -lattice (Section 39.4 ). An A -linear isometry Λ → A u can be computed in at most T u ( m, β ) steps, with probability at least 1 − ε (Corollary 39.8 and Remark 39.9 ). For u = 1 it can be computed in classical polynomial time [ LS19 , Theorem 1.5]. For A = Z [ ζ ] this is the problem of Theorem 31.5 for Λ ′ = A u , except that an isometry is assumed to exist and only one is computed; neither statement is a special case of the other. The algorithm of Theorem 31.5 obtains all Z [ ζ ]-linear isometries, for arbitrary Λ and Λ ′ , from isometries of Λ ⊥ Λ ′ that interchange Λ and Λ ′ , and its bound contains the factor 2 u ( u +1) / 2 . That of Corollary 39.8 decomposes Λ, by means of the A -linear changes of sign, into u pairwise orthogonal submodules that are isomorphic to the standard A -lattice, and applies [ LS19 , Theorem 1.5] to each of them. • Theorem 31.5 is a special case of Theorem 40.3 , which concerns integral lattices Λ with an endomorphism π such that 2Λ ⊆ π Λ and π e Λ ⊆ 2Λ for some e ≥ 1. • Let G 1 = U T G 2 U with symmetric positive definite matrices G 1 , G 2 ∈ Z m × m and U ∈ GL m ( Z ), and let c ≥ 3 be an integer. The graph of U is an orthogonal summand of an integral lattice that is determined by G 1 , G 2 , c and the residue of U modulo c (Proposition 42.1 and Remark 42.2 ). • For a symmetric positive definite matrix G ∈ Z m × m , a matrix U as in Theorem 31.1 can be computed in quantum space at most β C ; the exponent in the bound for the number of steps depends on the Gram–Schmidt norm of the standard basis of Z m with respect to the inner product x T Gy (Corollary 42.4 ). 195 • For lattices L that are isometric to the Construction A lattice C + q Z m of a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0, where q is given, an isometry of L onto a given lattice, if there is one, can be computed in at most T m ( m, β )+2 (log 2 m ) C β C steps, with probability at least 1 − ε (Corollary 42.6 ). The reduction of this problem to the isomorphism problems for Z m and for graphs, the hull attack, is due to Ducas and Gibbons [ DG23 , Section 5] for odd primes q , and to Nishimura, Takashima and Miezaki [ NTM25 , Theorems 4.2 and 4.14, Corollary 4.10] for odd prime powers q and, for free codes, for all q that are not divisible by 4. Sections 32 to 35 contain the algorithm for stabilizers in finite 2-groups, Organization. the class states of pairs, their preparation, and the groups in which they hide the images of the groups O( L ; q ). The theorems above are proved in the following sections: Theorem 31.4 Section 36 Theorem 31.2(a) Section 37 Theorem 31.2(b) , Theorem 31.1 Section 39 Theorem 31.5 Section 40 Theorem 31.7 Section 41 The main statements depend on each other as follows; in those marked with an asterisk, and in parts (b) to (d) of Theorem 38.3 , the input contains full-rank sets. • Theorems 32.16 and 34.3 and Proposition 35.3 yield Theorem 36.3 ∗ , on generators of O( L ; q 0 ) for an admissible chain ( q j ) (Definition 35.2 ); Theorem 31.4 ∗ is obtained for the chain of powers of q . Theorems 36.3 and 37.13 yield Theorem 37.14 ∗ , on the groups O( L ; 2 r ). • Theorem 37.14 and Corollary 36.5 yield Theorem 31.2(a) ∗ and, with the proofs of Proposition 27.1 and Corollary 27.2 , Proposition 38.1 ∗ on list decoding. With the proof of Proposition 7.3 , Proposition 38.1 yields Proposition 38.2(a) ∗ on Gaussian sampling; with the proof of Proposition 7.5 , the latter yields Proposition 38.2(b) on short dual vectors, in which no full-rank set is given. With the proofs of Sections 28 and 30 , these statements yield Theorems 38.3 and 38.5 and Corollary 38.4 . • Proposition 38.2(b) yields Proposition 39.3 ; Proposition 39.3 and Theorem 37.14 yield Theorem 31.2(b) , hence Theorem 31.1 , which is used in the proof of Corollary 42.6 . • Theorem 36.3 yields Theorem 39.6 ∗ ; Proposition 39.3 and Theorem 39.6 yield Corol- lary 39.8 and Theorem 40.3 , hence Theorem 31.5 . Thus Theorem 31.5 is derived from Theorem 36.3 , for the admissible chain of Lemma 40.2 , and not from Theorem 31.4 . • Proposition 38.2(b) and Theorem 31.4 yield Theorem 41.3 , hence Theorem 31.7 .

uses: 1.5, 27.1, 27.2, 31.1, 31.2, 31.4, 31.5, 32.16, 35.2, 35.3, 36.3, 36.5, 37.14, 38.1, 38.2, 38.3, 38.4, 39.3, 39.6, 39.8, 4.10, 4.2, 40.2, 40.3, 41.2, 41.3, 41.4, 41.5, 41.6, 42.1, 42.4, 42.6, 7.3, 7.5, A, 34.3, 37.13, 38.5

Proof of Theorem 31.7 . Isometries X → X ′ map X ♯ onto X ′ ♯ ; with Proposition 41.2(a) this gives the first two assertions of (a) . The rest of (a) , and (b) , follow from Theorem 41.3 for L = X ♯ and L ′ = X ′ ♯ ; if X ′ is not integral or not of rank n , there is no isometry. For L l , where l = 2 j , part (c) follows from Corollary 41.6 , as the lattice X of that corollary satisfies X ♯ /X ∼ = F n/ 2 2 by Lemma 41.5(a) and (c) ; the order of the discriminant group X ♯ /X determines the scaling. The case of L ′ l reduces to that of L l : the map 1 2 (1+ J ) is an isometry of X onto the lattice L ′ l with twice the form of X , as J T = − J and J 2 = − 1.

### 12.10 (changed in this step)

title: Corollary 12.10

statement: Corollary 12.10 (Ratios σ/q ) . In the situation of Theorem C let σ s = σ e and m = ( c ′ − 1) d , where c ′ ≥ 2 is an integer with θ q t c ′ 0 ≤ q 1 / 2 , and let a > 0 be a real number. (a) Condition ( Large modulus ) holds, and ( Small ratio ) is √ α e ≤ q − 1 /c ′ / (2 η γ 0 c ′ dn ) . 75 (b) If q ≤ n a , then c ′ ≤ 1 6 a ln n . (c) If q ≤ n a , the condition in (a) holds in each of the following three cases: • c ′ = 2 , that is, m = d , and α e ≤ (8 γ 2 0 dnq ) − 1 / 2 ; • c ′ = ⌈ a/ε ⌉ + 1 for an ε > 0 , α e ≤ n − 1 / 2 − ε and 4 γ 2 0 c ′ d ≤ n 2 ε 2 / ( a + ε ) ; • c ′ is the largest integer with θ q t c ′ ( γ 0 θ q t 3 0 ≤ q 1 / 2 , and α e ≤ n − 1 / 2 / 0 ( ad ln n ) 1 / 2 ) . 1

uses: 12.5, 12.8, C

Proof. (a) Here ω = σ_e/σ_s = 1 (Definition 12.8) and k = c′d; so q^{−d/k} = q^{−1/c′}, √(kn) = √(c′dn), and dm/k = d(c′ − 1)/c′ ≥ d/2. Hence q^{dm/k} ≥ q^{d/2} ≥ θ_q^d t_0^{c′d} ≥ θ_q t_0^k, which is (Large modulus).

(b) As 1 < q ≤ n^a, we have n ≥ 2, and so t_0 = 10(ln n + 2) > 26 > e³. Hence e^{6c′} ≤ t_0^{2c′} ≤ q ≤ n^a, that is, c′ ≤ (1/6) a ln n.

(c) As 2η ≤ 2, it suffices to consider η = 1; the case c′ = 2 is clear, as (8γ_0² dnq)^{−1/2} = q^{−1/2}/(2γ_0√(2dn)). • For c′ = ⌈a/ε⌉ + 1 we have q^{−1/c′} ≥ n^{−a/c′}, and ε − a/c′ ≥ ε − aε/(a + ε) = ε²/(a + ε). Thus n^{−1/2−ε} ≤ n^{−a/c′}/(2γ_0√(c′dn)) if 2γ_0√(c′d) ≤ n^{ε²/(a+ε)}. • For the largest c′ we have q^{1/2} < θ_q t_0^{c′+1}; so q^{1/c′} < θ_q^{2/c′} t_0^{2+2/c′} ≤ θ_q t_0³. With the bound for c′ in (b), 2γ_0 q^{1/c′} √(c′dn) ≤ 2 · 6^{−1/2} γ_0 θ_q t_0³ (ad ln n)^{1/2} n^{1/2}, and 2 · 6^{−1/2} < 1.

parent dependencies: 9.1, C

parent contract: Corollary 12.10. Corollary 12.10 (Ratios σ/q ) . In the situation of Theorem C let σ s = σ e and m = ( c ′ − 1) d , where c ′ ≥ 2 is an integer with θ q t c ′ 0 ≤ q 1 / 2 , and let a > 0 be a real number. (a) Condition ( Large modulus ) holds, and ( Small ratio ) is √ α e ≤ q − 1 /c ′ / (2 η γ 0 c ′ dn ) . 75 (b) If q ≤ n a , then c ′ ≤ 1 6 a ln n . (c) If q ≤ n a , the condition in (a) holds in each of the following three cases: • c ′ = 2 , that is, m = d , and α e ≤ (8 γ 2 0 dnq ) − 1 / 2 ; • c ′ = ⌈ a/ε ⌉ + 1 for an ε > 0 , α e ≤ n − 1 / 2 − ε and 4 γ 2 0 c ′ d ≤ n 2 ε 2 / ( a + ε ) ; • c ′ is the largest integer with θ q t c ′ ( γ 0 θ q t 3 0 ≤ q 1 / 2 , and α e ≤ n − 1 / 2 / 0 ( ad ln n ) 1 / 2 ) . 1

parent proof:

Proof. (a) Here k = c ′ d ; so q − d/k = q − 1 /c ′ and dm/k = d ( c ′ − 1) /c ′ ≥ Hence 2 d . q dm/k ≥ q d/ 2 ≥ θ d 0 ≥ θ q t k q t c ′ d 0 , which is ( Large modulus ). (b) As 1 < q ≤ n a , we have n ≥ 2, and so t 0 > 26 > e 3 . Hence e 6 c ′ ≤ t 2 c ′ 0 ≤ q ≤ n a , that is, c ′ ≤ 1 6 a ln n . (c) As 2 η ≤ 2, it suffices to consider η = 1; the case c ′ = 2 is clear. • For c ′ = ⌈ a/ε ⌉ + 1 we have q − 1 /c ′ ≥ n − a/c ′ , and ε − a/c ′ ≥ ε − aε/ ( a + ε ) = ε 2 / ( a + ε ). √ √ Thus n − 1 / 2 − ε ≤ n − a/c ′ / (2 γ 0 c ′ dn ) if 2 γ 0 c ′ d ≤ n ε 2 / ( a + ε ) . ; so q 1 /c ′ < θ 2 /c ′ q t 2+2 /c ′ • For the largest c ′ we have q 1 / 2 < θ q t c ′ +1 0 0 ≤ θ q t 3 0 . With the bound for c ′ in (b) , 2 γ 0 q 1 /c ′ √ c ′ dn ≤ 2 · 6 − 1 / 2 γ 0 θ q t 3 0 ( ad ln n ) 1 / 2 n 1 / 2 , and 2 · 6 − 1 / 2 < 1. For a prime q we have θ q ≤ 2 (proof of Theorem 9.1 ). The proof of Corollary 12.10 , with 2 in place of θ q and 3 in place of 2 γ 0 , shows that Theorem 9.1 applies to all ratios σ/q ≤ n − 1 / 2 / ( 2450 ( ad ln n ) 1 / 2 ( ln n +2) 3 ) , for primes 4 · 10 4 ( ln n +2) 4 ≤ q ≤ n a and a suitable m ≤ 1 6 ad ln n ; here 6 · 6 − 1 / 2 t 3 0 < 2450 ( ln n +2) 3 . For σ s = σ e = σ and under ( Small ratio ) the bound for the probability in Theorem C(a) is at least min { Pr [( s, e ) ̸ = 0] , exp ( − q 4 / ( kn )) } : if B 0 σ < 1, then p 0 = Pr [( s, e ) ̸ = 0], as the coefficients are integers, and otherwise η 2 kn/B 4 0 ≤ kn σ 4 < q 4 / ( kn ). For the bound in Theorem 9.1 see Section 9.1 .

### 12.13 (changed in this step)

title: Lemma 12.13

statement: Lemma 12.13 (Uniqueness of solutions with bounded coefficients) . Let B s , B e ≥ 0 be be uniform. Except with probability, over A , at integers with 2 B e < q , and let A ∈ R m × d q most ( ) m ) n , (4 B s + 1) d ( 2 B s (4 B e + 1) √ n/q every instance ( A, u ) with u ∈ R m q has at most one solution ( s, e ) in which the coefficients of s have absolute values at most B s and those of e at most B e .

uses: 11.5, 12.1, 12.5

Proof. Let (s, e) ≠ (s′, e′) be two such solutions of an instance (A, u), so that u ≡ As + e ≡ As′ + e′ modulo q (Definition 12.1). Then x = s − s′ and y = e′ − e satisfy Ax ≡ y modulo q, and the coefficients of x and of y have absolute values at most 2B_s and 2B_e, respectively. Moreover x ≠ 0: otherwise y ≡ 0 modulo q, hence y = 0 because 2B_e < q, and (s, e) = (s′, e′). There are ((4B_s + 1)^d (4B_e + 1)^m)^n pairs (x, y) ∈ R^d × R^m with these bounds for the coefficients.

Fix such a pair with x ≠ 0, and let a_x = x_1R + · · · + x_dR + qR, an ideal that divides q. The product of a row of A with x is the image of this row under a homomorphism of R_q^d onto a_x/qR, a group of q^n/Nm(a_x) elements; as the rows of A are independent and uniform, Ax is uniform in (a_x/qR)^m. Hence Ax ≡ y modulo q with probability at most (Nm(a_x)/q^n)^m. The ideal a_x contains Rx_i for an entry x_i ≠ 0, a sublattice of the same rank n; so, with Definition 12.5 and Lemma 11.5(c), Nm(a_x)^{1/n} = nd(a_x) ≤ nd(Rx_i) ≤ ∥x_i∥ ≤ 2B_s√n, and the probability is at most (2B_s√n/q)^{mn}. The assertion follows by the union bound over these pairs.

parent dependencies: 11.5, 12.7, 5.1, C

parent contract: Lemma 12.13. Lemma 12.13 (Uniqueness of solutions with bounded coefficients) . Let B s , B e ≥ 0 be be uniform. Except with probability, over A , at integers with 2 B e < q , and let A ∈ R m × d q most ( ) m ) n , (4 B s + 1) d ( 2 B s (4 B e + 1) √ n/q every instance ( A, u ) with u ∈ R m q has at most one solution ( s, e ) in which the coefficients of s have absolute values at most B s and those of e at most B e .

parent proof:

Proof. Let ( s, e ) ̸ = ( ˜ s, ˜ e ) be two such solutions of an instance ( A, u ). Then ( x, y ) = ( s − ˜ s, ˜ e − e ) lies in Λ A , and the coefficients of x and of y have absolute values at most 2 B s and 2 B e , respectively. Moreover x ̸ = 0: otherwise y ≡ 0 modulo q , hence y = 0 because 2 B e < q , and ( s, e ) = (˜ s, ˜ e ). There are ( (4 B s + 1) d (4 B e + 1) m ) n pairs ( x, y ) ∈ R d × R m with these bounds for the coefficients. For such a pair with x ̸ = 0, the ideal a x of Step 1 of the proof of Proposition 12.7 contains Rx i for an entry x i ̸ = 0; so √ n nd( a x ) ≤ nd( Rx i ) ≤∥ x i ∥≤ 2 B s (Lemma 11.5(c) ). By the same step, ( x, y ) lies in Λ A with probability at most (Nm( a x ) /q n ) m ≤ (2 B s √ n/q ) mn . The assertion follows by the union bound. The argument is standard; for a union bound of the same kind see the proof of [ LS15 , Lemma 5.1]. In the families the pair ( s, e ) of Theorem C is the pair ( s, e ) with t = As + e for the keys of ML-KEM, ( y, e 1 − c ( ˘ u )) for its ciphertexts, with A T in place of A , and ( s 1 , s 2 − t l ) for ML-DSA. Let B s be the bound of the standard for the absolute values of the coefficients of 79 s , and B e the bound for those of the error before rounding plus, for rounded samples, the bound for those of the rounding error. Let ξ = 2 B s (4 B s + 1)(4 B e + 1) √ n/q . • For ML-KEM we have B s ≤ 3, B e = B s for the keys and B e ≤ 2+2 for the ciphertexts ([ Nat24b , Table 2]; in the standard the coefficients of c ( ˘ u ) have absolute values at most 3329 / 2 11 + 1 2 < 3), and q ≥ 13 n ; so ξ ≤ 102 / √ n . • For ML-DSA we have B s ≤ 4 and B e = B s + 2 12 [ Nat24a , Table 1], and q ≥ 32736 n ; so ξ ≤ 69 / √ n . In both cases 2 B e < q , and the bound for the probability in Lemma 12.13 is at most ξ mn , as d ≤ m ; for all sufficiently large n we have ξ ≤ 1 2 , and hence ξ mn ≤ 2 − n . The pair ( s, e ) satisfies the bounds B s and B e for the coefficients, and the members of a list that the algorithm of Theorem C(a) returns are solutions of the instance. Hence, for all sufficiently large n and under ( Small ratio ) , every output of this algorithm other than ‘failure’ is a list in which ( s, e ) is the only member that satisfies these bounds, except with probability at most the sum of 2 − n and the bound in Theorem C(a) or, for rounded samples, (c) .

### 24.9 (changed in this step)

title: Corollary 24.9

statement: Corollary 24.9 (Membership in NP ∩ coNP ) . Let k 0 ≥ 1 , and consider the module lattices of rank at most k 0 over the rings Z [ x ] / ( x n + 1) , with rational inner products, where n ranges over the powers of two (Definition 9.3 ) . The set of those that are semistable is in NP ∩ coNP , 158 and so is the set of triples (Λ , j, λ 2 ) of such a module lattice Λ , semistable or not, an integer 1 ≤ j ≤ rk Z Λ and a rational number λ 2 > 0 with nd j (Λ) ≤ λ (Definition 10.9 ) .

uses: 10.9, 24.8, 9.3, A

Proof. For each of the two sets a witness, for membership and for non-membership alike, consists of the canonical filtration ( Y i ) of Λ and of a string π as in Corollary 24.8 . As the rank k of Λ satisfies k ≤ k 0 , and n ≤ β , the witness has poly ( β ) bits. The verifier executes the algorithm Verify on (Λ , ( Y i ) , π ). If Verify accepts, the chain is the canonical filtration, by Theorem A(b) , and the verifier decides as follows. • Λ is semistable if and only if the chain is 0 ⊊ Λ. • Let P = Y i /Y i − 1 be the quotient with rk Y i − 1 < j ≤ rk Y i . Then nd j (Λ) = nd ( P ); so nd j (Λ) ≤ λ if and only if the rational number (det P ) 2 is at most ( λ 2 ) rk P .

parent dependencies: 1.1, 1.2, 10.9, 24.8, 9.3, A

parent contract: Corollary 24.9. Corollary 24.9 (Membership in NP ∩ coNP ) . Let k 0 ≥ 1 , and consider the module lattices of rank at most k 0 over the rings Z [ x ] / ( x n + 1) , with rational inner products, where n ranges over the powers of two (Definition 9.3 ) . The set of those that are semistable is in NP ∩ coNP , 158 and so is the set of triples (Λ , j, λ 2 ) of such a module lattice Λ , semistable or not, an integer 1 ≤ j ≤ rk Z Λ and a rational number λ 2 > 0 with nd j (Λ) ≤ λ (Definition 10.9 ) .

parent proof:

Proof. For each of the two sets a witness, for membership and for non-membership alike, consists of the canonical filtration ( Y i ) of Λ and of a string π as in Corollary 24.8 . As the rank k of Λ satisfies k ≤ k 0 , and n ≤ β , the witness has poly ( β ) bits. The verifier executes the algorithm Verify on (Λ , ( Y i ) , π ). If Verify accepts, the chain is the canonical filtration, by Theorem A(b) , and the verifier decides as follows. • Λ is semistable if and only if the chain is 0 ⊊ Λ. • Let P = Y i /Y i − 1 be the quotient with rk Y i − 1 < j ≤ rk Y i . Then nd j (Λ) = nd ( P ); so nd j (Λ) ≤ λ if and only if the rational number (det P ) 2 is at most ( λ 2 ) rk P . If a module lattice Λ is not semistable, the first nonzero term Y 1 of its canonical filtration, a saturated submodule with nd ( Y 1 ) < nd (Λ), is a witness for this. For GapCVP and GapSVP compare [ AR05 , Theorem 1.1, Corollary 1.2].

### 25.17 (changed in this step)

title: Corollary 25.17

statement: Corollary 25.17 (Certificates for the canonical polygon) . Let U be a lattice of rank δ ≥ 2 over O N , let W consist of the terms of its canonical filtration, and 0 < η ≤ 1 . For every integer m ≥ 1 with 3 ln 2 N + 5 4 δ 2 ln ( m + δ ) ≤ 2 η m , in particular for every integer m ≥ 3 δ 2 ln(2 δN/η ) /η , there is a certificate that p U ≤ p W + η , with the exponent m .

uses: 10.9, 15.13, 20.2, 25.1

Proof. Step 1: the first condition. Here p_W = p_U, and p_U(m ω_g) = m p_U(g). Hence, by Theorem 25.1(b) for ν = m ω_g and Definition 15.13, it suffices that ln(4N³r³ d(m ω_g)) ≤ 2ηm (0 < g < δ), where r = rk L_{m,g}(U). By (Dimension) of Fact 20.2, r ≤ (m + 1)^{δ²/4} and d(m ω_g) ≤ (m + δ)^{δ²/2}; so the left-hand side is at most 3 ln 2N + (5/4)δ² ln(m + δ).

Step 2: the second condition. Let x = ln(2δN/η) ≥ ln 4. The function 2ηm − (5/4)δ² ln(m + δ) of m increases for m ≥ δ²/η; so it suffices to consider m = 3δ²x/η. As δ ≤ δ/η ≤ (1/2)e^x, we have m + δ ≤ 4δ²x/η ≤ x e^{2x} ≤ e^{3x}. Hence 3 ln 2N + (5/4)δ² ln(m + δ) ≤ 3x + (15/4)δ²x ≤ 6δ²x = 2ηm.

parent dependencies: 14.1, 15.7, 24.1, 24.5, 24.6, 24.8, 25.1, A

parent contract: Corollary 25.17. Corollary 25.17 (Certificates for the canonical polygon) . Let U be a lattice of rank δ ≥ 2 over O N , let W consist of the terms of its canonical filtration, and 0 < η ≤ 1 . For every integer m ≥ 1 with 3 ln 2 N + 5 4 δ 2 ln ( m + δ ) ≤ 2 η m , in particular for every integer m ≥ 3 δ 2 ln(2 δN/η ) /η , there is a certificate that p U ≤ p W + η , with the exponent m .

parent proof:

Proof. Step 1: the first condition. Here p W = p U , and p U ( m ω g ) = m p U ( g ). Hence by Theorem 25.1(b) it suffices that ln ( 4 N 3 r 3 d ( m ω g ) ) ≤ 2 η m (0 < g < δ ) , where r = rk L m,g ( U ). By (Dimension) , r ≤ ( m + 1) δ 2 / 4 and d ( m ω g ) ≤ ( m + δ ) δ 2 / 2 ; so the left-hand side is at most 3 ln 2 N + 5 4 δ 2 ln( m + δ ). 167 Step 2: the second condition. Let x = ln (2 δN/η ) ≥ ln 4. The function 2 η m − 5 4 δ 2 ln ( m + δ ) of m increases for m ≥ δ 2 /η ; so it suffices to consider m = 3 δ 2 x/η . As δ ≤ δ/η ≤ 1 2 e x , we have m + δ ≤ 4 δ 2 x/η ≤ x e 2 x ≤ e 3 x . Hence 3 ln 2 N + 5 4 δ 2 ln( m + δ ) ≤ 3 x + 15 4 δ 2 x ≤ 6 δ 2 x = 2 η m. Corollary 25.17 yields a proof of Corollary 24.8 that does not depend on Theorem 14.1 . Second proof of Corollary 24.8 . Let U , δ and η U be as in Construction 24.6 ; for δ = 1 let π be the empty string. Let δ ≥ 2, and for the lattices U S let W S be the set of terms of 1 the canonical filtration of U S . By Corollary 25.17 for η = 3 4 η U = 4 N there is a certificate that p U S ≤ p W S + 3 4 η U , with the exponent m = ⌈ 12 δ 2 N ln (8 δN 2 ) ⌉ . The algorithm of Proposition 24.1(a) accepts it, as m ≥ δ 2 ; and by Theorem 24.5 the candidates that correspond to vertices of the upper boundary in Construction 24.6(b) are the terms of the canonical filtration of U , which is that of Λ (Lemma 15.7 ). Hence Verify accepts the string π that consists of the sets W S and these certificates, in the order and the encoding of Construction 24.6(c) , and its bit length is bounded as in Step 2 of the proof of Theorem A .

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-27_1

proof-6_3

proof-B_2

proof-30_1

proof-7_4

proof-11_5

proof-11_4

proof-13_8

proof-D

proof-13_5

proof-42_6

proof-12_10

proof-12_13

proof-24_9

proof-25_17

use-31_7

target-D

target-13_5

target-13_8

target-31_7

target-12_10

target-12_13

target-24_9

target-25_17
