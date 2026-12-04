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

12.1 | Definition 12.1 | uses 11.14

12.5 | Definition 12.5 | uses 11.5

12.13 | Lemma 12.13 | uses 11.5, 12.1, 12.5

13.2 | Corollary 13.2 | uses 9.9, A.2, A.5, A.7, B

16.6 | Proposition 16.6 | uses 16.8, 16.9, 17.9

23.6 | Lemma 23.6 | uses 22.1, 22.4, 23.3, C.1, C.3, C.4, D.4, 23.5

24.9 | Corollary 24.9 | uses 10.9, 24.8, 9.3, A

25.17 | Corollary 25.17 | uses 14.1, 15.7, 24.1, 24.5, 24.6, 24.8, 25.1, A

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

10.9 [paper new] Definition 10.9. Definition 10.9 (Canonical filtration, canonical polygon, successive slopes) . Let M ̸ = 0 be a lattice of rank r over O , and ( M i ) i ≤ s the chain of Corollary 10.8 . A function on { 0 , . . . , r } is called concave if its second differences are nonpositive. • The chain ( M i ) is the canonical filtration of M ([ Stu76 ], [ Gra84 , Definition 1.19]); the M i are its terms . • The canonical polygon of M is the concave function p M : [0 , r ] → R whose graph is the upper boundary of (Characterization) , that is, the least concave function on [0 , r ] with p M ( g ) ≥ d M ( g ) for all integers 0 ≤ g ≤ r (the least concave majorant of d M ). • The successive slopes of M are the numbers µ j ( M ) = p M ( j ) − p M ( j − 1), 1 ≤ j ≤ r [ Bos96 , Appendice A.3]. • For a Euclidean lattice X of rank r let nd j ( X ) = e − µ j ( X ) for 1 ≤ j ≤ r ; thus nd 1 ( X ) ≤· · · ≤ nd r ( X ). 58 Hence µ j ( M ) = µ ( i ) for rk M i − 1 < j ≤ rk M i , µ 1 ( M ) = µ max ( M ) and µ r ( M ) = µ min ( M ), so that nd 1 ( X ) = nd min ( X ) and nd r ( X ) = η det ( X ) for a Euclidean lattice X of rank r ; in [ Che10 , Section 2.2.1] the successive slopes are the numbers µ ( i ) , without multiplicities. The canonical filtration is the analogue of the Harder–Narasimhan filtration of a vector bundle on a curve. It is also called the Harder–Narasimhan–Stuhler–Grayson filtration [ Bos96 , Appendice A.3]; in [ Che10 , Section 2.2] the chain ( M i ) is the Harder–Narasimhan flag, and the family ( M ≥ t ) is the Harder–Narasimhan filtration. For Euclidean lattices see also [ RSD24 , Section 2.4], where semistable lattices of determinant one are called stable, and for the relation with [ Stu76 ] see [ Gra84 , p. 609]. The sign convention is that of [ Bos96 , Appendice A.3]; in [ Gra84 , Definition 1.9, Discussion 1.16] and [ RSD24 , Section 2.4] the opposite sign is used, and the polygon is a lower boundary.

11.4 [paper new] Corollary 11.4. Corollary 11.4 (The numbers nd j ) . Let X be a Euclidean lattice of rank r ≥ 1 , with the canonical filtration ( X i ) i ≤ s , and let α 0 = 0 , α i = nd ( X i /X i − 1 ) for 1 ≤ i ≤ s , and α s +1 = ∞ . (a) We have X ≤ λ = X i for 0 ≤ i ≤ s and λ > 0 with α i ≤ λ < α i +1 , and, for 1 ≤ j ≤ r and with the maximum taken over all sublattices W of X , nd j ( X ) = min { λ > 0 : rk X ≤ λ ≥ j } , Y nd j ( X ∗ ) = 1 / nd r +1 − j ( X ) , j nd j ( X ) = det X, λ rk W λ n o Y max max 1 , ≤ ρ λ ( X ) ( λ > 0) . (11.2) W ⊆ X det W = nd j ( X ) j ≤ r (b) Let 0 = Y 0 ⊊ · · · ⊊ Y p = X be primitive sublattices, with the successive quotients P i . For rk Y i − 1 < j ≤ rk Y i , min i ′ ≥ i nd min ( P i ′ ) ≤ nd j ( X ) ≤ max i ′ ≤ i η det ( P i ′ ); for the Gram–Schmidt vectors ˜ b i of a basis, min i ≥ j ∥ ˜ b i ∥≤ nd j ( X ) ≤ max i ≤ j ∥ ˜ b i ∥ . 61 (c) nd j ( X ) ≤ λ j ( X ) for 1 ≤ j ≤ r , λ 1 ( X ) ≤ √ r nd 1 ( X ) , and 2 3 nd r ( X ) ≤ η 1 / 2 ( X ) .

