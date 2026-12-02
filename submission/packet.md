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

10.7 [paper new] Theorem 10.7. Theorem 10.7 (The slope filtration) . Let M be a lattice over O and t ∈ R . (a) There is exactly one saturated submodule M ≥ t of M with µ min ( M ≥ t ) ≥ t and µ max ( M/M ≥ t ) < t . (b) The submodule M ≥ t contains every sublattice Y of M with µ min ( Y ) ≥ t . It is contained in every saturated submodule B of M with µ max ( M/B ) < t . It is the largest among the sublattices W of M at which deg W − t rk W is maximal. 56 (c) Let f : M → M ′ be an O -linear map to a lattice over O , and c ≥ mean v ln ∥ f ∥ v . Then f ( M ≥ t ) ⊆ M ′ ≥ t − c . In particular, M ≥ t ⊆ M ≥ t ′ for t ≥ t ′ , and every O -linear isometry of M onto itself maps M ≥ t onto itself. (d) If 0 = Y 0 ⊊ · · · ⊊ Y p = M are saturated submodules, with the successive quotients P i = Y i /Y i − 1 , then µ max ( M ) ≤ max i µ max ( P i ) and µ min ( M ) ≥ min i µ min ( P i ) .

40.1 [paper new] Definition 40.1. Definition 40.1 (The endomorphism π ; complete flags) . Let Λ be an integral lattice with an endomorphism π of the group Λ and an integer e ≥ 1 such that 2Λ ⊆ π Λ and π e Λ ⊆ 2Λ; no compatibility of π with the form is required. We put u = dim F 2 Λ /π Λ. We identify a complete flag of the F 2 -vector space Λ /π Λ with the sequence Λ = V 0 ⊃ V 1 ⊃· · · ⊃ V u = π Λ of the preimages of its subspaces in Λ; each V i has index 2 in V i − 1 . For two such lattices (Λ , π ) and (Λ ′ , π ′ ) let Isom π (Λ , Λ ′ ) be the set of isometries φ : Λ → Λ ′ with φπ = π ′ φ . As π is nilpotent on Λ / 2Λ, one may always take e to be at most the rank of Λ. For an integral lattice that is a module over Z [ ζ ], for ζ and e as in Theorem 31.5 , the conditions of Definition 40.1 hold with π = 1 − ζ (see the proof of that theorem); for every integral lattice they hold with π = 2 and e = 1. 237

## Units under review · full current arguments, with the parent version of every change

### 10.8 (changed in this step)

title: Corollary 10.8

statement: Corollary 10.8 (The canonical filtration) . Let M ̸ = 0 be a lattice of rank r over O . The submodules M ≥ t , t ∈ R , form a chain 0 = M 0 ⊊ M 1 ⊊ · · · ⊊ M s = M . Let Q i = M i /M i − 1 and µ ( i ) = µ ( Q i ) . (a) The Q i are semistable, µ (1) > · · · > µ ( s ) , and (1 ≤ i ≤ s ) . (10.3) µ max ( M/M i − 1 ) = µ ( i ) = µ min ( M i ) = − µ max ( M ∨ i ) (b) M ≥ t = M i if and only if µ ( i ) ≥ t > µ ( i +1) , where µ (0) = ∞ and µ ( s +1) = −∞ . (c) The corresponding chain for M ∨ consists of the M ⊥ i , with the successive quotients Q ∨ i ; for 0 ≤ a < b ≤ s , that for M b /M a consists of the M i /M a , a ≤ i ≤ b . (Characterization) The chain ( M i ) is the only chain of saturated submodules from 0 to M whose successive quotients are semistable, with strictly decreasing slopes. The points ( rk M i , deg M i ) are the vertices of the upper boundary of the convex hull of the points 57 ( rk W, deg W ) corresponding to all saturated submodules W of M , and a saturated submodule W for which ( rk W, deg W ) is one of these vertices is the corresponding M i . That the vertices correspond to unique saturated submodules, which form a chain with semistable successive quotients, goes back to Stuhler [ Stu76 ] and Grayson [ Gra84 , Theo- rem 1.18, Definition 1.20]; we give a proof by means of the slope filtration.

