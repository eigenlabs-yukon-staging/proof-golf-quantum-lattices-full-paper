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

34.2 | Lemma 34.2 | uses A.10, A.2

A.11 | Lemma A.11 | uses 34.2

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

A.10 [paper new] Fact A.10. Fact A.10 (Reversible computation, by the method of [ Ben73 ]; rotations [ vMW12 , Theo- rem 4.3]) . (a) A function F on bit strings of a fixed length that a deterministic algorithm computes in time T , where T is at least this length and the bit length of a description of the algorithm, can be computed by a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩| 0 ⟩ to | t ⟩| F ( t ) ⟩| 0 ⟩ . If F is a bijection and F − 1 can be computed in time T as well, by an algorithm whose description has at most T bits, there is a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩ to | F ( t ) ⟩| 0 ⟩ . These circuits depend only on the algorithms, on the length of the bit string t and on T , and they can be constructed from these data in time poly( T ) . (b) A rotation of a qubit, or a phase shift, by the angle 2 πk/ 2 j , where the integer 0 ≤ k < 2 j is contained in a register, can be carried out within ε by a unitary circuit of size poly ( j, log (1 /ε )) . This circuit can be constructed from j and ⌈ log (1 /ε ) ⌉ in time poly( j, log(1 /ε )) . (c) If two unit vectors are within ε of each other, the outcome distributions of any measurement on them are within statistical distance ε of each other.