11.5 [paper new] Lemma 11.5. Lemma 11.5 (The sublattices Λ ≤ λ of a module lattice; rank-one submodules) . Let (Λ , ζ ) be a module lattice of ring degree n and rank k , and λ > 0 . (a) Λ ≤ λ is a saturated submodule. Each value of j ↦ nd j (Λ) occurs with a multiplicity divisible by n ; nd min (Λ) is attained at a saturated submodule, and η det (Λ) at the quotient by a saturated submodule. (b) A module lattice over R of rank one is semistable. (c) For 0 ̸ = x ∈ Λ we have nd (Λ ∩ Kx ) ≤ nd ( Rx ) ≤∥ x ∥ ; and Λ ≤ λ contains every saturated rank-one submodule L with nd( L ) ≤ λ and every x with nd( Rx ) ≤ λ .

12.1 [paper new] Definition 12.1. Definition 12.1 (Search Module-LWE over R with short secret; compare [ BGV12 , LS15 ]) . • An instance of Module-LWE of rank d with m samples modulo q is a pair ( A, u ) of a matrix A ∈ R m × d and a vector u ∈ R m q q . • A solution of the instance is a pair ( s, e ) ∈ R d × R m with u ≡ As + e modulo q ; no bound for its coefficients is required. • Let A be uniformly distributed, and let ( s, e ) ∈ R d × R m have a given distribution, with given upper bounds for the second moments of the coefficients of s and of e . The search problem with short secret is to compute the solution ( s, e ) from the instance ( A, As + e ). • Let Λ A be the q -ary lattice { ( x, y ) ∈ R d × R m : y ≡ Ax mod q } . 69 • For a scaling factor ω ≥ 1 with ω 2 ∈ Q let ∥ ( x, y ) ∥ ω = ∥ ( ωx, y ) ∥ , and let Λ ω A be Λ A with this norm. The distributions of s and of e may differ; the case in which the entries of s are sampled from the distribution of the entries of e is the normal form [ LS15 , Definition 4.23]. The lattice Λ A , of rank d + m , is the analogue over R of the lattice Λ ⊥ ( · ) of [ GPV08 , Section 5.1] for the matrix ( A | − I m ), where I m is the identity matrix; it is not the q -ary lattice of rank m that consists of the y ∈ R m with y ≡ Ax modulo q for some x . The scaling factor is used if the coefficients of s and of e have different bounds; for LWE with binary secrets this scaling of the lattice is introduced in [ BG14 , Section 6.1]. The lattice Λ A has index q mn in R k ; so Λ ω A is a module lattice with nd(Λ ω A ) = λ q , where λ q = ω d/k q m/k . If ˆ A ∈ R m × d represents A , the vectors ζ i ( f, ˆ Af ) and ζ i (0 , qf ′ ), for 0 ≤ i < n and the vectors f and f ′ of the standard bases of R d and R m , form a Z -basis of Λ A . Replace u by a representative in R m , and let t = (0 , u ). The map ( s, e ) ↦ x = ( s, u − e ) , t − x = ( − s, e ) , (12.1) is a bijection from the set of solutions onto Λ A . Thus the solutions with ∥ ( s, e ) ∥ ω ≤ ϱ correspond to the points of Λ ω A within distance ϱ of t , and Theorem 11.14 yields the following.

12.5 [paper new] Definition 12.5. Definition 12.5 (The numbers θ q and t 0 ) . For a nonzero ideal a of R let a = Nm ( a ) 1 /n = nd ( a ). Let θ q ≥ 1 be the number whose n -th power is the number of ideals of R that divide q , and let t 0 ≥ 1 be a number such that and for all ideals a | q. (12.2) ρ a/t 0 ( a ) ≤ 3 2 ρ 1 / ( at 0 ) ( a ∗ ) ≤ 3 2 The lattices a and a ∗ have rank one; so they are semistable, with normalized determinants a and 1 /a (Lemma 11.5(b) ). Hence ( 12.2 ) holds for t 0 = 10 ( ln n +2), by ( Reverse Minkowski ) .