uses: 10.7

By 10.7(c) the M≥t form a chain. It is finite because strict inclusions of saturated submodules increase rank, and 10.7(a) gives both endpoints. The disjoint intervals (µmax(M/M_i), µmin(M_i)] from 10.7(a) partition ℝ, so adjacent intervals meet at µmax(M/M_(i−1)) = µmin(M_i), using the infinite endpoint conventions. This common value bounds µmax(Q_i) above and µmin(Q_i) below since Q_i is a submodule of M/M_(i−1) and a quotient of M_i. Thus it equals µ(Q_i), with strict decrease because each interval is nonempty. Duality gives the final equality of (10.3).

For any saturated filtration with semistable factors of strictly decreasing slopes c_i, iterating 10.7(d) bounds the minimum slope of its i-th term below by c_i and the maximum slope of the remaining quotient above by c_(i+1). Hence 10.7(a) identifies that term with M≥t on c_(i+1) < t ≤ c_i, with infinite endpoints as before. This proves uniqueness. The annihilator filtration in reverse order and the induced filtration of M_b/M_a satisfy the same characterization by duality and the induced quotient metrics, respectively.

By Finiteness the upper hull is polygonal: ranks are integers in [0,r], and at each attained rank the maximum degree is attained. The functional deg − t rk is maximized by M≥t and every maximizing saturated submodule is contained in it by 10.7(b). Its point is therefore the right endpoint of the supporting face, hence a vertex. Conversely every upper vertex is exposed by a slope t between adjacent edge slopes, or beyond the extreme edge slope at an endpoint. A submodule at that vertex is contained in M≥t and has equal rank, hence equals it by saturation.

parent dependencies: 10.7

parent contract: Corollary 10.8. Corollary 10.8 (The canonical filtration) . Let M ̸ = 0 be a lattice of rank r over O . The submodules M ≥ t , t ∈ R , form a chain 0 = M 0 ⊊ M 1 ⊊ · · · ⊊ M s = M . Let Q i = M i /M i − 1 and µ ( i ) = µ ( Q i ) . (a) The Q i are semistable, µ (1) > · · · > µ ( s ) , and (1 ≤ i ≤ s ) . (10.3) µ max ( M/M i − 1 ) = µ ( i ) = µ min ( M i ) = − µ max ( M ∨ i ) (b) M ≥ t = M i if and only if µ ( i ) ≥ t > µ ( i +1) , where µ (0) = ∞ and µ ( s +1) = −∞ . (c) The corresponding chain for M ∨ consists of the M ⊥ i , with the successive quotients Q ∨ i ; for 0 ≤ a < b ≤ s , that for M b /M a consists of the M i /M a , a ≤ i ≤ b . (Characterization) The chain ( M i ) is the only chain of saturated submodules from 0 to M whose successive quotients are semistable, with strictly decreasing slopes. The points ( rk M i , deg M i ) are the vertices of the upper boundary of the convex hull of the points 57 ( rk W, deg W ) corresponding to all saturated submodules W of M , and a saturated submodule W for which ( rk W, deg W ) is one of these vertices is the corresponding M i . That the vertices correspond to unique saturated submodules, which form a chain with semistable successive quotients, goes back to Stuhler [ Stu76 ] and Grayson [ Gra84 , Theo- rem 1.18, Definition 1.20]; we give a proof by means of the slope filtration.

parent proof:

