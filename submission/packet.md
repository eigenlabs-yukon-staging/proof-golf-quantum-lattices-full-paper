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

26.1 | Theorem 26.1 | uses 1.4, 27.2, 28.2, 28.3, 5.1, 7.1, A.10, B.1, B.2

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

1.1 [paper 14 (statement), 39 (proof)] Theorem 1.1 (Rotations of ℤᵐ). Theorem 1.1 (Rotations of Z^{m}). There is a Las Vegas quantum algorithm that, given the
Gram matrix G ∈Z^{m×m}, of at most β bits, of a basis of a lattice isometric to Z^{m}, computes
a matrix U ∈GL_{m}(Z) such that U^{T}GU is the identity matrix. Its expected number of steps
and its number of qubits are at most T (m, β).

1.4 [paper 15–16 (statement), 39 (proof)] Theorem 1.4 (Integral lattices). Theorem 1.4 (Integral lattices). Let b be a positive definite integral form on a lattice Λ of
rank m ≥1, given by its Gram matrix on a basis, and let 0 < ε ≤(1/2) be a rational number.
In each part let β ≥2 bound the bit length of the input, and put T = T (m, β). In parts (b),
(c) and (d) the input contains a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m.
(a) (Short dual vectors) There is a Las Vegas quantum algorithm that computes a full-rank
set in Λ^{♯}of norm at most 12 m. Its expected number of steps and its number of qubits
are at most T .
(b) (Decoding up to distance (1/2)) There is a quantum algorithm that, given t ∈Λ_{Q} and ε,
returns, in at most T steps, a point v ∈Λ with ∥v −t∥< (1/2) or ‘none’. If such a point
exists, it is unique, and it is returned with probability at least 1 −ε.
(c) (Gaussian sampling) Let Σ be a positive definite operator on Λ_{R} that is symmetric
with respect to b and has a rational matrix, let c ∈Λ_{Q}, and suppose that
(Tr Σ^{−1})^{1/2} + (4 ln(8/ε) ∥Σ^{−1}∥)^{1/2} ≤(2π)^{1/2}.
(Width)
There is a quantum algorithm that, given Σ, c and ε, returns, in at most T steps
and with at most T qubits, an element of Λ^{♯}whose distribution is within statistical
distance ε of D_{Λ^♯,√Σ,c}.
(d) (Unimodular summands) There is a quantum algorithm that, given ε, returns, in at
most T steps and with at most T qubits, a list of pairwise orthogonal unimodular
summands of Λ. With probability at least 1 −ε the list consists of all indecomposable
unimodular summands of Λ.

2.1 [paper 22 (statement), 22 (proof)] Proposition 2.1 (Minkowski’s lemma). Proposition 2.1 (Minkowski’s lemma). Let L be a lattice, and h ∈O(L) with (h−1)L ⊆4L.
Then h = 1.

27.2 [paper new] Corollary 27.2. Corollary 27.2 (List decoder up to absolute distance one) . In the situation of Proposi- tion 27.1 let τ = 1 / (10 m ) . There is a uniform circuit with parameters m , β , ε and R 2 1 and the same input, of size at most (2 m + 1) q N ( m + 1 , R ) poly ( β ) , every output of which is a subset of E 0 ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 } , represented as a sorted list. With probability at least 1 − ε the output is E 0 ( t ) .

28.3 [paper new] Construction 28.3. Construction 28.3 (The shortest element of a list) . Let L ⊇ Λ be a lattice of rank m , and let C 0 be a circuit that, given a coset of Λ in L , returns a finite subset of this coset, represented as a list. The circuit C executes C 0 and returns the element z of least norm ∥ z ∥ in the output of C 0 if there is exactly one such element, and ‘none’ otherwise.