12.7 [paper new] Proposition 12.7. Proposition 12.7 (The lattice Λ ω A of a random matrix) . Let ω be a scaling factor, and λ q = ω d/k q m/k . Let t 0 satisfy ( 12.2 ) , suppose that ( q/ω ) dm/k ≥ θ q t k 0 , and let η > 0 . For a uniformly distributed A ∈ R m × d , q e − η λ q < nd 1 (Λ ω A ) ≤ nd kn (Λ ω A ) < e η λ q except with probability at most 12 (3 / 2) k ln(2 q ) e − ηn .

13.4 [paper new] Definition 13.4. Definition 13.4 (Mod-GIVP and M-SLWE over K , following [ LS15 ]) . • Mod-GIVP η ε γ on module lattices M of ring degree n and rank d is the problem of computing N linearly independent vectors of M of norm at most γ η ε ( M ). • Ψ ≤ α is the set of elliptical Gaussian distributions on K R /R ∨ , as in [ LS15 , Sections 2.3 and 4.1], all of whose widths in the canonical embedding are at most α , where the width ς corresponds to the Gaussian function ρ ς ; the number α is the noise rate in the canonical embedding. • M-SLWE q, Ψ ≤ α is the search problem of [ LS15 , Definition 4.6]: for an arbitrary secret s ∈ ( R ∨ /qR ∨ ) d and a distribution ψ ∈ Ψ ≤ α , compute s from arbitrarily many independent samples ( a, 1 P ) ∈ ( R/qR ) d × K R /R ∨ , where a is uniform and q i a i s i + e e has the distribution ψ ; an algorithm that solves it must succeed for all ψ . In [ LS15 ] these problems are defined, and Theorem 4.7 is proved, for all cyclotomic fields; here they are restricted to the power-of-two cyclotomic field K . For the relation of α to the number α e of Definition 12.8 see Remark 12.12 . Let f ( n ) = ω ( √ log n ), α ∈ (0 , 1) with √ √ αq > 2 d · f ( n ), γ = 8 Nd f ( n ) /α , and ε = N − ω (1) with ε ≤ 1 2 . By [ LS15 , Theorem 4.7], for moduli q of known factorization there is a quantum reduction from Mod-GIVP η ε γ , for finitely generated R -modules M of rank d in K d with the norm induced by the canonical embedding, to M-SLWE q, Ψ ≤ α .

13.6 [paper new] Corollary 13.6. Corollary 13.6 (Module lattices of rank two) . Let M be a module lattice of ring degree n and rank two. (a) The lattice M is semistable if and only if it has no saturated rank-one submodule L with nd ( L ) < nd ( M ) . It is not semistable if it contains a z ̸ = 0 with nd ( Rz ) < nd ( M ) , in particular if it contains a z ̸ = 0 with ∥ z ∥ < nd( M ) . (b) If M is not semistable, its canonical filtration is 0 ⊊ L ⊊ M , and L = M ≤ λ for nd ( L ) ≤ λ < nd ( M ) 2 / nd ( L ) . In particular, L is the only saturated rank-one submodule of M with nd ( L ) < nd ( M ) , and it contains every saturated rank-one submodule L ′ with nd ( L ′ ) < nd ( M ) 2 / nd ( L ) and every z ̸ = 0 in M with nd ( Rz ) < nd( M ) 2 / nd( L ) , hence every z with ∥ z ∥≤ nd( M ) . (c) In every output of Find on M the chain is either 0 ⊊ L ⊊ M , for the submodule L of (b) , or 0 ⊊ M ; in the second case π is a certificate that nd ( L ′ ) ≥ nd ( M ) for all saturated rank-one submodules L ′ of M .

13.7 [paper new] Definition 13.7. Definition 13.7 (NTRU lattices; for Z [ x ] / ( x N − 1) see [ HPS98 , Section 3.4.1]) . For h ∈ R q the NTRU lattice of h is M h = { ( u, v ) ∈ R 2 : v ≡ uh mod q } . 89 Here h is arbitrary, whereas an NTRU instance in the sense of [ PMS21 , Definition 3.1] is an h for which M h contains a short nonzero vector, the trapdoor or secret key. The lattice M h is Λ A for d = m = 1 and A = ( h ); hence nd ( M h ) = √ q . By f ↦ ¯ f we denote the automorphism of K with ¯ ζ = ζ − 1 .