Proof. (a) , (b) By Theorem 10.7(c) the M ≥ t form a chain, which is finite, as ranks are integers, and contains M , for t ≤ µ min ( M ), and 0, for t > µ max ( M ). By Theorem 10.7(a) the set of all t with M ≥ t = M i is the interval ( µ max ( M/M i ) , µ min ( M i )]. These intervals form a partition of R ; so µ max ( M/M i − 1 ) = µ min ( M i ) =: µ ′ i for 1 ≤ i ≤ s , the µ ′ i decrease strictly, and µ ′ i = − µ max ( M ∨ i ) by (Duality) . As Q i is a saturated submodule of M/M i − 1 and a quotient of M i , we have µ ′ i ≥ µ max ( Q i ) ≥ µ ( Q i ) ≥ µ min ( Q i ) ≥ µ ′ i . Therefore Q i is semistable, and µ ( i ) = µ ′ i . (Characterization) , uniqueness. Let 0 = Y 0 ⊊ · · · ⊊ Y p = M be a chain of saturated sub- modules with semistable successive quotients, of strictly decreasing slopes c i = µ ( Y i /Y i − 1 ), and let c 0 = ∞ and c p +1 = −∞ . By Theorem 10.7(d) , µ min ( Y i ) ≥ c i and µ max ( M/Y i ) ≤ c i +1 for all i . Hence Y i = M ≥ t for c i ≥ t > c i +1 , by Theorem 10.7(a) , and every t ∈ R satisfies these inequalities for some i . (Characterization) , vertices. By (Finiteness) the boundary is that of the convex hull of finitely many points. Let t ∈ R . The straight line of slope t through the point corresponding to a saturated submodule W meets the vertical axis at deg W − t rk W . Hence, by Theo- rem 10.7(b) , the saturated submodules whose corresponding points lie on the supporting line of slope t are contained in M ≥ t , which is one of them; as the vertices correspond to saturated submodules, the point corresponding to M ≥ t is the right endpoint of the intersection of the boundary with this supporting line, hence a vertex. Conversely, a vertex is the only point of the boundary on the supporting line of some slope t . A saturated submodule W that corresponds to this point is contained in M ≥ t , which corresponds to the same point and hence has the same rank; so W = M ≥ t . (c) The chains of the M ⊥ i and of the M i /M a have the successive quotients Q ∨ i , of slopes − µ ( i ) , and Q i , respectively; by (Duality) they are semistable, with strictly decreasing slopes, and (c) follows from (Characterization) .

### 40.2 (changed in this step)

title: Lemma 40.2

statement: Lemma 40.2 (Isometries interchanging two orthogonal summands) . Let (Λ , π ) and (Λ ′ , π ′ ) be as in Definition 40.1 , with the same e , let Λ = V 0 ⊃ V 1 ⊃· · · ⊃ V s = π Λ , Λ ′ = V ′ 0 ⊃ V ′ 1 ⊃· · · ⊃ V ′ s = π ′ Λ ′ be sequences of subgroups, where s ≥ 1 , and let θ i : V i − 1 /V i → V ′ i − 1 /V ′ i be isomorphisms, for 1 ≤ i ≤ s . Let N = L = Λ ⊥ Λ ′ , π L = π ⊕ π ′ , Ω= ( { π L } , { p, p ′ } ) for the orthogonal Q , and r = (End L ) Ω . Put projections p and p ′ onto Λ Q and Λ ′ (0 ≤ i < s ) , F 2 i = V i ⊕ V ′ i , F 2 i +1 = { ( x, x ′ ) ∈ F 2 i : θ i +1 ( x + V i +1 ) = x ′ + V ′ i +1 } F i +2 s = π L F i for i ≥ 0 , and p a = { X ∈ r : XF i ⊆ F i + a for all i ≥ 0 } for a ≥ 1 . (a) The groups q j = p 2 j + 2 r , for 0 ≤ j ≤ j 0 = ⌈ log (2 se ) ⌉ , form an admissible chain in r with q 0 = p 1 . If all groups V i − 1 /V i have order two, then dim F 2 q j / q j +1 ≤ 2 j +1 s for j < j 0 . (b) The elements of O( L ; p 1 ) that interchange Λ and Λ ′ are the maps ( x, x ′ ) ↦ ( ψx ′ , φx ) with φ ∈ Isom π (Λ , Λ ′ ) and ψ ∈ Isom π (Λ ′ , Λ) such that φV i = V ′ i and ψV ′ i = V i for all . i , and φ induces the θ i and ψ the θ − 1 i (c) The elements of O( L ; p 1 ) that map Λ onto itself are the maps α ⊕ α ′ with α ∈ Isom π (Λ , Λ) and α ′ ∈ Isom π (Λ ′ , Λ ′ ) that map all V i and all V ′ i onto themselves and induce the identity on all V i − 1 /V i and all V ′ i − 1 /V ′ i .