A.2 [paper new] Lemma A.2. Lemma A.2 (Poisson summation; tail bound; monotonicity) . Let s > 0 , c ∈ L R , and δ = ρ 1 /s ( L ∗ \ 0) . (a) We have (Poisson) ρ s ( L + c ) = s m det( L ) − 1 X y ∈ L ∗ ρ 1 /s ( y ) e 2 π i ⟨ y,c ⟩ . Moreover, 1 − δ 1+ δ ρ s ( L ) ≤ ρ s ( L + c ) ≤ ρ s ( L ) , and ρ s ( L ) ≥ s m det( L ) − 1 . (b) Let A ≥ 0 be a nonzero symmetric operator on L R , and let x ≥ 0 . For y ∼D L,s,c , h ρ s ( L ) Pr ⟨ y − c, A ( y − c ) ⟩≥ s 2 ( (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ) 2 i ≤ 2 π ρ s ( L − c ) e − x . (c) The function s ↦ ρ s ( L ) is nondecreasing, and s ↦ s − m ρ s ( L ) is nonincreasing.

## Units under review · full current arguments, with the parent version of every change

### 34.2 (changed in this step)

title: Lemma 34.2

statement: Lemma 34.2 (Gaussian states of arbitrary precision) . Let ( e i ) be a basis of a lattice L of rank m ≥ 1 in a Euclidean space, with rational Gram matrix and Gram–Schmidt vectors ˜ e i . Let 0 < ε ≤ 1 2 , and let a, s > 0 be numbers with rational squares such that e − πa 2 ≤ 1 / (24 m ) and s ≥ a ∥ ˜ e i ∥ for all i ; let the Gram matrix, a 2 , s 2 and ε have at most β bits in total. Then there is a unitary circuit that takes the Gram matrix and s 2 as input, maps | 0 ⟩ to within ε of X (P ) 1 / 2 | z ⟩⊗| 0 ⟩ , i z i e i z ∈ Z m D L,s and can be constructed from m , β , ε and a 2 in poly( β, a 2 , log(1 /ε )) steps.

uses: A.10, A.2

Proof of Lemma 34.2. Write e_z = Σ_i z_i e_i = Σ_i (z_i + c_i) ẽ_i, where c_i = c_i(z_{i+1}, …, z_m) is a linear function with rational coefficients. Let s_i = s/∥ẽ_i∥ ≥ a; so ρ_s(e_z) = ∏_i ρ_{s_i}(z_i + c_i), and a ≥ 1 as e^{−πa²} ≤ 1/24. Since the numbers s_i may be exponentially large in β, we divide them by powers of two. Let k_i ≥ 0 be the integer with s′_i = s_i/2^{k_i} ∈ [a, 2a), which is found by comparing rational numbers and is at most poly(β); write z_i = 2^{k_i} y_i + u_i with y_i ∈ Z and 0 ≤ u_i < 2^{k_i}, and put c′_i = (c_i + u_i)/2^{k_i}. Then ρ_{s_i}(z_i + c_i) = ρ_{s′_i}(y_i + c′_i); so ρ_s(e_z) = ∏_i ρ_{s′_i}(y_i + c′_i). Put δ_0 = 1/(8m), δ_1 = ε²/(2^6 m) and b² = ⌈log(1/δ_1)⌉, and let n_0 ≥ 2 be the least integer with (n_0 − 2)² ≥ 4a²b². For c′ ∈ Q the set I(c′) = {y ∈ Z : −n_0 < y + ⌊c′⌋ ≤ n_0} has 2n_0 elements; it contains all integers y with |y + c′| ≤ 2ab; and |y + c′| ≤ n_0 + 1 on it. Let V_i be a rational number with (1 + δ_1)(1 + δ_0) s′_i ≤ V_i ≤ (1 + δ_1)²(1 + δ_0) s′_i. Step 1: the circuit A. For i = m, m − 1, …, 1, after the preparation of z_{i+1}, …, z_m, the circuit A computes c_i, prepares the uniform superposition of the u_i ∈ [0, 2^{k_i}) by controlled Hadamard gates, the j-th of which is applied if j ≤ k_i, computes c′_i, and prepares y_i as follows. Rational numbers v_y with ρ_{s′_i}(y + c′_i) ≤ v_y ≤ (1 + δ_1) ρ_{s′_i}(y + c′_i), for y ∈ I(c′_i), and v̄_i = Σ_y v_y are computed by means of power series. The state Σ_{y∈I(c′_i)} (v_y/v̄_i)^{1/2}|y⟩ is prepared qubit by qubit, by ⌈log(2n_0)⌉ rotations [GR02], whose angles are computed from the quotients of partial sums of the v_y, with the angle 0 if the denominator is 0, and uncomputed; and the state (v̄_i/V_i)^{1/2}|0⟩ + (1 − v̄_i/V_i)^{1/2}|1⟩ is prepared on a further qubit, the flag qubit. Then the v_y and v̄_i are uncomputed, (u_i, y_i) is replaced by z_i, and c′_i and c_i are uncomputed. As s′_i ≥ a ≥ 1, ρ_{1/s′_i}(Z \ 0) = 2 Σ_{k≥1} e^{−πs′_i²k²} ≤ 2 e^{−πa²} Σ_{k≥1} e^{−π(k²−1)} ≤ 3 e^{−πa²} ≤ δ_0; hence, by (Poisson) in Lemma A.2(a), for Z, v̄_i ≤ (1 + δ_1) ρ_{s′_i}(Z + c′_i) ≤ (1 + δ_1)(1 + δ_0) s′_i ≤ V_i. Step 2: the component in which all flag qubits are 0, for exact gates. Let Π be the orthogonal projection onto the span of the basis states in which all flag qubits are 0, and G the set of all z with y_i ∈ I(c′_i) for all i. The factors v̄_i cancel: Π A|0⟩ = Σ_{z∈G} W(z)^{1/2}|z⟩|0⟩, W(z) = ∏_i v_{y_i}/(2^{k_i} V_i). With P = ∏_i 2^{k_i} V_i we have ρ_s(e_z) ≤ P W(z) ≤ (1 + δ_1)^m ρ_s(e_z) on G. If z ∉ G, then |y_i + c′_i| > 2ab ≥ b s′_i for some i, that is, |⟨e_z, ẽ_i⟩| > b s ∥ẽ_i∥. Apply Lemma A.2(b) with c = 0, so that ρ_s(L − c) = ρ_s(L), with x = b² and the operator A: y ↦ ⟨y, ẽ_i⟩ ẽ_i, for which Tr A = ∥A∥ = ∥ẽ_i∥². As (1 + (2b²)^{1/2})² ≤ 2(1 + 2b²) ≤ 2πb², it follows that for each i the inequality |⟨e_z, ẽ_i⟩| > b s ∥ẽ_i∥ holds with probability at most e^{−b²} ≤ δ_1 for e_z ∼ D_{L,s}. Hence the e_z with z ∈ G have total probability D_G ≥ 1 − mδ_1 = 1 − ε²/2^6. By Lemma A.2(a), ρ_s(L) ≥ s^m det(L)^{−1} = ∏_i s_i, while P ≤ (1 + δ_1)^{2m}(1 + δ_0)^m ∏_i s_i. Hence p = ∥Π A|0⟩∥² satisfies p ≥ D_G ρ_s(L)/P ≥ (1 − 2^{−8}) e^{−2mδ_1 − mδ_0} ≥ (1 − 2^{−8}) e^{−1/128 − 1/8} ≥ 1/2. Let g be the unit vector in the direction of Π A|0⟩, and g* the state displayed in Lemma 34.2. As p ≤ (1 + δ_1)^m D_G ρ_s(L)/P, we get ⟨g, g*⟩ ≥ (1 + δ_1)^{−m/2} D_G^{1/2}, and ∥g − g*∥² ≤ 3ε²/2^6 ≤ ε²/2^4. Step 3: fixed-point amplitude amplification. Let ω = e^{2πi/6}; so ω² − ω + 1 = 0 and (1 − ω)² = −ω. Let R_0 = 1 + (ω − 1)|0⟩⟨0|, on all qubits of A outside its input register, and R_Π = 1 + (ω − 1)Π be the selective phase shifts; let A_0 = A and A_{t+1} = A_t R_0 A_t^{−1} R_Π A_t. Suppose that Ψ = A_t|0⟩ = αg + γg′ with a unit vector g′ such that Πg′ = 0. Then A_t R_0 A_t^{−1} = 1 + (ω − 1)|Ψ⟩⟨Ψ| and ⟨Ψ, R_Π Ψ⟩ = ω + (1 − ω)|γ|². Hence A_{t+1}|0⟩ = R_Π Ψ + (ω − 1)⟨Ψ, R_Π Ψ⟩Ψ lies in the span of g and g′, and the coefficient of g′ in it is γ(1 + (ω − 1)ω − (1 − ω)²|γ|²) = ωγ|γ|². By induction, 1 − ∥Π A_t|0⟩∥² = (1 − p)^{3^t} ≤ 2^{−3^t}. For the least t with 3^t ≥ log(2^4/ε²) the state A_t|0⟩ is within (2ε²/2^4)^{1/2} of a multiple of g by a scalar of absolute value one; and A_t consists of 3^t = O(log(1/ε)) circuits, each equal to A or A^{−1}, and of fewer than 3^t selective phase shifts R_0^{±1} and R_Π^{±1}. Step 4: approximate gates; sizes. Let n_1 be the number of rotations and phase shifts in A_t; by Fact A.10(b) each is carried out with an error of at most ε/(8n_1), which includes the error in the angle and the error caused by the replacement of 1/6 by a dyadic rational. The sum of the errors is at most (2^{−3/2} + 2^{−2} + 2^{−3}) ε < ε. On G we have |z_i + c_i| = 2^{k_i}|y_i + c′_i| ≤ (n_0 + 1) s_i/a and ρ_{s′_i}(y_i + c′_i) ≥ exp(−π(n_0 + 1)²/a²); so all numbers have poly(β, a², log(1/ε)) bits.

parent dependencies: A.10, A.11, A.2

parent contract: Lemma 34.2. Lemma 34.2 (Gaussian states of arbitrary precision) . Let ( e i ) be a basis of a lattice L of rank m ≥ 1 in a Euclidean space, with rational Gram matrix and Gram–Schmidt vectors ˜ e i . Let 0 < ε ≤ 1 2 , and let a, s > 0 be numbers with rational squares such that e − πa 2 ≤ 1 / (24 m ) and s ≥ a ∥ ˜ e i ∥ for all i ; let the Gram matrix, a 2 , s 2 and ε have at most β bits in total. Then there is a unitary circuit that takes the Gram matrix and s 2 as input, maps | 0 ⟩ to within ε of X (P ) 1 / 2 | z ⟩⊗| 0 ⟩ , i z i e i z ∈ Z m D L,s and can be constructed from m , β , ε and a 2 in poly( β, a 2 , log(1 /ε )) steps.

parent proof:

Proof of Lemma 34.2 . Let e z , c i , s i , k i , s ′ y i , u i and c ′ i = s i / 2 k i ∈ [ a, 2 a ), i be as in the i ρ s ′ i ). Put δ 0 = 1 / (8 m ), δ 1 = ε 2 / (2 6 m ) and i ( y i + c ′ proof of Lemma A.11 ; so ρ s ( e z ) = Q b 2 = ⌈ log (1 /δ 1 ) ⌉ , and let n 0 ≥ 2 be the least integer with ( n 0 − 2) 2 ≥ 4 a 2 b 2 . For c ′ ∈ Q the set I ( c ′ ) = { y ∈ Z : − n 0 < y + ⌊ c ′ ⌋≤ n 0 } has 2 n 0 elements; it contains all integers y with | y + c ′ | ≤ 2 a b ; and | y + c ′ | ≤ n 0 + 1 on it. Let V i be a rational number with (1 + δ 1 )(1 + δ 0 ) s ′ i ≤ V i ≤ (1 + δ 1 ) 2 (1 + δ 0 ) s ′ i . Step 1: the circuit A . The circuit A is obtained from the idealized procedure of Step 1 of the proof of Lemma A.11 by preparing the superposition of the u i as in Step 3 of that proof, and by the following change in the preparation of y i . Rational numbers v y with ρ s ′ i ( y + c ′ i ) ≤ v y ≤ (1 + δ 1 ) ρ s ′ i ( y + c ′ i ), for y ∈I ( c ′ y v y are computed by means i ), and ¯ v i = P y ∈I ( c ′ i ) ( v y / ¯ v i ) 1 / 2 | y ⟩ is prepared by rotations as in Step 3 of that of power series. The state P proof, and the state ( ¯ v i /V i ) 1 / 2 | 0 ⟩ + (1 − ¯ v i /V i ) 1 / 2 | 1 ⟩ is prepared on a further qubit, the flag qubit . Then the v y and ¯ v i are uncomputed. By ( A.1 ) , ρ 1 /s ′ i ( Z \ 0) ≤ 3 e − πa 2 ≤ δ 0 ; hence, by (Poisson) in Lemma A.2 , for Z , ¯ v i ≤ (1 + δ 1 ) ρ s ′ i ( Z + c ′ i ) ≤ (1 + δ 1 )(1 + δ 0 ) s ′ i ≤ V i . Step 2: the component in which all flag qubits are 0 , for exact gates. Let Π be the orthogonal projection onto the span of the basis states in which all flag qubits are 0, and G the set of all z with y i ∈I ( c ′ i ) for all i . The factors ¯ v i cancel: v y i X Y Π A | 0 ⟩ = W ( z ) = . z ∈G W ( z ) 1 / 2 | z ⟩| 0 ⟩ , i 2 k i V i i 2 k i V i we have ρ s ( e z ) ≤ P W ( z ) ≤ (1 + δ 1 ) m ρ s ( e z ) on G . If z / ∈G , then With P = Q | y i + c ′ i | > 2 a b ≥ b s ′ i for some i , that is, |⟨ e z , ˜ e i ⟩| > b s ∥ ˜ e i ∥ . Apply Lemma A.2(b) , in the form of Remark A.3 , to the operator y ↦⟨ y, ˜ e i ⟩ ˜ e i , with c = 0 and x = b 2 . As 1+2 b 2 ≤ π b 2 , it follows that for each i the inequality |⟨ e z , ˜ e i ⟩| > b s ∥ ˜ e i ∥ holds with probability at most e − b 2 ≤ δ 1 for e z ∼D L,s . Hence the e z with z ∈G have total probability D G ≥ 1 − mδ 1 = 1 − ε 2 / 2 6 . By (Poisson) , ρ s ( L ) ≥ Q i s i , while P ≤ (1 + δ 1 ) 2 m (1 + δ 0 ) m Q i s i . Hence p = ∥ Π A | 0 ⟩∥ 2 satisfies p ≥D G ρ s ( L ) /P ≥ (1 − 2 − 8 ) e − 2 mδ 1 − mδ 0 ≥ (1 − 2 − 8 ) e − 1 / 128 − 1 / 8 ≥ 1 2 . Let g be the unit vector in the direction of Π A | 0 ⟩ , and g ∗ the state displayed in Lemma 34.2 . As p ≤ (1+ δ 1 ) m D G ρ s ( L ) /P , we get ⟨ g, g ∗ ⟩≥ (1+ δ 1 ) − m/ 2 D 1 / 2 G , and ∥ g − g ∗ ∥ 2 ≤ 3 ε 2 / 2 6 ≤ ε 2 / 2 4 . Step 3: fixed-point amplitude amplification. Let ω = e 2 π i / 6 ; so ω 2 − ω + 1 = 0 and (1 − ω ) 2 = − ω . Let R 0 = 1 + ( ω − 1) | 0 ⟩⟨ 0 | , on all qubits of A outside its input register, and R Π = 1 + ( ω − 1) Π be the selective phase shifts; let A 0 = A and A t +1 = A t R 0 A − 1 t R Π A t . Suppose that Ψ = A t | 0 ⟩ = αg + γg ′ with a unit vector g ′ such that Π g ′ = 0. Then A t R 0 A − 1 = 1+( ω − t 1) | Ψ ⟩⟨ Ψ | and ⟨ Ψ , R Π Ψ ⟩ = ω +(1 − ω ) | γ | 2 . Hence A t +1 | 0 ⟩ = R Π Ψ+( ω − 1) ⟨ Ψ , R Π Ψ ⟩ Ψ lies in the span of g and g ′ , and the coefficient of g ′ in it is γ ( 1+( ω − 1) ω − (1 − ω ) 2 | γ | 2 ) = ω γ | γ | 2 . 267 By induction, 1 −∥ Π A t | 0 ⟩∥ 2 = (1 − p ) 3 t ≤ 2 − 3 t . For the least t with 3 t ≥ log (2 4 /ε 2 ) the state A t | 0 ⟩ is within (2 ε 2 / 2 4 ) 1 / 2 of a multiple of g by a scalar of absolute value one; and A t consists of 3 t = O ( log (1 /ε )) circuits, each equal to A or A − 1 , and of fewer than 3 t selective phase shifts R ± 1 0 and R ± 1 Π . Step 4: approximate gates; sizes. Let n 1 be the number of rotations and phase shifts in A t ; by Fact A.10(b) each is carried out with an error of at most ε/ (8 n 1 ), which includes the error in the angle and the error caused by the replacement of 1 6 by a dyadic rational. The sum of the errors is at most (2 − 3 / 2 +2 − 2 +2 − 3 ) ε < ε . On G we have | z i + c i | = 2 k i | y i + c ′ i | ≤ ( n 0 +1) s i /a and ρ s ′ i ) ≥ exp ( − π ( n 0 + 1) 2 /a 2 ); so all numbers have poly ( β, a 2 , log (1 /ε )) bits. i ( y i + c ′ 268

### A.11 (changed in this step)

title: Lemma A.11

statement: Lemma A.11 (Gaussian states) . Let ( e i ) be a basis of a lattice L of rank m ≥ 1 in a Euclidean space, with rational Gram matrix, and let ˜ e i be its Gram–Schmidt vectors. Let 0 < ε ≤ 1 2 , and let a, s > 0 be numbers with rational squares such that e − πa 2 ≤ 1 / (24 m ) and s ≥ a ∥ ˜ e i ∥ for all i ; let the Gram matrix, a 2 , s 2 and ε have at most β bits in total. Then there is a unitary circuit that takes the Gram matrix and s 2 as input, maps | 0 ⟩ to within 5 m e − πa 2 + ε of X (P ) 1 / 2 | z ⟩⊗| 0 ⟩ , i z i e i z ∈ Z m D L,s and can be constructed from m , β , ε and a 2 in poly( β, a 2 , log(1 /ε )) steps. The circuit is a quantum analogue of Klein’s sampler [ Kle00 , GPV08 ], as in [ Bra18 , Lemma 2.15] and [ LMZ23 , Section 5.2.1]; the state of the register of each coordinate is prepared by the method of [ GR02 ]. See also [ dBF25 , Section 6], where the numbers of 252 gates and of qubits are bounded, and the references given there; for sublattices of Z m of rank m and widths greater than 2 2 m times the m -th successive minimum, a Gaussian state is prepared in [ Reg09 , Lemma 3.12]. i ( z i + c i ) ˜ e i , where c i = c i ( z i +1 , . . . , z m ) is a linear function

uses: 34.2

Proof. Lemma 34.2 applies to the same data, as its hypotheses are those of Lemma A.11. Its circuit is unitary, takes the Gram matrix and s² as input, is constructed from m, β, ε and a² in poly(β, a², log(1/ε)) steps, and maps |0⟩ to within ε ≤ 5m e^{−πa²} + ε of the displayed state.

parent dependencies: A.10, A.2

parent contract: Lemma A.11. Lemma A.11 (Gaussian states) . Let ( e i ) be a basis of a lattice L of rank m ≥ 1 in a Euclidean space, with rational Gram matrix, and let ˜ e i be its Gram–Schmidt vectors. Let 0 < ε ≤ 1 2 , and let a, s > 0 be numbers with rational squares such that e − πa 2 ≤ 1 / (24 m ) and s ≥ a ∥ ˜ e i ∥ for all i ; let the Gram matrix, a 2 , s 2 and ε have at most β bits in total. Then there is a unitary circuit that takes the Gram matrix and s 2 as input, maps | 0 ⟩ to within 5 m e − πa 2 + ε of X (P ) 1 / 2 | z ⟩⊗| 0 ⟩ , i z i e i z ∈ Z m D L,s and can be constructed from m , β , ε and a 2 in poly( β, a 2 , log(1 /ε )) steps. The circuit is a quantum analogue of Klein’s sampler [ Kle00 , GPV08 ], as in [ Bra18 , Lemma 2.15] and [ LMZ23 , Section 5.2.1]; the state of the register of each coordinate is prepared by the method of [ GR02 ]. See also [ dBF25 , Section 6], where the numbers of 252 gates and of qubits are bounded, and the references given there; for sublattices of Z m of rank m and widths greater than 2 2 m times the m -th successive minimum, a Gaussian state is prepared in [ Reg09 , Lemma 3.12]. i ( z i + c i ) ˜ e i , where c i = c i ( z i +1 , . . . , z m ) is a linear function

parent proof:

Proof. Write e z = P i z i e i = P i ρ s i ( z i + c i ), and a ≥ 1. Since with rational coefficients. Let s i = s/ ∥ ˜ e i ∥≥ a ; so ρ s ( e z ) = Q the numbers s i may be exponentially large in β , we divide them by powers of two. Let k i ≥ 0 be the integer with s ′ i = s i / 2 k i ∈ [ a, 2 a ), which is found by comparing rational numbers and is at most poly ( β ); write z i = 2 k i y i + u i with y i ∈ Z and 0 ≤ u i < 2 k i , and put c ′ i = ( c i + u i ) / 2 k i . Then ρ s i ( z i + c i ) = ρ s ′ i ). i ( y i + c ′ Step 1: the idealized procedure. For i = m, m − 1 , . . . , 1, after the preparation of z i +1 , . . . , z m , the idealized procedure computes c i , prepares the uniform superposition of the u i ∈ [0 , 2 k i ), computes c ′ i , prepares the state ρ s ′ i ) 1 / 2 | y ⟩ , replaces ( u i , y i ) i ( Z + c ′ i ) − 1 / 2 P y ρ s ′ i ( y + c ′ by z i , and uncomputes c ′ z p ( z ) 1 / 2 | z ⟩ with probabilities p ( z ) = i and c i . The result is P 1 / Q ρ s ( e z ) i ( 2 k i ρ s ′ i ) ) . Let θ = 2 . 01 e − πa 2 ; so mθ ≤ i ( Z + c ′ 10 . By (Poisson) for Z , and ( A.1 ) , ρ s ′ i ( Z + c ′ i ) lies between (1 − θ ) s ′ i and (1 + θ ) s ′ i . Put q ( z ) = D L,s ( e z ) and γ = ( (1+ θ ) / (1 − θ ) ) m . The ratios p ( z ) /q ( z ) for two values of z differ by a factor of at most γ ; as P z ( p ( z ) 1 / 2 − q ( z ) 1 / 2 ) 2 = z p ( z ) = P z q ( z ) = 1, it follows that γ − 1 ≤ p ( z ) /q ( z ) ≤ γ . Hence P P ( ( p ( z ) /q ( z )) 1 / 2 − 1 ) 2 is at most ( γ 1 / 2 − 1) 2 , and γ 1 / 2 − 1 ≤ e 1 . 1 mθ − 1 ≤ 2 mθ ≤ z q ( z ) 5 m e − πa 2 . Step 2: truncation. Let η = ε/ (32 m ), and let n 0 ≥ 2 be the least integer with ( n 0 − 2) 2 ≥ 4 a 2 ⌈ log(8 /η 2 ) ⌉ . In the idealized procedure replace the set of all integers y by { y ∈ Z : − n 0 < y + ⌊ c ′ i ⌋≤ n 0 } , which has 2 n 0 elements, and replace the numbers ρ s ′ i ( y + c ′ i ) by rational numbers that agree with them up to a factor in [1 − η, 1 + η ]. By Lemma A.2(b) for Z , the omitted integers have a total probability of at most 1 4 η 2 . Hence the state of the register of each coordinate is prepared within 2 η , for all values of the coordinates prepared before, and the errors add up to at most ε/ 2. Step 3: rotations. A state with given rational squared amplitudes on 2 n 0 basis states is prepared qubit by qubit, by ⌈ log (2 n 0 ) ⌉ rotations [ GR02 ]; their angles are computed from the quotients of partial sums of the squared amplitudes, with the angle 0 if the denominator is 0, and uncomputed. The uniform superposition of the u i is prepared by controlled Hadamard gates, the j -th of which is applied if j ≤ k i . All rotations are carried out by Fact A.10(b) , with a total error of at most ε/ 2, which includes the errors in the angles. All numbers that occur in these computations have poly( β, a 2 , log(1 /ε )) bits.

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-34_2

proof-A_11