24.8 [paper new] Corollary 24.8. Corollary 24.8 (Existence of certificates) . Let Λ be a module lattice of rank k over Z [ x ] / ( x n + 1) , n a power of two (Definition 9.3 ) , given by at most β bits, with the canonical filtration ( Y i ) . There is a string π of at most (2 kn ) Ck 2 β C bits such that the algorithm Verify of Theorem A accepts (Λ , ( Y i ) , π ) .

3.1 [paper new] Definition 3.1. Definition 3.1 (States that hide a subgroup) . In this definition Γ is an arbitrary finite group. Let ∆be a unitary representation of Γ on a Hilbert space H , and Φ ∈H a state, that is, a unit vector. The state Φ hides a subgroup K of Γ with respect to ∆if ⟨ Φ , ∆( g )Φ ⟩ is 1 for g ∈ K and 0 for all other g ∈ Γ. Thus ∆( g )Φ depends only on the coset gK , and the states that correspond to distinct cosets are orthogonal. For a tuple B = ( B 1 , . . . , B r ) of vectors and a matrix T with r rows we write BT for the i B i T ij ; for a map g we write gB = ( gB i ) i ; and Gram ( B ) = ( b ( B i , B j )) i,j . tuple of vectors P Let ν ≥ r be an integer.

3.3 [paper 26 (statement), 26 (proof)] Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]). Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]).
The map (B, T) ↦BT is a bijection from the set of pairs (B, T), where B is a basis of J^{♯}
and T ∈Z^{r×ν} is a matrix of rank r in Hermite normal form, onto the set of tuples in (J^{♯})^{ν}
that span J_{Q}. Its inverse Y ↦(B_{Y} , T_{Y} ) can be computed in polynomial time.

4.1 [paper new] Definition 4.1. Definition 4.1 (Γ-registers) . A Γ -register is a set of qubits with a unitary representation ∆of Γ on their Hilbert space; its controlled action is the operation | x ⟩| Ξ ⟩ ↦| x ⟩ ∆( x ) | Ξ ⟩ .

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

9.3 [paper new] Definition 9.3. Definition 9.3 (Module lattices over power-of-two cyclotomic rings) . Let n be a power of two. • A sublattice of a Euclidean lattice X is a subgroup W . It is primitive if it is the intersection of X with a subspace; in this case the quotient lattice , or quotient , X/W is the orthogonal projection of X along the span of W . 42 • A module lattice of ring degree n and rank k is a Euclidean lattice Λ of rank kn , with rational inner products, together with an isometry ζ of Λ onto itself such that ζ n = − 1; the element x of R acts on Λ as ζ . • A submodule is a sublattice W with ζW = W ; its rank is ( rk W ) /n . A primitive sublattice that is a submodule is called a saturated submodule . • For a Euclidean lattice X ̸ = 0 let nd ( X ) = ( det X ) 1 / rk X be its normalized determinant , nd min ( X ) its minimum normalized determinant , that is, the minimum of nd ( W ) over the sublattices W ̸ = 0, and η det ( X ) the maximum of nd ( X/W ) over the primitive sublattices W ̸ = X . The lattice X is semistable if nd min ( X ) = nd( X ). • Among the sublattices W ̸ = 0 with nd ( W ) = nd min ( X ) there is one that contains all the others ([ Stu76 ], [ Gra84 , Discussion 1.16, Theorem 1.18]); it is the destabilizing sublattice of X (the universal destabilizing subobject of [ And09 , Definition 3.3.1]; compare [ Che10 , Section 2.2.1]), and it is equal to X if and only if X is semistable. • The canonical filtration of X is the chain 0 = X 0 ⊊ X 1 ⊊ · · · ⊊ X s = X in which X i /X i − 1 is the destabilizing sublattice of X/X i − 1 ; the X i are its terms . Thus the rank of a module lattice or of a submodule is its rank over R , whereas rk denotes its rank as a Euclidean lattice, over Z . The rationality of the inner products is a condition on the inputs of algorithms; without it the definition is equivalent to that of [ dBPTW26 , Section 2.3.2] for the field K . In [ Gra84 ] sublattices are primitive by definition, and in [ dBPTW26 , Definition 5.1] the word ‘destabilizing’ refers to all submodules of sufficiently small normalized determinant. Semistability and the canonical filtration of a module lattice are those of the underlying Euclidean lattice. As ζ is an isometry, the terms of the canonical filtration of a module lattice Λ are saturated submodules (Theorem 10.1 ); hence Λ is semistable if and only if nd ( W ) ≥ nd (Λ) for all submodules W ̸ = 0. A module lattice (Λ , ζ ) is given by the Gram matrix of a Z -basis and the matrix of ζ in this basis; the module lattices in the inputs of algorithms and in queries (Definition 9.10 ) are nonzero, so that k ≥ 1, and kn is at most the bit length of (Λ , ζ ). The class of x is denoted by ζ as well; thus R = Z [ ζ ] and K = Q ( ζ ), and ζ = − 1 in ring degree 1. Submodules, quotients by saturated submodules and duals of module lattices are module lattices of the same ring degree. If n ≥ 2, then (Λ , ζ 2 ) is a module lattice of ring degree n/ 2 and rank 2 k with the same vectors and the same norm. The finitely generated R -modules M ⊆ K ℓ , with the Euclidean norm of the vector of coefficients, which is n − 1 / 2 times the norm induced by the canonical embedding, are module lattices. For example, R k is isometric to Z kn , and its canonical filtration is 0 ⊊ R k .