3.4 [paper new] Definition 3.4. Definition 3.4 (The class state) . Let κ ≥ 2 and ν ≥ r be integers, and s, s ∗ > 0 real numbers such that the vectors of J ♯ of norm at most s ∗ span J Q . The class state is Θ = Z − 1 / 2 X B,T f ( B, T ) | B mod 2 κ J, Gram( B ) , T ⟩ , B,T f ( B, T ) 2 , where B runs through the bases of J ♯ , T runs through the with Z = P matrices of rank r in Z r × ν in Hermite normal form, and ( exp ( − π ) 2 s 2 Tr( T T Gram( B ) T ) if the members of BT have norm at most s ∗ , f ( B, T ) = 0 otherwise. The group Γ acts on the Hilbert space with the basis states | a, M, T ⟩ , for a ∈ ( J ♯ / 2 κ J ) r , M ∈ Q r × r and T ∈ Z r × ν , by the representation ∆with ∆( x ) | a, M, T ⟩ = | (1 + 2 X ) a, M, T ⟩ , where X ∈ n is a map whose matrix represents x ∈ Γ. The coordinates with respect to the basis ( e ∗ j ) identify the group J ♯ / 2 κ J with Z r / 2 κ G Z r . A class is represented by its unique element ( c i ) i with 0 ≤ c i < τ i for all i , where τ 1 , . . . , τ r are the diagonal entries of the Hermite normal form of the symmetric matrix 2 κ G ; thus every class is represented by exactly one bit string. The entries a , M and T of a basis state are stored in one register, and Γ acts on the bit strings of this register by permutations; a string whose first entry does not represent an element of ( J ♯ / 2 κ J ) r is fixed. The matrix T T Gram ( B ) T is the Gram matrix of the tuple BT . Let Y be the finite set of tuples Y = ( y j ) j in ( J ♯ ) ν that span J Q and satisfy ∥ y j ∥≤ s ∗ for all j . By Lemma 3.3 , Y (3.1) Θ = Z − 1 / 2 X Y ∈Y j ≤ ν ρ s ( y j ) 1 / 2 | B Y mod 2 κ J, Gram( B Y ) , T Y ⟩ , with ρ s ( y ) = exp( − π ∥ y ∥ 2 /s 2 ).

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

7.1 [paper 37 (statement), 37 (proof)] Lemma 7.1 (Change of the inner product). Lemma 7.1 (Change of the inner product).
(a) The map y^{′} ↦Ay^{′} is a bijection Λ^{♯}→Λ^{∗}with ⟨Ay^{′}, e_{i}⟩= b(y^{′}, e_{i}). For c^{′} ∈Λ_{R}, s > 0
and Σ = s^{2}A^{−1}, the image of the distribution D_{Λ^♯,√Σ,c′} under this map is the discrete
Gaussian D_{Λ^*,s,Ac′} of width s.
(b) If ⟨·, ·⟩is replaced by s^{2}⟨·, ·⟩, then A is replaced by s^{−2}A and Λ^{∗}by s^{−2}Λ^{∗}, and the
image of D_{Λ^*,s,c} under y ↦s^{−2}y is the discrete Gaussian of width 1 and center s^{−2}c
with respect to s^{2}⟨·, ·⟩. The integers that represent y with respect to ⟨·, ·⟩are those that
represent s^{−2}y with respect to s^{2}⟨·, ·⟩.

A.10 [paper new] Fact A.10. Fact A.10 (Reversible computation, by the method of [ Ben73 ]; rotations [ vMW12 , Theo- rem 4.3]) . (a) A function F on bit strings of a fixed length that a deterministic algorithm computes in time T , where T is at least this length and the bit length of a description of the algorithm, can be computed by a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩| 0 ⟩ to | t ⟩| F ( t ) ⟩| 0 ⟩ . If F is a bijection and F − 1 can be computed in time T as well, by an algorithm whose description has at most T bits, there is a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩ to | F ( t ) ⟩| 0 ⟩ . These circuits depend only on the algorithms, on the length of the bit string t and on T , and they can be constructed from these data in time poly( T ) . (b) A rotation of a qubit, or a phase shift, by the angle 2 πk/ 2 j , where the integer 0 ≤ k < 2 j is contained in a register, can be carried out within ε by a unitary circuit of size poly ( j, log (1 /ε )) . This circuit can be constructed from j and ⌈ log (1 /ε ) ⌉ in time poly( j, log(1 /ε )) . (c) If two unit vectors are within ε of each other, the outcome distributions of any measurement on them are within statistical distance ε of each other.

A.2 [paper new] Lemma A.2. Lemma A.2 (Poisson summation; tail bound; monotonicity) . Let s > 0 , c ∈ L R , and δ = ρ 1 /s ( L ∗ \ 0) . (a) We have (Poisson) ρ s ( L + c ) = s m det( L ) − 1 X y ∈ L ∗ ρ 1 /s ( y ) e 2 π i ⟨ y,c ⟩ . Moreover, 1 − δ 1+ δ ρ s ( L ) ≤ ρ s ( L + c ) ≤ ρ s ( L ) , and ρ s ( L ) ≥ s m det( L ) − 1 . (b) Let A ≥ 0 be a nonzero symmetric operator on L R , and let x ≥ 0 . For y ∼D L,s,c , h ρ s ( L ) Pr ⟨ y − c, A ( y − c ) ⟩≥ s 2 ( (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ) 2 i ≤ 2 π ρ s ( L − c ) e − x . (c) The function s ↦ ρ s ( L ) is nondecreasing, and s ↦ s − m ρ s ( L ) is nonincreasing.

B.1 [paper new] Construction B.1. Construction B.1 (Sampling circuit; following [ Reg09 , Lemma 3.14]) . Let ( e i ) be a basis of Λ, c ∈ Λ R and 0 < ε ≤ 1 2 ; let the Gram matrix of ( e i ), the ⟨ c, e i ⟩ and ε be rational, of at 1 most β bits in total. Let M be the least power of two with M 2 ≥ 49 β 2 2 β , and L = M Λ. Let Q be the set of all y ∈ Λ ∗ with ⟨ y − c, e i ⟩∈ ( − M/ 2 , M/ 2] for all i ; it is a complete set of representatives of Λ ∗ /M Λ ∗ . Let C be a circuit whose input register contains a coset of Λ in L , represented by a bit string of length m log M , and possibly further input, and whose output register contains ‘none’ or the coordinates of an element of L . We consider the unitary circuit that consists of the following operations. 1. Prepare, by Lemma A.11 for L , the basis ( e i /M ), the width 1 2 , a 2 = β + 1 and the √ error bound ε/ 2 5 , a state within ε/ 2 4 of ρ 1 / 2 ( L ) − 1 / 2 P z ∈ L ρ 1 / 2 ( z ) | z ⟩ . Then multiply | z ⟩ by exp(2 π i ⟨ c, z ⟩ ), within ε/ 2 4 . 2. Compute the coset z + Λ, that is, the coordinates of Mz modulo M , into a second register. 3. Apply C ◦ to the second register; subtract the content of its output register from the first register if this content is not ‘none’; apply ( C ◦ ) − 1 . 4. Apply the quantum Fourier transform | k ⟩ ↦ M − m/ 2 P j exp ( − 2 π i k · j/M ) | j ⟩ over ( Z /M ) m to the second register, within ε/ 2 4 . 5. Replace | j ⟩ by | y ⟩ , for the y ∈Q with ⟨ y, e i ⟩≡ j i mod M , represented by the integers ⟨ y, e i ⟩ . As m ≤ β and ∥ e i ∥ 2 ≤ 2 β , Lemma A.11 applies in operation 1, with a bound poly ( β ) for the total bit length of the data in place of β , and 5 m e − π ( β +1) ≤ 2 − β / 2 5 ≤ ε/ 2 5 . The phase shifts in operations 1 and 4 are carried out by Fact A.10(b) , after ⟨ c, z ⟩ is computed modulo 1 within ε/ 2 8 . The circuit takes the Gram matrix, the numbers ⟨ c, e i ⟩ and the further input of C as input. It consists of C ◦ , the inverse of C ◦ and, if the output register of C has poly ( β ) qubits, poly ( β ) further elementary operations; if, moreover, C is a uniform circuit with parameter β ′ in place of β and has size at most 2 poly( β ′ ) , the whole circuit can be constructed in poly ( β, β ′ ) steps per elementary operation, the measurements of C included.

B.2 [paper new] Proposition B.2. Proposition B.2 (Reduction of Gaussian sampling to decoding) . In the situation of Construction B.1 , for z ∈ L let P ( z ) be the probability that the output of C on the coset z + Λ is z , and put X δ C = ( 1 − P ( z ) ) ρ 1 / 2 ( z ) /ρ 1 / 2 ( L ) , δ Λ = ρ 1 (Λ \ 0) . z ∈ L Suppose that δ Λ ≤ 1 3 and δ C ≤ 1 2 . Then the circuit of Construction B.1 maps | 0 ⟩ to within (2 δ C + 3 δ Λ ) 1 / 2 + 1 y ∈ Λ ∗ D Λ ∗ , 1 ,c ( y ) 1 / 2 | y ⟩⊗| 0 ⟩ . The same number bounds the statistical 2 ε of P distance between D Λ ∗ , 1 ,c and the distribution of the outcome of a measurement of the register of y . The circuit C may contain measurements, and the final state of its ancilla qubits may be arbitrary, because the bound depends only on the numbers P ( z ); compare [ BBBV97 , Section 4] and, for q -ary lattices, [ CH26 , Section 4]. In [ Reg09 , Lemma 3.14] the decoder is an oracle whose answers are always correct, the center is 0, and the decoding radius is less than 1 2 λ 1 (Λ); probabilistic decoders for errors with a discrete Gaussian distribution are treated in [ SSTX09 , Lemma 4.3], and by [ LPR13a , Lemma 4.4] and [ PRSD17 , Lemma 6.7] it suffices that the decoder succeeds with all but negligible probability when the difference between the target and the lattice point has a continuous Gaussian distribution of the width specified there. In Proposition B.2 the bound on δ Λ replaces the hypothesis on λ 1 (Λ). 254 √

## Units under review · full current arguments, with the parent version of every change

### 28.1 (changed in this step)

title: Lemma 28.1

statement: Lemma 28.1 (Shells of an integral lattice) . For every integer j ≥ 1 we have X y ∈ Λ , b ( y,y )= j ∥ y ∥ − 2(2 j − 1) ≤ 2 (Tr A ) 2 j − 1 . For ⟨· , ·⟩ = b the lemma follows from the bound 2 ( m +2 j − 2 ) of [ RSD26 , Theorem 1.1] for 2 j − 1 the number of y ∈ Λ with b ( y, y ) = j , which is deduced there from a theorem of Delsarte, Goethals and Seidel on the number of lines whose pairwise angles take few values [ RSD26 , Theorem 2.1].

uses: 1.1, 2.1

Put h=2j−1, T=Tr A and choose one representative y of each antipodal pair in the j-shell. Let p(X)=X∏_(1≤a<j)(X²−a²)=Σ_l p_l X^l and K={l:p_l>0}. Distinct representatives have integral pairings strictly between −j and j, so p applied entrywise to their pairing matrix is h! I. With b on all tensor factors, the vectors φ_y=⊕_(l∈K) √p_l y^⊗l therefore have Gram matrix G≥h! I: the omitted negative terms each subtract a positive semidefinite tensor Gram matrix.

Take S=⊕_(l∈K) p_l(T/j)^(h−l) A^⊗l. The dual family ψ_y in the span of the φ_y has Gram matrix G^(-1), hence Σ_y ψ_yψ_y*≤I/h!. Cauchy–Schwarz gives 1/⟨φ_y,S^(-1)φ_y⟩≤⟨ψ_y,Sψ_y⟩. Now b(y,A^(-1)y)=∥y∥² and ∥y∥²≥j/T, so ⟨φ_y,S^(-1)φ_y⟩=Σ_(l∈K)(j/T)^(h−l)∥y∥^(2l)≤j∥y∥^(2h). Consequently Σ_y ∥y∥^(−2h)≤j Tr S/h!.

The trace is (T/j)^h Σ_(l∈K)p_l j^l≤(T/j)^h j∏_(1≤a<j)(j²+a²)≤2^(j−1)T^h. Since j·2^(j−1)≤(2j−1)! (equality at j=1 and the factorial grows faster at every increment), the representative sum is at most T^h. Double it for both signs.

parent dependencies: 1.1, 2.1

parent contract: Lemma 28.1. Lemma 28.1 (Shells of an integral lattice) . For every integer j ≥ 1 we have X y ∈ Λ , b ( y,y )= j ∥ y ∥ − 2(2 j − 1) ≤ 2 (Tr A ) 2 j − 1 . For ⟨· , ·⟩ = b the lemma follows from the bound 2 ( m +2 j − 2 ) of [ RSD26 , Theorem 1.1] for 2 j − 1 the number of y ∈ Λ with b ( y, y ) = j , which is deduced there from a theorem of Delsarte, Goethals and Seidel on the number of lines whose pairwise angles take few values [ RSD26 , Theorem 2.1].

parent proof:

Proof. Step 1: a general inequality. Let ( ϕ i ) be a finite family of vectors of a Euclidean space E with inner product ⟨· , ·⟩ E ; suppose that the Gram matrix G of this family satisfies G ≥ γ · 1 for some γ > 0, where 1 is the identity matrix, and let S be a positive definite symmetric operator on E . Then X E ≤ Tr( S ) /γ. i ⟨ ϕ i , S − 1 ϕ i ⟩ − 1 l ( G − 1 ) il ϕ l satisfy ⟨ ψ i , ϕ i ⟩ E = 1 and have Gram matrix G − 1 ≤ Indeed, the vectors ψ i = P γ − 1 · 1. Hence 1 ≤⟨ ψ i , Sψ i ⟩ E ⟨ ϕ i , S − 1 ϕ i ⟩ E , by the Cauchy–Schwarz inequality. The 178 i ⟨ ψ i , Sψ i ⟩ E = nonzero eigenvalues of the operator P i ψ i ⟨ ψ i , ·⟩ E are those of G − 1 ; therefore P Tr i ψ i ⟨ ψ i , ·⟩ E ) ≤ Tr( S ) /γ . ( S P Step 2: the vectors. Let h = 2 j − 1 and T = Tr A , and let Y be a set of representatives of { y ∈ Λ : b ( y, y ) = j } modulo ± 1. Let Y X p ( ξ ) = ξ 0 <a<j ( ξ 2 − a 2 ) = l p l ξ l , so that p ( j ) = (2 j − 1)!. For y ̸ = y ′ in Y the integer b ( y, y ′ ) has absolute value less than j ; hence p ( b ( y, y ′ )) = 0. Let K be the set of l with p l > 0; it has at most j elements. On the tensor powers of Λ R we use the inner products induced by b . Then y ⊗ l and y ′⊗ l have inner product b ( y, y ′ ) l , and the matrices ( b ( y, y ′ ) l ) y,y ′ ∈Y are positive semidefinite. The √ p l y ⊗ l have Gram matrix l ∈ K vectors ϕ y = L ) X ) ( p ( b ( y, y ′ )) ( b ( y, y ′ ) l ) ( p ( b ( y, y ′ )) y,y ′ + l/ ∈ K | p l | y,y ′ ≥ y,y ′ = (2 j − 1)! · 1 . l ∈ K p l ( T /j ) h − l A ⊗ l . We have b ( y, A − 1 y ) = ∥ y ∥ 2 , and Step 3: the operator. Let S = L j = b ( y, y ) ≤∥ A ∥∥ y ∥ 2 ≤ T ∥ y ∥ 2 ; hence, for the inner product ⟨· , ·⟩ E induced by b on l ∈ K Λ ⊗ l R , E = L X ⟨ ϕ y , S − 1 ϕ y ⟩ E = l ∈ K ( j/ T ) h − l ∥ y ∥ 2 l ≤ j ∥ y ∥ 2 h . 0 <a<j ( ξ 2 + a 2 ); therefore The | p l | are the coefficients of ξ Q Y Tr S = ( T /j ) h X l ∈ K p l j l ≤ ( T /j ) h j 0 <a<j ( j 2 + a 2 ) ≤ 2 j − 1 T h . y ∈Y ∥ y ∥ − 2 h ≤ j 2 j − 1 T h / (2 j − 1)! ≤ T h , and the sum in the lemma is By Step 1, P y ∈Y ∥ y ∥ − 2 h . 2 P

### 28.2 (changed in this step)

title: Lemma 28.2

statement: Lemma 28.2 (Bounds for Gaussian masses) . Let L be a Euclidean lattice with L R = Λ R , 1 and let s > 0 , 2 ≤ ϱ ≤ 1 and x ≥ 18 be real numbers with (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ≤ ϱ (8 π ) 1 / 2 s. (a) ρ 1 /s (Λ \ 0) ≤ e − x/ 4 . z ∈ L, b ( z,z ) ≥ ϱ 2 ρ 1 / (2 s ) ( z ) ≤ e − x ρ 1 / (2 s ) ( L ) . (b) P (c) The sum of ρ 1 / (2 s ) ( z ) over all z ∈ L such that ∥ z − y ∥≤∥ z ∥ for some y ∈ Λ \ 0 is at most ρ 1 /s (Λ \ 0) ρ 1 / (2 s ) ( L ) . Part (c) is the analogue for discrete Gaussians of the upper bound of Chung, Dadush, Liu and Peikert [ CDLP13 , Lemma 3.4] for the continuous Gaussian measure of the complement of the Voronoi cell of a lattice.

uses: 28.1, 3.4, 7.1, A.2

For (c), the condition ∥z−y∥≤∥z∥ and the parallelogram identity give ρ_(1/(2s))(z)≤ρ_(1/s)(y)ρ_(1/(2s))(z−y/2). Sum first over z for each nonzero y, using the shifted-mass bound A.2(a), then over y.

For (b), apply A.2(b) to A with center zero and Gaussian width 1/(2s): dividing the squared hypothesis by 8πs² bounds its quadratic threshold by ϱ². With width 1/s the same threshold is at most 4. Thus for (a), writing δ=ρ_(1/s)(Λ\0), the part with b(y,y)≥4 contributes at most e^(−x)(1+δ). Integrality leaves shells j=1,2,3.

Put t=∥A∥/s² and v=√(Tr A/∥A∥). The hypothesis with ϱ≤1 gives 8π/t≥(v+√(2x))², hence π/t≥x/4+3v/2 since x≥18. For u=s²∥y∥² on shell j we have u≥j/t≥(2j−1)/π. With h=2j−1, monotonicity of u^h e^(−πu) on this interval gives e^(−πu)≤u^(−h)(j/t)^h e^(−jπ/t). Applying 28.1, the shell mass is at most 2j^h v^(2h)e^(−jπ/t)≤2j^h(4h/(3je))^(2h)e^(−jx/4), by maximizing v^(2h)e^(−3jv/2). The coefficients for the three shells are below 0.49, 2.6 and 65, respectively. Since e^(−x/4)<0.0112, their total is below 0.53e^(−x/4). Adding the tail and solving gives δ≤(0.53e^(−x/4)+e^(−x))/(1−e^(−x))≤e^(−x/4) for x≥18.

parent dependencies: 28.1, 3.4, 7.1, A.2

parent contract: Lemma 28.2. Lemma 28.2 (Bounds for Gaussian masses) . Let L be a Euclidean lattice with L R = Λ R , 1 and let s > 0 , 2 ≤ ϱ ≤ 1 and x ≥ 18 be real numbers with (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ≤ ϱ (8 π ) 1 / 2 s. (a) ρ 1 /s (Λ \ 0) ≤ e − x/ 4 . z ∈ L, b ( z,z ) ≥ ϱ 2 ρ 1 / (2 s ) ( z ) ≤ e − x ρ 1 / (2 s ) ( L ) . (b) P (c) The sum of ρ 1 / (2 s ) ( z ) over all z ∈ L such that ∥ z − y ∥≤∥ z ∥ for some y ∈ Λ \ 0 is at most ρ 1 /s (Λ \ 0) ρ 1 / (2 s ) ( L ) . Part (c) is the analogue for discrete Gaussians of the upper bound of Chung, Dadush, Liu and Peikert [ CDLP13 , Lemma 3.4] for the continuous Gaussian measure of the complement of the Voronoi cell of a lattice.

parent proof:

Proof. The proofs of Lemma 7.1(b) and Lemma 28.1 do not use the rationality of the Gram matrix of ⟨· , ·⟩ ; hence we may replace ⟨· , ·⟩ by s 2 ⟨· , ·⟩ and assume that s = 1. Step 1: part (c) . Let y ∈ Λ \ 0. For z with ∥ z − y ∥≤∥ z ∥ the identity ∥ z ∥ 2 + ∥ z − y ∥ 2 = 2 ∥ z − y/ 2 ∥ 2 + 1 2 ∥ y ∥ 2 gives ρ 1 / 2 ( z ) = e − 4 π ∥ z ∥ 2 ≤ e − 2 π ∥ z ∥ 2 − 2 π ∥ z − y ∥ 2 = ρ 1 ( y ) ρ 1 / 2 ( z − y/ 2) , and ρ 1 / 2 ( L − y/ 2) ≤ ρ 1 / 2 ( L ), by Lemma A.2(a) . Summation over y ∈ Λ \ 0 gives the assertion. 179 Step 2: part (b) . In Lemma A.2(b) , for the operator A , the center 0 and a width s ′ , we have ⟨ z, Az ⟩ = b ( z, z ), and s ′ 2 ( ( Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ) 2 ≤ 4 ϱ 2 s ′ 2 , by the hypothesis. The case 2 π s ′ = 1 2 gives the assertion. Step 3: part (a) , the vectors with b ( y, y ) ≥ 4 . We may assume that ϱ = 1. Put δ = ρ 1 (Λ \ 0). The tail bound of Step 2, for the lattice Λ and s ′ = 1, shows that the sum of ρ 1 ( y ) over all y ∈ Λ with b ( y, y ) ≥ 4 is at most e − x (1 + δ ). For the other y ∈ Λ \ 0 the integer b ( y, y ) is 1, 2 or 3. Step 4: part (a) , the vectors with b ( y, y ) ≤ 3 . Put t = ∥ A ∥ and v = ( Tr A/t ) 1 / 2 ≥ 1. Dividing √ the inequality in the hypothesis by t 1 / 2 and squaring, we obtain 8 π/t ≥ ( v + 2 x ) 2 ≥ √ 2 x + 2 2 x v ; as x ≥ 18, it follows that π/t ≥ 1 4 x + 3 2 v . For j ∈{ 1 , 2 , 3 } let S j be the sum of ρ 1 ( y ) over all y ∈ Λ with b ( y, y ) = j , and h = 2 j − 1. For such a y the number u = ∥ y ∥ 2 is at least j/t . The function u ↦ u h e − πu is decreasing for u ≥ h/π , and j/t ≥ h/π , because π/t ≥ 2; hence e − πu ≤ u − h ( j/t ) h e − jπ/t . By Lemma 28.1 , and since v 2 h e − 3 jv/ 2 ≤ ( 4 h/ (3 j e) ) 2 h , ) 2 h e − jx/ 4 . S j ≤ 2 (Tr A ) h ( j/t ) h e − jπ/t = 2 j h v 2 h e − jπ/t ≤ 2 j h ( 4 h 3 j e Step 5: part (a) , the sum. For j = 1 , 2 , 3 the coefficients of e − jx/ 4 are less than 0 . 49, 2 . 6 and 65, respectively, and e − x/ 4 ≤ e − 4 . 5 < 0 . 0112. Therefore S 1 + S 2 + S 3 ≤ 0 . 53 e − x/ 4 , and δ ≤ (0 . 53 e − x/ 4 + e − x ) / (1 − e − x ) ≤ e − x/ 4 .

### 26.1 (changed in this step)

title: Theorem 26.1

statement: Theorem 26.1 (List decoding up to absolute distance one; Gaussian sampling) . Let b be an integral form on a lattice Λ of rank m ≥ 1 , given by its Gram matrix on a basis, let ( χ i ) be a full-rank set in Λ ♯ of norm at most 12 m , and let 0 < ε ≤ 1 2 be a rational number. In each part let β ≥ 2 bound the bit length of the input, which contains the Gram matrix, ( χ i ) and ε , and put T = T ( m, β ) . (a) (List decoding) There is a quantum algorithm that, given t ∈ Λ Q , returns, in at most T steps and with at most T qubits, a set of points v ∈ Λ with ∥ v − t ∥≤ 1 . With probability at least 1 − ε this set is { v ∈ Λ : ∥ v − t ∥≤ 1 } . (b) (Gaussian sampling) Let Σ be a positive definite operator on Λ R that is symmetric with respect to b and has a rational matrix, let c ∈ Λ Q , and suppose that (Tr Σ − 1 ) 1 / 2 + ( 28 ln(2 /ε ) ∥ Σ − 1 ∥ ) 1 / 2 ≤ (8 π ) 1 / 2 . (Width for radius 1) There is a quantum algorithm that, given Σ and c , returns, in at most T steps and with at most T qubits, an element of Λ ♯ whose distribution is within statistical distance √ ε of D Λ ♯ , Σ ,c . Moreover, there is a unitary circuit of size at most T that maps | 0 ⟩ 171 √ y ∈ Λ ♯ D Λ ♯ , Σ ,c ( y ) 1 / 2 | y ⟩⊗| 0 ⟩ , where y is represented by the integers to within ε of P b ( y, e i ) for the given basis ( e i ) of Λ . Part (a) is proved in Section 27 , and part (b) in Section 28 . A set ( χ i ) as in the hypothesis is computed from the Gram matrix by the Las Vegas algorithm of Theorem 1.4(a) , in an expected number of at most T steps. For Σ = s 2 condition ( Width for radius 1 ) √ reads s ≥ ( √ m + (28 ln (2 /ε )) 1 / 2 ) / 8 π , and the right-hand side is ( (8 π ) − 1 / 2 + o (1) ) √ m if ln (1 /ε ) = o ( m ); the corresponding constant in Theorem 1.4(c) is (2 π ) − 1 / 2 . For Σ = s 2 , ε = 2 − m and large m condition ( Width for radius 1 ) is more restrictive than ( Width ).

uses: 1.4, 27.2, 28.2, 28.3, 5.1, 7.1, A.10, B.1, B.2

For (a), use 27.2 with R_1=12m and a uniform polynomial bit bound β′≥β; return t−z for each listed z. The list is always sound and complete with probability ≥1−ε. Its size bound uses R=max(10m,144m²+5)≤147m² and q=⌈240m^(5/2)⌉. By monotonicity of N and 5.1(c) with auxiliary rank bound 2m, (2m+1)q N(m+1,147m²)poly(β) is at most T: replacing m by 2m in that estimate adds only O(log(4m)) to its logarithm. The size bounds steps and qubits.

For (b), use ⟨y,y′⟩=b(y,Σy′), so A=Σ^(-1), and apply B.1 with center Σ^(-1)c and a polynomial bit bound on the new Gram matrix and center pairings b(c,e_i). For each coset of Λ in its grid L, use 27.2 on its representative in [0,1)^m with error δ=2^(-8)ε², and keep the unique least ⟨·,·⟩-norm list member if it exists, as in 28.3. Use exact rational squared norms. The list length is polynomial: squared b-distances of distinct list points are integers in [1,4], so the degree-eight products ∏_(k=1)^4(b(X−z,X−z)−k) for those points are independent by evaluation on the list. Their space has dimension binomial(m+8,8). The coordinates have polynomial bit lengths by the input Gram eigenvalue bound and the radius condition. In the Gaussian on L of width 1/2, a vector with b(z,z)<1 and strictly closer to zero than to every other lattice vector is returned on its coset whenever the list is complete.

Take x=14 ln(2/ε)>18. The width hypothesis is exactly the condition of 28.2 with s=ϱ=1. Parts (b,c) bound the Gaussian mass fraction of excluded grid vectors by e^(−x)+δ_Λ, where δ_Λ=ρ_1(Λ\0), and (a) gives δ_Λ≤e^(−x/4)≤2^(-5)ε². Hence the decoder error δ_C in B.2 is at most δ+e^(−x)+δ_Λ, with e^(−x)≤2^(-26)ε². In particular δ_C≤1/2, δ_Λ≤1/3 and 2δ_C+3δ_Λ<ε²/4. By B.2 the B.1 circuit is within ε of the width-one Gaussian state of the Euclidean dual at Σ^(-1)c.

Under 7.1(a) this is the required Gaussian on Λ♯, using the same integer coordinates, since ⟨Σ^(-1)y′,e_i⟩=b(y′,e_i). The coordinate representatives in B.1 have poly(β) bits since log M and the center pairings do. Hardwire the inputs by preparing and clearing their basis registers. The decoder has the bound of (a) at polynomially enlarged bit length; B.1 uses its coherent implementation and inverse with polynomial overhead, still within T by the estimate in (a). Measuring gives statistical error at most ε≤√ε by A.10(c).

parent dependencies: 1.4, 27.2, 28.4, 5.1, 7.1, A.10, B.1

parent contract: Theorem 26.1. Theorem 26.1 (List decoding up to absolute distance one; Gaussian sampling) . Let b be an integral form on a lattice Λ of rank m ≥ 1 , given by its Gram matrix on a basis, let ( χ i ) be a full-rank set in Λ ♯ of norm at most 12 m , and let 0 < ε ≤ 1 2 be a rational number. In each part let β ≥ 2 bound the bit length of the input, which contains the Gram matrix, ( χ i ) and ε , and put T = T ( m, β ) . (a) (List decoding) There is a quantum algorithm that, given t ∈ Λ Q , returns, in at most T steps and with at most T qubits, a set of points v ∈ Λ with ∥ v − t ∥≤ 1 . With probability at least 1 − ε this set is { v ∈ Λ : ∥ v − t ∥≤ 1 } . (b) (Gaussian sampling) Let Σ be a positive definite operator on Λ R that is symmetric with respect to b and has a rational matrix, let c ∈ Λ Q , and suppose that (Tr Σ − 1 ) 1 / 2 + ( 28 ln(2 /ε ) ∥ Σ − 1 ∥ ) 1 / 2 ≤ (8 π ) 1 / 2 . (Width for radius 1) There is a quantum algorithm that, given Σ and c , returns, in at most T steps and with at most T qubits, an element of Λ ♯ whose distribution is within statistical distance √ ε of D Λ ♯ , Σ ,c . Moreover, there is a unitary circuit of size at most T that maps | 0 ⟩ 171 √ y ∈ Λ ♯ D Λ ♯ , Σ ,c ( y ) 1 / 2 | y ⟩⊗| 0 ⟩ , where y is represented by the integers to within ε of P b ( y, e i ) for the given basis ( e i ) of Λ . Part (a) is proved in Section 27 , and part (b) in Section 28 . A set ( χ i ) as in the hypothesis is computed from the Gram matrix by the Las Vegas algorithm of Theorem 1.4(a) , in an expected number of at most T steps. For Σ = s 2 condition ( Width for radius 1 ) √ reads s ≥ ( √ m + (28 ln (2 /ε )) 1 / 2 ) / 8 π , and the right-hand side is ( (8 π ) − 1 / 2 + o (1) ) √ m if ln (1 /ε ) = o ( m ); the corresponding constant in Theorem 1.4(c) is (2 π ) − 1 / 2 . For Σ = s 2 , ε = 2 − m and large m condition ( Width for radius 1 ) is more restrictive than ( Width ).

parent proof:

Proof of Theorem 26.1 (a) . Execute the circuit of Corollary 27.2 with R 1 = 12 m and an integer β ′ = poly ( β ) in place of β , and return the points t − z for the z in its output. Here R = max ( 10 m, 144 m 2 + 5 ) ≤ 147 m 2 , q = ⌈ 240 m 5 / 2 ⌉ . 2 m As N ( r, R ) is nondecreasing in R (Table 5.1 ), the number of steps and the number of qubits are at most (2 m + 1) q N ( m + 1 , 147 m 2 ) poly ( β ). The bound of Lemma 5.1(c) holds for R ≤ 147 m 2 , with the same proof and another constant C ; hence both numbers are at most T .

Proof of Theorem 26.1 (b) . Apply Proposition 28.4 to the inner product ⟨ y, y ′ ⟩ = b ( y, Σ y ′ ), for which A = Σ − 1 , to s = 1, ϱ = 1 and the center Σ − 1 c , with ⟨ Σ − 1 c, e i ⟩ = b ( c, e i ); condition ( Width for radius ϱ ) is ( Width for radius 1 ) . Let C 0 be the circuit of Corollary 27.2 for R 1 = 12 m , with an integer β ′ = poly ( β ) in place of β and 2 − 8 ε 2 in place of ε , applied to the element t of the given coset whose coordinates lie in [0 , 1). By Lemma 7.1(a) , for y ∈ Λ ∗ the vector y ′ ∈ Λ ♯ with b ( y ′ , e i ) = ⟨ y, e i ⟩ for all i satisfies y = √ Σ − 1 y ′ , and D Λ ∗ , 1 , Σ − 1 c ( y ) = D Λ ♯ , Σ ,c ( y ′ ). Hence the circuit of Proposition 28.4 , preceded by NOT gates that write its input into fresh qubits and followed by the same gates, is the unitary circuit of the theorem, and a measurement of the register of y yields the integers b ( y ′ , e i ) for an √ element y ′ of Λ ♯ whose distribution is within statistical distance ε of D Λ ♯ , Σ ,c (Fact A.10(c) ). The sizes of C and of this circuit are at most (2 m + 1) q N ( m + 1 , 147 m 2 ) poly ( β ), where q = ⌈ 240 m 5 / 2 ⌉ , and the latter can be constructed in poly ( β ) steps per elementary operation, the measurements of C included (Construction B.1 ); hence the bounds follow as for part (a) .

### Retired 28.4

parent statement: Proposition 28.4. Proposition 28.4 (Sampling with a list decoder up to distance ϱ ) . Let the following be given, of at most β bits in total: the Gram matrices of b and ⟨· , ·⟩ on ( e i ) ; the numbers 1 ⟨ c, e i ⟩ for a point c ∈ Λ Q ; and rational numbers s 2 , 2 ≤ ϱ ≤ 1 and 0 < ε ≤ 1 2 with (Tr A ) 1 / 2 + ( 28 ln(2 /ε ) ∥ A ∥ ) 1 / 2 ≤ ϱ (8 π ) 1 / 2 s. (Width for radius ϱ ) 1 Let L = M Λ , with the number M of Construction B.1 for s 2 ⟨· , ·⟩ , s − 2 c , ε and, in place of β , an integer β 1 = poly ( β ) that bounds the total bit length of these data, and let C 0 and C be as in Construction 28.3 , where, for every coset of Λ in L , the circuit C 0 returns, with probability at least 1 − 2 − 8 ε 2 , the set of all elements z of this coset with b ( z, z ) ≤ ϱ 2 . Then the circuit of Construction B.1 for s 2 ⟨· , ·⟩ , s − 2 c , ε , β 1 and C maps | 0 ⟩ to within ε of X y ∈ Λ ∗ D Λ ∗ ,s,c ( y ) 1 / 2 | y ⟩⊗| 0 ⟩ , where y is represented by the integers ⟨ y, e i ⟩ ; the integers that a measurement of the register of y yields have poly( β ) bits. 180

Proof. By Lemma 7.1(b) we may assume that s = 1. The Gram matrix, the numbers ⟨ c, e i ⟩ and ε in Construction B.1 have poly ( β ) bits, so that log M ≤ poly ( β ); as |⟨ y − c, e i ⟩| ≤ M/ 2 for y in the set Q of Construction B.1 , the integers ⟨ y, e i ⟩ have poly ( β ) bits. The rational numbers ∥ z ∥ 2 can be compared exactly. Let δ = 2 − 8 ε 2 and x = 14 ln (2 /ε ); then x ≥ 14 ln 4 > 18, and Lemma 28.2 applies, by ( Width for radius ϱ ) . Let z ∈ L with b ( z, z ) < ϱ 2 and ∥ z ∥ < ∥ z − y ∥ for all y ∈ Λ \ 0. If C 0 returns the set of all z ′ ∈ z + Λ with b ( z ′ , z ′ ) ≤ ϱ 2 , then z is the only element of least norm of this set; hence P ( z ) ≥ 1 − δ , in the notation of Proposition B.2 . By Lemma 28.2(b) and (c) , the sum of ρ 1 / 2 ( z ) over the z ∈ L with b ( z, z ) ≥ ϱ 2 or with ∥ z − y ∥≤∥ z ∥ for some y ∈ Λ \ 0 is at most ( δ Λ + e − x ) ρ 1 / 2 ( L ). Moreover, by Lemma 28.2(a) , δ Λ ≤ e − x/ 4 = ( ε/ 2) 7 / 2 ≤ 2 − 5 ε 2 , e − x = ( ε/ 2) 14 ≤ 2 − 26 ε 2 . 1 Therefore δ C ≤ δ + δ Λ + e − x , and 2 δ C + 3 δ Λ ≤ ( 2 − 7 + 2 − 25 + 5 · 2 − 5 ) ε 2 < 1 4 ε 2 ≤ 16 ; in particular, δ Λ ≤ 1 3 and δ C ≤ 1 2 . The assertion follows from Proposition B.2 .

former consumers: 26.1

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-28_1

proof-28_2

proof-26_1

retire-28_4

target-26_1