uses: 40.1

Since r commutes with π_L, the shift conditions need only be checked at 0 ≤ i < 2s. The filtration is descending, and its shifts satisfy p_a p_b ⊆ p_(a+b). Since 2L ⊆ F_(2s), we have 2r ⊆ p_1. Since F_(2se) = π_L^e L ⊆ 2L, we have p_(2se) ⊆ r ∩ 2End(L) = 2r (division by two preserves commutation). Thus q_0 = p_1, q_(j_0) = 2r, and q_j² ⊆ q_(j+1), q_0 q_j + q_j q_0 ⊆ q_j by the shift law modulo 2r, giving admissibility. When the specified factors have order two, so do all successive F factors, by the graph definition and periodicity. The maps induced on F_i/F_(i+1) → F_(i+a)/F_(i+a+1) for 0 ≤ i < 2s embed p_a/p_(a+1) in a product of 2s groups of order two. Multiplying indices from a = 2^j through 2^(j+1) − 1 bounds the order of q_j/q_(j+1) by 2^(2s·2^j).

An Ω-isometry commutes with π_L and permutes the summands. On each even layer F_(2i), the requirement (h−1)F_(2i) ⊆ F_(2i+1) forces h to preserve F_(2i) (inclusion implies equality by index). Its induced action on the quotient by F_(2i+2) is therefore defined, since the next even layer is also preserved, including F_(2s) by commutation. Identify that quotient with W ⊕ W via θ_(i+1) on the first factor, where W = V′_i/V′_(i+1). The odd layer is the diagonal. In the swapping case the induced action has the form (a,b) ↦ (B b,A a). Testing (a,0) and (0,b) forces A = B = −I = I, because 2Λ ⊆ πΛ and likewise for Λ′. Conversely the swap has difference from identity in the diagonal and vanishes there. In the preserving case the action is diagonal by blocks, so the same tests force both blocks to be identity, which also suffices for both shift conditions. Preservation of F_(2i) gives the stated equalities of the individual V layers under the corresponding component isometries. Commutation gives the endpoint equalities and extends the checks by periodicity. This yields (b) and (c).

parent dependencies: 40.1

parent contract: Lemma 40.2. Lemma 40.2 (Isometries interchanging two orthogonal summands) . Let (Λ , π ) and (Λ ′ , π ′ ) be as in Definition 40.1 , with the same e , let Λ = V 0 ⊃ V 1 ⊃· · · ⊃ V s = π Λ , Λ ′ = V ′ 0 ⊃ V ′ 1 ⊃· · · ⊃ V ′ s = π ′ Λ ′ be sequences of subgroups, where s ≥ 1 , and let θ i : V i − 1 /V i → V ′ i − 1 /V ′ i be isomorphisms, for 1 ≤ i ≤ s . Let N = L = Λ ⊥ Λ ′ , π L = π ⊕ π ′ , Ω= ( { π L } , { p, p ′ } ) for the orthogonal Q , and r = (End L ) Ω . Put projections p and p ′ onto Λ Q and Λ ′ (0 ≤ i < s ) , F 2 i = V i ⊕ V ′ i , F 2 i +1 = { ( x, x ′ ) ∈ F 2 i : θ i +1 ( x + V i +1 ) = x ′ + V ′ i +1 } F i +2 s = π L F i for i ≥ 0 , and p a = { X ∈ r : XF i ⊆ F i + a for all i ≥ 0 } for a ≥ 1 . (a) The groups q j = p 2 j + 2 r , for 0 ≤ j ≤ j 0 = ⌈ log (2 se ) ⌉ , form an admissible chain in r with q 0 = p 1 . If all groups V i − 1 /V i have order two, then dim F 2 q j / q j +1 ≤ 2 j +1 s for j < j 0 . (b) The elements of O( L ; p 1 ) that interchange Λ and Λ ′ are the maps ( x, x ′ ) ↦ ( ψx ′ , φx ) with φ ∈ Isom π (Λ , Λ ′ ) and ψ ∈ Isom π (Λ ′ , Λ) such that φV i = V ′ i and ψV ′ i = V i for all . i , and φ induces the θ i and ψ the θ − 1 i (c) The elements of O( L ; p 1 ) that map Λ onto itself are the maps α ⊕ α ′ with α ∈ Isom π (Λ , Λ) and α ′ ∈ Isom π (Λ ′ , Λ ′ ) that map all V i and all V ′ i onto themselves and induce the identity on all V i − 1 /V i and all V ′ i − 1 /V ′ i .