9.9 [paper new] Corollary 9.9. Corollary 9.9 (Running time) . Assume (Sampler) . There is a quantum algorithm that, for Λ , β and m ∗ as in Theorem A , computes the canonical filtration of Λ and a certificate π , with zero error within 2 C log 2 m ∗ β C steps and with at most 2 C log 2 m ∗ β C qubits.

A [paper new] Theorem A. Theorem A (Computation and certification of the canonical filtration) . There are a constant C , which may depend on the constant c s of Definition 9.5 , a classical randomized algorithm Find with a sampling oracle, and a deterministic polynomial-time algorithm Verify with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , given by at most β bits, and m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ . (a) For every sampling oracle, every output of Find on Λ consists of the canonical filtration ( Y i ) of Λ and a string π of at most (2 kn ) Ck 2 β C bits such that Verify accepts (Λ , ( Y i ) , π ) . (b) Verify accepts no triple (Λ , ( Y ′ i ) , π ′ ) in which ( Y ′ i ) is a chain of sublattices other than the canonical filtration of Λ . (c) Every call of Find to the sampling oracle is made on a sampling instance of rank at most m ∗ and of at most ( m ∗ β ) C bits. If the sampling oracle is Gaussian, the expected number of steps of Find , a call counting as one step, is at most 2 C log 2 2 n ( m ∗ β ) C . The string π is called a certificate of the canonical filtration; it encodes sets of saturated submodules and certificates of bounds for canonical polygons in the sense of Definition 15.13 (Construction 24.6 ). Theorem A is proved in Part 3 . Its assertions remain true if C is increased; in the definitions of the numbers m ∗ of this part we take C ≥ 2, so that ln 2 n ≤ ln m ∗ and k 4 ≤ ln m ∗ . Moreover ln m ∗ ≤ C ( k 2 ln 2 n + k 4 ). Theorem 9.1 is deduced from Corollary 9.9 below, applied to a module lattice of rank d + m + 1.

A.2 [paper new] Lemma A.2. Lemma A.2 (Poisson summation; tail bound; monotonicity) . Let s > 0 , c ∈ L R , and δ = ρ 1 /s ( L ∗ \ 0) . (a) We have (Poisson) ρ s ( L + c ) = s m det( L ) − 1 X y ∈ L ∗ ρ 1 /s ( y ) e 2 π i ⟨ y,c ⟩ . Moreover, 1 − δ 1+ δ ρ s ( L ) ≤ ρ s ( L + c ) ≤ ρ s ( L ) , and ρ s ( L ) ≥ s m det( L ) − 1 . (b) Let A ≥ 0 be a nonzero symmetric operator on L R , and let x ≥ 0 . For y ∼D L,s,c , h ρ s ( L ) Pr ⟨ y − c, A ( y − c ) ⟩≥ s 2 ( (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ) 2 i ≤ 2 π ρ s ( L − c ) e − x . (c) The function s ↦ ρ s ( L ) is nondecreasing, and s ↦ s − m ρ s ( L ) is nonincreasing.

A.7 [paper new] Lemma A.7. Lemma A.7 (Proper subspaces and the first minimum of the dual lattice) . Let M be a Euclidean lattice of rank r , and ς > 0 a number with (2 π ) 1 / 2 ς λ 1 ( M ∗ ) ≥ √ r + 5 . Then a vector y ∼D M,ς lies in a given proper subspace of M R with probability at most 3 4 . 249

B [paper new] Theorem B. Theorem B (Decoding, approximate SIVP and CVP, and Gaussian sampling in module lattices over R ) . Assume (Sampler) . There are quantum algorithms with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , and r = kn . In (a) let γ > 1 be a rational number, J the least integer with v J < γ , and k ∗ = max { k + 1 , 2 J − 1 } ; in the other parts let k ∗ = k + 1 . Let m ∗ = ⌈ (2 n ) Ck 2 ∗ 2 Ck 4 ∗ ⌉ . Given Λ and the data named in the respective part, of at most β bits in total, the algorithms compute the following within 2 C log 2 m ∗ β C steps, those in (a) to (c) with zero error. (a) Bounded distance decoding (BDD) and list decoding, up to distance nd min (Λ) /γ . For t ∈ Λ ⊗ Q and the number γ : a number ϱ ≥ nd min (Λ) /γ with ϱ 2 ∈ Q and the list of all x ∈ Λ with ∥ t − x ∥≤ ϱ . The list has at most (1 + 2 /v J ) J − 1 elements, at most one 3 e if γ > 2 ; and J < 1 + 2( γ − 1) ln γ − 1 if γ ≤ 2 . (b) Approximate SIVP and successive minima problem. Linearly independent vectors y 1 , . . . , y r ∈ Λ with ∥ y j ∥≤ Φ r nd j (Λ) ≤ Φ r λ j (Λ) for all j . (c) Approximate CVP. For t ∈ Λ ⊗ Q : a point y ∈ Λ and a number L ≥ 0 with L 2 ∈ Q , L ≤ dist ( t, Λ) ≤∥ t − y ∥≤ (1 + 4Φ 2 r ) 1 / 2 L and ∥ t − y ∥≤ ( 1 4 + Φ 2 r ) 1 / 2 nd r (Λ) . If dist( t, Λ) ≤ 0 . 49 nd 1 (Λ) , then y is the point of Λ closest to t . 63 (d) Discrete Gaussian sampling. For c ∈ Λ ⊗ Q , rational 0 < ε ≤ 1 2 and ς ≥ ς ε ( r ) η det (Λ) with ς 2 ∈ Q : a sample whose distribution is within statistical distance ε of D Λ ,ς,c (Appendix A.2 ) . Part (a) , which is proved at the end of Section 11.4 , follows from a deterministic classical reduction to the computation of the canonical filtrations of the following module lattices (Corollary 11.17 ): one of ring degree n and rank k , one of ring degree n and rank k + 1, and, if γ ≤ 2, at most one of rank at most 2 J − 1 for each of the ring degrees n/ 2 h , 1 ≤ h ≤ log n . Parts (b) to (d) are proved in Section 13 ; their algorithms also use the quantum step of Regev’s reduction (Proposition B.2 ), in which the decoder of Corollary 11.15 , for the dual lattice, is applied to a superposition of targets. In all four parts the oracle of (Sampler) , a hypothesis that follows from Corollary 1.5 , is called only by Find , on sampling instances of rank at most m ∗ (Theorem A(c) ), that is, for discrete Gaussians on the duals of integral lattices of rank at most m ∗ (Definition 9.5 ). Part (d) yields samples on the given module lattice Λ, with a lower bound for the width that is proportional to η det (Λ). If Λ is the dual of an integral lattice, then η det (Λ) ≤ 1; for the comparison with Corollary 1.5 in this case see Section 13.2 . In the literature the distance in BDD is measured relative to λ 1 : BDD a is the problem for targets at distance less than a λ 1 (Λ) [ LM09 , Definition 2], and decoding is unique at distances less than 1 2 λ 1 (Λ); list decoding up to distance ϱ is the computation of all points of Λ within distance ϱ of the target. As nd 1 ≤ λ 1 ≤ √ r nd 1 , the algorithm of part (a) solves BDD a for a = 1 / ( γ √ r ) and rational targets. The distance nd min (Λ) /γ can be less than 1 2 λ 1 (Λ) for every γ > 1; for example, the Leech lattice ( n = 1, k = 24) has nd min = 1 and λ 1 = 2. By the same inequalities, an algorithm for the canonical filtration of module lattices over R of rank k also solves the problem GapSVP, restricted to these lattices, √ within the approximation factor kn ; for k = 1 this problem can be solved in classical polynomial time, as nd 1 = nd (compare [ LS15 , Section 1]). By [ LS15 , Theorem 4.7], the variant Mod-GIVP of SIVP on module lattices has a quantum reduction to the search problem M-SLWE (Definition 13.4 ); its approximation factor is inversely proportional to the noise rate α in the canonical embedding. For the power-of-two cyclotomic field K the algorithm of part (b) solves Mod-GIVP with the approximation factors that correspond to the noise rates α ≤ f ( n ) / √ n , where f ( n ) = ω ( √ log n ) (Proposition 13.5(a) ); for larger noise rates see Proposition 13.5(b) . Ideals. With the Euclidean norm of the vector of coefficients, the fractional ideals of K are module lattices of rank k = 1 (Section 9.2 ). For k = 1 the canonical filtration of Λ is 0 ⊊ Λ (Lemma 11.5(b) ), and the proof of Theorem B uses Theorem A for module lattices of rank two and, in part (a) for γ ≤ 2, of rank at most 2 J − 1. In parts (b) to (d) we have k ∗ = 2, the approximation factor in part (b) is Φ n = (1 + o (1)) n/ (2 π ), and for n ≥ 2 some of the sampling instances have rank greater than n 52 · 2 2 = n 208 (Remark 23.9 ). The algorithm of Theorem 26.3(b) for short vectors in ideals does not use canonical filtrations, and it is not the case k = 1 of the algorithm of part (b) (Remark 26.4(d) ).

C [paper new] Theorem C. Theorem C (Search Module-LWE over R : list decoding, arbitrary secrets, rounded samples) . Assume (Sampler) . Let γ 0 > 1 and 0 < η ≤ 1 be rational numbers, J the least integer with ∗ 2 Ck 4 ∗ ⌉ . Let A ∈ R m × d be uniform, v J < γ 0 , k ∗ = max { k + 1 , 2 J − 1 } and m ∗ = ⌈ (2 n ) Ck 2 q let the notation be that of Definition 12.8 , and suppose that the following hold. • The kn coefficients of ( s, e ) ∈ R d × R m are independent integer-valued random variables x , with E x 2 ≤ σ 2 s for those of s and E x 2 ≤ σ 2 e for those of e . • For t 0 = 10 (ln n + 2) and the number θ n q of ideals of R that divide q , (Large modulus) ( q/ω ) dm/k ≥ θ q t k 0 . (a) List decoding. There are a quantum algorithm, the same for all values of the parameters and all distributions of ( s, e ) , and a number ϱ with e − η/ 3 λ q ≤ γ 0 ϱ ≤ e − η/ 4 λ q that depends only on d , m , q , ω , γ 0 and η , with the following property. The input of the algorithm consists of q , A , u = As + e , γ 0 , η and ω 2 , of at most β bits in total; with zero error within 2 C log 2 m ∗ β C steps the algorithm computes either the list of all solutions (˜ s, ˜ e ) with ∥ (˜ s, ˜ e ) ∥ ω ≤ ϱ , or a sublattice W ̸ = 0 of Λ ω A with nd( W ) ≤ γ 0 ϱ . If √ α e ≤ q − d/k / (2 η γ 0 kn ) , (Small ratio) then every output other than ‘failure’ is a list of at most (1 + 2 /v J ) J − 1 pairs that contains ( s, e ) , except with probability, over A , s and e , at most 12 (3 / 2) k ln(2 q ) e − ηn/ 5 + exp( − η 2 kn/B 4 0 ) + p 0 ; for γ 0 > 2 the list consists of ( s, e ) alone. (b) Arbitrary secrets. Let s 0 ∈ R d q , let A 1 ∈ R d × d q be uniform and independent of A , s and e , and let u 1 = A 1 s 0 + s and u = As 0 + e ; the rows of ( A 1 , u 1 ) and ( A, u ) are m + d samples with secret s 0 . If A 1 is invertible, then s 0 = A − 1 1 ( u 1 − s ) , and, conditionally and the vector u − AA − 1 on A 1 , (a) holds for the matrix − AA − 1 1 1 u 1 . The matrix A 1 is invertible with probability at least 1 2 if q is an odd prime, and at least 1 / (8 ln 1 / 2 2 q ) for every q ≥ 2 . (c) Rounded samples. Let n ≥ 2 , let q be a prime and, instead of the independence of the coefficients of ( s, e ) and the hypothesis on the coefficients of e , let e = e ′ + χ ( As + e ′ ) with e ′ ∈ R m , where χ : Z /q Z → Z is applied to each coefficient, and the matrix A and the kn coefficients of ( s, e ′ ) are mutually independent. Let the coefficients x of s satisfy | x | ≤ B 0 σ s ≤ ( q/n ) 1 / 2 , and suppose that, for every coefficient x ′ of e ′ and a uniform y ∈ Z /q Z independent of x ′ , the random variable x = x ′ + χ ( y ) satisfies E x 2 ≤ σ 2 e and | x | ≤ B 0 σ e . Then (a) holds, with 2 exp ( − η 2 kn/ (2 B 4 0 )) in place of exp( − η 2 kn/B 4 0 ) , and Pr[ s = 0] in place of p 0 . For every instance ( A, u ) the algorithm of Theorem C(a) computes, with zero error within 2 C log 2 m ∗ β C steps, the list or a sublattice W as stated there. In Theorem C(c) the vector u = As + e is obtained from As + e ′ by adding χ ( y ) to each coefficient y ; the rows of ( A, u ) are called rounded samples (for e ′ = 0 compare learning with rounding [ BPR12 , Definition 3.1]). The vector e depends on As , and the coefficients of an entry of As need not be independent; conditionally on s , the coefficients of the ζ j with j < 1 2 n in such an entry are independent, and so are those with j ≥ 1 2 n , by the following lemma. 73

C.1 [paper new] Lemma C.1. Lemma C.1 (HNF bases; eigenvalues) . Let X be a Euclidean lattice of rank r that is given by a rational Gram matrix Q of at most β bits. (a) The HNF basis of a sublattice of Z r of rank g and determinant d has entries of absolute value at most g d 2 . (b) The least eigenvalue of Q is at least 2 − poly( β ) . (c) Let W be a primitive sublattice of X with det W ≤ 2 G , where G ≥ 0 . Then the HNF basis of W has poly ( β, G ) bits; given X and this basis, Gram matrices of the lattices W , X/W and X ∗ , and, if X is a module lattice and W a submodule, the matrices of ζ on them, can be computed in polynomial time.

## Units under review · full current arguments, with the parent version of every change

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

### 12.13 (changed in this step)

title: Lemma 12.13

statement: Lemma 12.13 (Uniqueness of solutions with bounded coefficients) . Let B s , B e ≥ 0 be be uniform. Except with probability, over A , at integers with 2 B e < q , and let A ∈ R m × d q most ( ) m ) n , (4 B s + 1) d ( 2 B s (4 B e + 1) √ n/q every instance ( A, u ) with u ∈ R m q has at most one solution ( s, e ) in which the coefficients of s have absolute values at most B s and those of e at most B e .

uses: 11.5, 12.1, 12.5

Proof. Let (s, e) ≠ (s̃, ẽ) be two such solutions of an instance (A, u), so that u ≡ As + e ≡ As̃ + ẽ modulo q (Definition 12.1). Then x = s − s̃ and y = ẽ − e satisfy Ax ≡ y modulo q, and the coefficients of x and of y have absolute values at most 2B_s and 2B_e, respectively. Moreover x ≠ 0: otherwise y ≡ 0 modulo q, hence y = 0 because 2B_e < q, and (s, e) = (s̃, ẽ). There are ((4B_s + 1)^d (4B_e + 1)^m)^n pairs (x, y) ∈ R^d × R^m with these bounds for the coefficients.

Fix such a pair with x ≠ 0, and let a_x = x_1R + ⋯ + x_dR + qR, an ideal that divides q. The product of a row of A with x is the image of this row under a homomorphism of R_q^d onto a_x/qR, a group of q^n/Nm(a_x) elements; as the rows of A are independent and uniform, Ax is uniform in (a_x/qR)^m. Hence Ax ≡ y modulo q with probability at most (Nm(a_x)/q^n)^m. The ideal a_x contains Rx_i for an entry x_i ≠ 0, a sublattice of the same rank n; so, with Definition 12.5 and Lemma 11.5(c), Nm(a_x)^{1/n} = nd(a_x) ≤ nd(Rx_i) ≤ ∥x_i∥ ≤ 2B_s√n, and the probability is at most (2B_s√n/q)^{mn}. The assertion follows by the union bound over these pairs.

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

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-13_8

proof-D

proof-13_5

proof-12_13

proof-24_9

target-D

target-13_5

target-13_8

target-12_13

target-24_9