parent proof:

Proof. As 2Λ ⊆ π Λ = V s , the groups V i − 1 /V i have exponent two, and so do the groups V ′ i − 1 /V ′ i . The ring r consists of the X ∈ End L that commute with π L , which is injective, and F 2 s = π L L ; so L = F 0 ⊇ F 1 ⊇· · · , and in the definition of p a it suffices to require XF i ⊆ F i + a for i < 2 s . (a) We have p a +1 ⊆ p a and p a p a ′ ⊆ p a + a ′ . For X ∈ r and i < 2 s we have 2 XF i ⊆ 2 L ⊆ F 2 s ⊆ F i +1 ; so 2 r ⊆ p 1 . Every X ∈ p 2 se maps L into F 2 se = π e L L ⊆ 2 L ; so p 2 se ⊆ r ∩ 2 End L = 2 r . Hence the q j form an admissible chain. If the V i − 1 /V i have order two, then so do the F i /F i +1 . Then every X ∈ p a induces homomorphisms F i /F i +1 → F i + a /F i + a +1 of groups of order two, for i < 2 s ; this defines a homomorphism p a → F 2 s 2 with kernel p a +1 . Hence p 2 j / p 2 j +1 , of which q j / q j +1 is a quotient, has order at most 2 2 s · 2 j . (b) An isometry h of L that respects Ωcommutes with π L , and conjugation by h Q , either h maps Λ and Λ ′ onto permutes p and p ′ . As Λ = L ∩ Λ Q and Λ ′ = L ∩ Λ ′ themselves, or it interchanges them. In the second case we have h ( x, x ′ ) = ( ψx ′ , φx ) with φ ∈ Isom π (Λ , Λ ′ ) and ψ ∈ Isom π (Λ ′ , Λ); so ( h − 1)( x, x ′ ) = ( ψx ′ − x, φx − x ′ ). Let i < s and θ = θ i +1 . If h − 1 ∈ p 1 and x ∈ V i , then ( − x, φx ) ∈ F 2 i +1 ; as V i /V i +1 has exponent two, φx ∈ V ′ i and θ ( x + V i +1 ) = φx + V ′ i +1 . Hence φV i = V ′ i , as [Λ : V i ] = [Λ ′ : V ′ i ], and φ induces θ ; likewise ψV ′ s and ψV ′ s = V s , as i = V i , and ψ induces θ − 1 . Moreover φV s = V ′ φπ = π ′ φ and ψπ ′ = πψ . Conversely, let φ and ψ have these properties, let ( x, x ′ ) ∈ F 2 i , and let ξ ∈ V i /V i +1 and ξ ′ ∈ V ′ i /V ′ i +1 be the classes of x and x ′ . Then ψx ′ − x ∈ V i and φx − x ′ ∈ V ′ i have the classes θ − 1 ξ ′ − ξ and θξ − ξ ′ = θ ( θ − 1 ξ ′ − ξ ), because V ′ i /V ′ i +1 has exponent two; so ( h − 1)( x, x ′ ) ∈ F 2 i +1 , and for ( x, x ′ ) ∈ F 2 i +1 , where ξ ′ = θξ , it lies in F 2 i +2 . (c) If h Λ = Λ, then h Λ ′ = Λ ′ and h = α ⊕ α ′ . If h − 1 ∈ p 1 , i < s and x ∈ V i , then ( αx − x, 0) ∈ F 2 i +1 , so that αx − x ∈ V i +1 ; hence αV i = V i , and α induces the identity on V i /V i +1 ; moreover αV s = V s , as απ = πα ; likewise for α ′ . Conversely, for α and α ′ with these properties we have ( h − 1) F 2 i +1 ⊆ ( h − 1) F 2 i ⊆ F 2 i +2 . 238

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-10_8

proof-40_2
