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

32.11 [paper new] Lemma 32.11. Lemma 32.11 (Embedding into ϱ ⊗ 1; following [ Kup05 , Section 8.1 and the proof of Proposition 9.1]) . If a G -register is in a state Φ that hides K with respect to ∆ , then the result 2 − n/ 2 P a ∈ G | a ⟩⊗ ∆( a )Φ of the embedding hides K with respect to ϱ ⊗ 1 .

32.13 [paper new] Definition 32.13. Definition 32.13 (Elementary abelian series; preparation circuits) . • An elementary abelian series of a finite 2-group Γ, of length ℓ ≥ 1 and with numbers of generators µ 1 , . . . , µ ℓ ≥ 1, consists of normal subgroups Γ = Γ 0 ⊇ Γ 1 ⊇· · · ⊇ Γ ℓ = 1 and of maps ϕ i : F µ i 2 → Γ i − 1 such that (Γ i − 1 / Γ i , ϕ i ) is an elementary abelian normal section of Γ with µ i generators, for 1 ≤ i ≤ ℓ ; it is central if all these normal sections are central. Thus an elementary abelian series is a normal series of Γ whose factors are elementary abelian 2-groups, together with generators of the factors. We put µ <i = µ 1 + · · · + µ i − 1 and µ Σ = µ 1 + · · · + µ ℓ . • The series is computable in time T , where T ≥ ℓ + µ Σ , if the elements of Γ are represented bijectively by the bit strings of some length n ≤ T , and products and inverses in Γ and the maps ϕ i can be computed in time T by deterministic algorithms whose descriptions have at most T bits. • For a subgroup H of Γ, a preparation circuit for H Γ i with error δ i is a unitary circuit on fresh qubits, among them a distinguished group register for Γ, that maps | 0 ⟩ to within δ i of a state that hides H Γ i with respect to ϱ ⊗ 1.

32.15 [paper new] Proposition 32.15. Proposition 32.15 (Generators from preparation circuits) . Let Γ have an elementary abelian series that is computable in time T , let H be a subgroup of Γ , and for 1 ≤ i ≤ ℓ let U i be a preparation circuit for H Γ i with error δ i . Then Algorithm 32.14 is a circuit that applies U i at most ¯ µ (1 + µ <i ) times, carries out poly ( T ) further elementary operations for each of these applications, has at most poly ( T ) qubits in use besides those of one preparation circuit, i (1 + µ <i ) δ i and returns at most µ Σ elements of Γ . With probability at least 1 − 2 − 4 − ¯ µ P they lie in H and generate it.

32.16 [paper new] Theorem 32.16. Theorem 32.16 (Stabilizers in 2-groups) . Let Γ be a finite 2 -group with an elementary abelian series, of length ℓ and with numbers of generators µ i , that is computable in time T , and U a unitary representation of Γ on a register. Let Prep be a unitary circuit that maps | 0 ⟩ to within ε 1 of Ψ ⊗| 0 ⟩ , where Ψ hides a subgroup H of Γ with respect to U ; let T also bound the sizes and the numbers of qubits of Prep and of a unitary circuit for the controlled action of U . Let the numbers w i and δ be as in one of the following two cases. (General) w i = µ i + d for all i , and δ = 2 (1 − d ) / 2 , for an integer 1 ≤ d ≤ T . (Central) The series is central, w i = µ i + 1 for all i , and δ = 0 . Put S = ¯ µ ℓ (1 + µ Σ ) w 2 w 3 · · · w ℓ , with the number ¯ µ of Algorithm 32.14 . There is a circuit that applies Prep at most S times, has size at most S poly ( T ) and space at most poly ( T ) , and returns at most µ Σ elements of Γ . With probability at least 1 − 2 − 4 −S ( ε 1 + δ ) they lie in H and generate it. The elementary operations of the circuit can be computed, in poly ( T ) steps each, from the choice of (General) or (Central) , from T , the length n of the bit strings, ℓ , the µ i , the w i and the given algorithms and circuits; if the given algorithms and circuits take further objects, of at most T bits in total, as input (Convention A.9 ) , then the circuit takes the same objects as input. In the case (Central) the preparation of a state that hides H Γ 1 follows the iteration of [ II24 , Lemma 2], for p = 2, in [ II24 , proof of Proposition 2].

32.4 [paper new] Lemma 32.4. Lemma 32.4 (Operations on states that hide a subgroup) . Let Φ hide the subgroup K of G with respect to ∆ . (a) For a homomorphism ι : G ′ → G the state Φ hides ι − 1 ( K ) with respect to ∆ ◦ ι . j K j (b) For j in a finite set let Φ j hide K j in G j with respect to ∆ j . Then N j Φ j hides Q j G j with respect to the representation ( g j ) j ↦ N j ∆ j ( g j ) . in Q (c) Let | ω ⟩ run through the computational basis of a register, let ∆ ω be representations of ω | α ω | 2 = 1 ; for every ω with α ω ̸ = 0 let Φ ω hide K G on the same space, and let P ω α ω | ω ⟩⊗ Φ ω hides K with respect to the representation with respect to ∆ ω . Then P P ω | ω ⟩⟨ ω | ⊗ ∆ ω . Then ∥ ΠΦ ∥ 2 = (d) Let E be a normal subgroup of G , and Π = | E | − 1 P u ∈ E ∆( u ) . | K ∩ E | / | E | , and ΠΦ / ∥ ΠΦ ∥ hides KE . 202

32.9 [paper new] Proposition 32.9. Proposition 32.9 (Conversion from K to KA ; for (a) see [ II24 , Lemma 2]) . Let ( A/A ′ , ϕ ) be an elementary abelian normal section of G with µ generators, and for j ≤ w let Φ j hide a subgroup K ⊇ A ′ of G with respect to ∆ j . (a) Let ( A/A ′ , ϕ ) be central, and w = µ + 1 . If phase estimation is applied to each register j Φ j , where η j denotes the contents of the µ qubits for the j -th register, and a of N nonzero y ( η ) ∈ ker η is computed into w fresh qubits, the result hides KA with respect to the representation controlled by y . (b) Let w = µ + d with an integer d ≥ 1 . If phase estimation is applied to each register, with η j as in (a) , the uniform superposition of the elements of ker η is prepared on w fresh qubits, and the inverse of phase estimation is applied to each register, the result is within 2 (1 − d ) / 2 of a state that hides KA with respect to the representation controlled by y . j Φ j hides K w in G w . We apply Lemma 32.5 to it,

35.3 [paper new] Proposition 35.3. Proposition 35.3 (The groups Γ( q ) and O( L ; q )) . In the situation of Definition 35.2 let ( q j ) j ≤ j 0 be an admissible chain, and q = q 0 . Put ℓ = j 0 + κ − 1 , q j 0 + i = 2 i +1 r for 0 ≤ i < κ , and Γ j = Γ( q j ) . (a) 1 ≤ D ≤ r 2 , and r ∩ c n = c r for integers c ≥ 1 . Every X ∈ n maps 2 κ N into itself, and induces the zero map on L/ 2 κ N if and only if X ∈ 2 κ n ; hence ¯ r acts faithfully on L/ 2 κ N . (b) The set Γ( q ) is a finite 2 -group of automorphisms of L/ 2 κ N , and the Γ j are normal subgroups of Γ 0 = Γ( q ) , with Γ ℓ = 1 . For j < ℓ the map X ↦ 1 + X induces an isomorphism of the F 2 -vector space q j / q j +1 onto Γ j / Γ j +1 . For j 0 = 0 we have gγg − 1 γ − 1 ∈ Γ j +1 for g ∈ Γ 0 and γ ∈ Γ j . (c) The set O( L ; q ) is a finite 2 -group, and its elements map N onto itself. The map h ↦ ¯ h of Theorem 33.7 (c) is an injective homomorphism of O( L ; q ) into Γ( q ) , and every class state of ( L, ψ ) , for Ω and the quotient map ψ : L → L/ 2 κ N as level structure, hides the image of this homomorphism with respect to the representation U of Definition 33.5 restricted to Γ( q ) . (d) If a subgroup q ′ of r satisfies ( 31.2 ) , then q ′ r +1 ⊆ 2 r . (e) If all sets Ω i are singletons, then p ↦ 1 − 2 p is a bijection of B Ω ( L, N ) onto O( L ; 2 r ) ; for p, p ′ ∈B Ω ( L, N ) the maps pp ′ , p − pp ′ and p + p ′ − pp ′ lie in B Ω ( L, N ) .

35.4 [paper new] Definition 35.4. Definition 35.4 (The series associated with an admissible chain) . In the situation of Proposition 35.3 let ( x t ) t ≤ D be a basis of r and ϵ t ∈{ 1 , 2 } such that the ϵ t x t form a basis of q , and let 2 D 2 = [ r : q ]. • An element 1 + X of Γ( q ) is represented by the integers 0 ≤ a t < 2 κ /ϵ t with t a t ϵ t ¯ x t , that is, by a string of κD − D 2 bits. X = P 215 • For j < j 0 let µ j ≥ 1 be an integer, and X j, 1 , . . . , X j,µ j elements of q j , possibly zero, whose classes span q j / q j +1 ; for j = j 0 + i < ℓ with i ≥ 0 let X j,t = 2 i +1 x t , for t ≤ D . t z t ¯ X j,t . For j < ℓ let ϕ j +1 ( z ) = 1 + P The series associated with the chain consists of the groups Γ j and these maps; the number of generators for ϕ j +1 is µ j if j < j 0 , and D if j 0 ≤ j < ℓ . For j < j 0 the number µ j of Definition 35.4 is the number denoted by µ j +1 in Definition 32.13 . As 2 r ⊆ q ⊆ r , elements x t and numbers ϵ t as in Definition 35.4 exist, and can be computed from the Smith normal form of the matrix of a basis of q with respect to a basis of r ; the strings are in bijection with the elements of Γ( q ). By Proposition 35.3(b) the series associated with the chain is an elementary abelian series of Γ( q ), which is central if j 0 = 0.

37.1 [paper new] Definition 37.1. Definition 37.1 (The decomposition r = c ⊕ b ) . Let N ⊆ L be a pair of rank r with an endomorphism structure Ωwhose sets are singletons, let r = n Ω , of rank D , and ˜ c = { X ∈ r : X r + r X ⊆ 2 r } , the preimage of the two-sided annihilator of the ring r / 2 r . Let µ b ≥ 1 be an integer with dim F 2 r / ˜ c ≤ µ b < D , and µ c = D − µ b . Let ( x t ) t ≤ µ c and ( x ′ t ) t ≤ µ b form a basis of r , with x t ∈ ˜ c for all t . Let c and b be the subgroups generated by the x t and by the x ′ t , respectively, and a ( i, j ) = 2 i c + 2 j b for integers i, j ≥ 0. Such a basis can be computed by linear algebra modulo 2 and the Smith normal form.

37.12 [paper new] Proposition 37.12. Proposition 37.12 (Conversion by the circuit W i ) . Let the w W registers of the circuit W i p Φ p , where either all Φ p hide ( H × H ) ∇ ( V 2 , V 3 ) ( first case ) , or all Φ p be in the state N hide HV 2 × HV 2 ( second case ) . Then W i maps this state to within 4 · 2 − d/ 2 of a state that o | o ⟩⟨ o | ⊗ ∆ ◦ ι o of Γ × Γ , where hides ( H × H ) ∇ ( V, V 1 ) with respect to the representation P p ∆ p . ∆= N

37.3 [paper new] Lemma 37.3. Lemma 37.3 (Normal sections of Γ) . (a) We have H ∩ Γ(4 r ) = 1 , rc + cr ⊆ 2 r , and 2 r a ( i, j ) + a ( i, j ) 2 r ⊆ 2 min( i +2 , j +1) r for i, j ≥ 0 . (b) Let i ≥ 1 . If i < κ and i ≤ j ≤ min ( i +2 , κ ) , then the groups Γ( a ( i +1 , j )) ⊆ Γ( a ( i, j )) t z t ¯ x t form a central elementary abelian normal section of Γ and the map ϕ ( z ) = 1+2 i P with µ c generators. If i ≤ j ≤ min ( i +1 , κ − 1) , then the groups Γ( a ( i, j +1)) ⊆ Γ( a ( i, j )) t z t ¯ x ′ t form a central elementary abelian normal section and the map ϕ ( z ) = 1 + 2 j P of Γ with µ b generators. (c) Let 3 ≤ i ≤ κ − 4 , and put V = Γ( a ( i, i + 2)) ⊇ V 1 = Γ(2 i +2 r ) ⊇ V 2 = Γ( a ( i + 2 , i + 4)) ⊇ V 3 = Γ(2 i +4 r ) . These are normal subgroups of Γ with H ∩ V = 1 ; the group V/V 1 lies in the center of Γ /V 1 , and V 2 /V 3 in that of Γ /V 3 . The map ϕ ( u ′ , u ′′ ) = 1 + 2 i P t u ′ t ¯ x t + 2 i +2 P t u ′′ t ¯ x ′ t , with the entries of u ′ and u ′′ in [0 , 16) and [0 , 4) , respectively, induces an isomorphism of the group S = ( Z / 16) µ c × ( Z / 4) µ b onto V/V 3 , under which 4( Z / 16) µ c × ( Z / 4) µ b corresponds to V 1 /V 3 , and 4( Z / 16) µ c × 0 to V 2 /V 3 .

37.8 [paper new] Lemma 37.8. Lemma 37.8 (Restriction to the diagonal) . Let 3 ≤ i ≤ κ − 4 , let V and V 1 be as in Lemma 37.3 (c) , and let Φ hide ( H × H ) ∇ ( V, V 1 ) with respect to a representation ∆ of Γ × Γ . Then Φ hides H Γ( a ( i + 1 , i + 2)) with respect to the representation γ ↦ ∆( γ, γ ) .

A.10 [paper new] Fact A.10. Fact A.10 (Reversible computation, by the method of [ Ben73 ]; rotations [ vMW12 , Theo- rem 4.3]) . (a) A function F on bit strings of a fixed length that a deterministic algorithm computes in time T , where T is at least this length and the bit length of a description of the algorithm, can be computed by a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩| 0 ⟩ to | t ⟩| F ( t ) ⟩| 0 ⟩ . If F is a bijection and F − 1 can be computed in time T as well, by an algorithm whose description has at most T bits, there is a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩ to | F ( t ) ⟩| 0 ⟩ . These circuits depend only on the algorithms, on the length of the bit string t and on T , and they can be constructed from these data in time poly( T ) . (b) A rotation of a qubit, or a phase shift, by the angle 2 πk/ 2 j , where the integer 0 ≤ k < 2 j is contained in a register, can be carried out within ε by a unitary circuit of size poly ( j, log (1 /ε )) . This circuit can be constructed from j and ⌈ log (1 /ε ) ⌉ in time poly( j, log(1 /ε )) . (c) If two unit vectors are within ε of each other, the outcome distributions of any measurement on them are within statistical distance ε of each other.

A.8 [paper new] Definition A.8. Definition A.8 (Circuits, algorithms, steps) . We fix a finite set of gates with algebraic entries, closed under inverses, that contains the NOT, Hadamard, controlled Hadamard, controlled-NOT and Toffoli gates and the gate diag (1 , 1 , 1 , e 2 π i / 16 ) and is universal in the following sense: for every n ≥ 1 the gates of the set, applied to n qubits, generate a subgroup of the unitary group of ( C 2 ) ⊗ n whose image in the projective unitary group is dense. • A circuit is a finite sequence of gates from this set and of measurements of single qubits in the computational basis; these gates and measurements are its elementary operations . It may have an input register , which contains a bit string and is used only as a control. It may have an output register ; the output of the circuit is then the outcome of a measurement of this register in the computational basis at the end. All qubits outside the input register start in the state | 0 ⟩ , and a measured qubit is afterward used only as a control. The size of a circuit is its number of elementary operations; a circuit without measurements is unitary ; and C ◦ is the unitary circuit obtained from a circuit C by omitting the measurements. • A quantum algorithm is a classical randomized algorithm on a random access machine that may construct circuits, execute them on fresh qubits and use the outcomes. A quantum algorithm is Las Vegas if it terminates with probability one and its output is always correct. The steps of a quantum algorithm are its bit operations, including those for the construction of the circuits, and the elementary operations of these circuits; its number of qubits is the largest number of qubits of these circuits. • Let β be an integer, and let a list of rational numbers of at most β bits each be given; the integer β and these numbers are called parameters . A uniform family of circuits assigns to every choice of the parameters a circuit that reads its input , of at most β bits, from its input register, and whose elementary operations are computed one after the other, in poly ( β ) steps each, by a fixed algorithm that is given the parameters. A uniform circuit with given parameters is the circuit that a uniform family of circuits assigns to these parameters; in a statement on uniform circuits the family does not depend on the values of the parameters. In contrast to a polynomial-time uniform family in the usual sense, which has one circuit for each input length, a uniform family of circuits is indexed by the parameters, and the 250 size of its circuits need not be polynomial in β . Quantum random access to classical or quantum memory is not among the elementary operations. As measured qubits are used only as controls, the outcomes of the measurements of C , together with the output of C , have the same joint distribution as the outcomes of a measurement of the same qubits and of the output register at the end of C ◦ (principle of deferred measurement). The bounds for quantum algorithms also hold, with other absolute constants, if the set of gates is replaced by the set that consists of the NOT, Hadamard, controlled-NOT and Toffoli gates and the gates diag (1 , i) and diag (1 , e 2 π i / 8 ). In fact, the inverses of these six gates and the controlled Hadamard gate are products of a bounded number of them; the proof of Fact A.10 applies to them; and the gate diag (1 , 1 , 1 , e 2 π i / 16 ), which is used only in the quantum Fourier transform of Definition 37.4 , can be replaced by a phase shift (see the paragraph after the proof of Theorem 37.13 ). Conversely, each of the six gates is a product of a bounded number of gates of the set fixed in Definition A.8 , applied to its qubits and one further qubit.

## Units under review · full current arguments, with the parent version of every change

### 37.13 (changed in this step)

title: Theorem 37.13

statement: Theorem 37.13 (Stabilizers in Γ(2 r )) . Let µ c , µ b and the basis of r be as in Definition 37.1 , let κ ≥ 7 , and let Γ = Γ(2 r ) have the series of Definition 35.4 for j 0 = 0 and this basis, of length ℓ = κ − 1 and with all numbers of generators equal to D . Let T , U , Prep , Ψ and ε 1 225 be as in Theorem 32.16 , for this series and the image H of O( L ; 2 r ) , and let 1 ≤ d ≤ T be an integer. Then the assertions of Theorem 32.16 hold with δ = 4 · 2 − d/ 2 , S = ¯ µ ℓ (1 + ℓD ) h, h = 2 ( D + 1) 8 w ⌊ ( κ − 5) / 2 ⌋ , W where w W = 6 µ c + 2 µ 2 b + (2 d + 4) µ b + 6 d ; the elementary operations of the circuit can be computed, in poly ( T ) steps each, from T , µ c , µ b , κ , d and the given algorithms and circuits.

uses: 32.11, 32.13, 32.15, 32.16, 32.4, 32.9, 35.3, 35.4, 37.1, 37.12, 37.3, 37.8, A.10, A.8

Proof. By Proposition 32.15 it suffices to construct, for 1 ≤ i ≤ ℓ, a preparation circuit U_i for HΓ(2^{i+1}r) that applies Prep at most h times, with error at most h(ε_1+δ), size at most h poly(T) and space at most poly(T). Step 1: preparation circuits. Here a preparation circuit for a subgroup K of Γ or of Γ×Γ is as in Definition 32.13, with K in place of HΓ_i and, for Γ×Γ, with Γ×Γ in place of Γ. We define recursively unitary circuits on fresh qubits: preparation circuits U(a), each ending with the embedding into ϱ⊗1 for Γ, and U_2(i), each ending with this embedding for Γ×Γ, whose group register is two group registers for Γ; inside a circuit the preparation circuits are applied successively. (1) U(2^κ r) applies Prep and then the embedding of U into ϱ⊗1 to its register. (2) If Γ(a)/Γ(a′) is a central elementary abelian normal section with µ generators, U(a) is obtained from U(a′) by conversion if it consists of µ+1 applications of U(a′), the operations of Proposition 32.9(a), and the embedding of the representation controlled by y into ϱ⊗1. (3) For i ∈ {κ−2, κ−3}, U(a(i,i+2)) is obtained from U(2^κ r) by successive conversions along 2^κ r, a(κ−1,κ), a(κ−2,κ), a(κ−2,κ−1), a(κ−3,κ−1), up to a(i,i+2); U_2(i) applies U(a(i,i+2)) twice and then, to the two distinguished group registers, the embedding of the representation of Lemma 32.4(b) into ϱ⊗1. (4) For 3 ≤ i ≤ κ−4, U_2(i) carries out w_W applications of U_2(i+2), then W_i, then applies to the distinguished group registers of these applications and the qubits of o the embedding of the representation of Proposition 37.12 into ϱ⊗1. (5) For these i, U(a(i,i+2)) carries out µ_c+1 applications of U_2(i), applies to their registers (on each, γ ∈ Γ acts as (γ,γ)) the operations of Proposition 32.9(a) for the normal section Γ(a(i,i+2))/Γ(a(i+1,i+2)), and then the embedding into ϱ⊗1 as in (2). (6) For 3 ≤ j ≤ κ−4, U(2^j r) is obtained from U(a(j,j+2)) by successive conversions along a(j,j+2), a(j,j+1), 2^j r; U(4r) from U(8r) by conversion; and for j ≥ κ−3, U(2^j r) from U(2^κ r) by successive conversions along 2^κ r, 2^{κ−1} r, …, 2^j r. All these normal sections are central (Lemma 37.3(b), Proposition 35.3(b)). Let U_i = U(2^{i+1} r).

Step 2: the prepared states. For each circuit let h′ and t′ be its numbers of applications of Prep and of the W_i; for U(2^κ r), h′ = 1 and t′ = 0. By induction on the recursion depth: t′ < h′; U(a) maps |0⟩ to within h′ε_1 + t′δ of a state hiding HΓ(a); and U_2(i) maps |0⟩ to within the same distance of a state hiding (H×H)∇(Γ(a(i,i+2)), Γ(2^{i+2}r)) if i ≤ κ−4, and HΓ(a(i,i+2)) × HΓ(a(i,i+2)) if i ≥ κ−3. As all operations are unitary, replacing the outputs of the applied preparation circuits by these states changes the result by at most the sum of their distances; for these states the assertions follow from Proposition 32.9(a), Lemma 32.4(b), Proposition 37.12 (with V_2 = Γ(a(i+2,i+4)), V_3 = Γ(2^{i+4}r)) and Lemma 37.8, each with Lemma 32.11. If a circuit carries out n′ ≥ 2 applications of a preparation circuit with values t″ < h″, then t′ ≤ n′t″ + 1 ≤ n′(h″−1) + 1 < n′h″ = h′.

Step 3: applications of Prep. Let p(i) be the number in U_2(i). Then p(i) ≤ 2(D+1)^4 for i ≥ κ−3 and p(i) = w_W p(i+2) for i ≤ κ−4, so p(i) ≤ 2(D+1)^4 w_W^{⌊(κ−2−i)/2⌋}. For 3 ≤ j ≤ κ−4 the number in U(2^j r) is (µ_b+1)^2(µ_c+1)p(j) ≤ (D+1)^3 p(j); for j = 2 there is a further factor D+1, and for j ≥ κ−3 it is at most (D+1)^3. Hence every U_i applies Prep at most h times.

Step 4: size and space. These are bounded as in the proof of Theorem 32.16: all representations except U act on group registers; the strings of Definition 35.4, for the basis of Definition 37.1, representing values of the maps ϕ of Lemma 37.3 consist of the bits of the argument and zeros, in positions depending only on µ_c, µ_b, κ and the normal section; the selection circuits have size poly(T), as w_W ≤ poly(T); every preparation circuit except U(2^κ r) applies at least two preparation circuits, so it contains fewer than 2h′ such applications; and the nesting depth is at most 2ℓ. Outside Prep and the circuit for the controlled action of U, the gate diag(1,1,1,e^{2πi/16}) of Definition A.8 and its inverse occur only in the quantum Fourier transforms and their inverses in the W_i. Replace each by a phase shift as in Fact A.10(b), so accurate that each W_i changes by at most 2^{−d}/h. Then the error of U_i is at most h′ε_1 + t′(δ + 2^{−d}/h) ≤ h(ε_1+δ), as t′ < h′ ≤ h and 2^{−d} ≤ δ, and W_i has size poly(T), as log h ≤ poly(T).

parent dependencies: 32.11, 32.13, 32.15, 32.16, 32.4, 32.9, 35.3, 35.4, 37.1, 37.12, 37.3, 37.8, A.10, A.8

parent contract: Theorem 37.13. Theorem 37.13 (Stabilizers in Γ(2 r )) . Let µ c , µ b and the basis of r be as in Definition 37.1 , let κ ≥ 7 , and let Γ = Γ(2 r ) have the series of Definition 35.4 for j 0 = 0 and this basis, of length ℓ = κ − 1 and with all numbers of generators equal to D . Let T , U , Prep , Ψ and ε 1 225 be as in Theorem 32.16 , for this series and the image H of O( L ; 2 r ) , and let 1 ≤ d ≤ T be an integer. Then the assertions of Theorem 32.16 hold with δ = 4 · 2 − d/ 2 , S = ¯ µ ℓ (1 + ℓD ) h, h = 2 ( D + 1) 8 w ⌊ ( κ − 5) / 2 ⌋ , W where w W = 6 µ c + 2 µ 2 b + (2 d + 4) µ b + 6 d ; the elementary operations of the circuit can be computed, in poly ( T ) steps each, from T , µ c , µ b , κ , d and the given algorithms and circuits.

parent proof:

Proof. By Proposition 32.15 it suffices to construct, for 1 ≤ i ≤ ℓ , a preparation circuit U i for H Γ(2 i +1 r ) that applies Prep at most h times and has an error of at most h ( ε 1 + δ ), size at most h poly( T ) and space at most poly( T ). Step 1: preparation circuits. In this proof a preparation circuit for a subgroup K of Γ or of Γ × Γ is defined as in Definition 32.13 , with K in place of H Γ i and, for a subgroup of Γ × Γ, with Γ × Γ in place of Γ. We define by recursion unitary circuits on fresh qubits: the preparation circuits U ( a ), each of which ends with the embedding into ϱ ⊗ 1 for Γ, and the preparation circuits U 2 ( i ), each of which ends with this embedding for Γ × Γ, whose group register consists of two group registers for Γ. Within each circuit the preparation circuits are applied one after the other. (1) U (2 κ r ) applies Prep and then, to its register, the embedding of U into ϱ ⊗ 1. (2) If Γ( a ) / Γ( a ′ ) is a central elementary abelian normal section with µ generators, then U ( a ) is obtained from U ( a ′ ) by conversion if it consists of µ + 1 applications of U ( a ′ ), of the operations of Proposition 32.9(a) , and of the embedding of the representation controlled by y into ϱ ⊗ 1. (3) For i ∈{ κ − 2 , κ − 3 } , U ( a ( i, i + 2)) is obtained from U (2 κ r ) by successive conversions along the sequence 2 κ r , a ( κ − 1 , κ ), a ( κ − 2 , κ ), a ( κ − 2 , κ − 1), a ( κ − 3 , κ − 1), up to the term a ( i, i + 2), and U 2 ( i ) applies U ( a ( i, i + 2)) twice and then, to the two distinguished group registers, the embedding of the representation of Lemma 32.4(b) into ϱ ⊗ 1. (4) For 3 ≤ i ≤ κ − 4, U 2 ( i ) carries out w W applications of U 2 ( i + 2), then the circuit W i , and then applies, to the distinguished group registers of these applications and the qubits of o , the embedding of the representation of Proposition 37.12 into ϱ ⊗ 1. (5) For these i , U ( a ( i, i + 2)) carries out µ c + 1 applications of U 2 ( i ), then applies to their registers, on each of which γ ∈ Γ acts as ( γ, γ ), the operations of Proposition 32.9(a) for the normal section Γ( a ( i, i + 2)) / Γ( a ( i + 1 , i + 2)), and then applies the embedding into ϱ ⊗ 1 as in (2) . (6) For 3 ≤ j ≤ κ − 4, U (2 j r ) is obtained from U ( a ( j, j + 2)) by successive conversions along the sequence a ( j, j + 2), a ( j, j + 1), 2 j r ; U (4 r ) is obtained from U (8 r ) by conversion; and for j ≥ κ − 3, U (2 j r ) is obtained from U (2 κ r ) by successive conversions along the sequence 2 κ r , 2 κ − 1 r , . . . , 2 j r . All these normal sections are central, by Lemma 37.3(b) and Proposition 35.3(b) . Let U i = U (2 i +1 r ). Step 2: the prepared states. For each of these circuits let h ′ be the number of its applications of Prep , and t ′ that of its applications of the circuits W i . For U (2 κ r ) we have h ′ = 1 and t ′ = 0. We show by induction on the depth of the recursion that t ′ < h ′ ; that U ( a ) maps | 0 ⟩ to within h ′ ε 1 + t ′ δ of a state that hides H Γ( a ); and that U 2 ( i ) maps | 0 ⟩ to within the same distance of a state that hides ( H × H ) ∇ ( Γ( a ( i, i + 2)) , Γ(2 i +2 r ) ) if i ≤ κ − 4, and of a 226 state that hides H Γ( a ( i, i + 2)) × H Γ( a ( i, i + 2)) if i ≥ κ − 3. All operations are unitary; hence the results of the preparation circuits that a circuit applies may be replaced by these states, which changes the result by at most the sum of their distances. For these states the assertions follow from Proposition 32.9(a) , Lemma 32.4(b) , Proposition 37.12 , where V 2 = Γ( a ( i +2 , i +4)) and V 3 = Γ(2 i +4 r ), and Lemma 37.8 , each combined with Lemma 32.11 . If a circuit carries out n ′ ≥ 2 applications of a preparation circuit for which t ′ and h ′ have the values t ′′ and h ′′ , with t ′′ < h ′′ , then t ′ ≤ n ′ t ′′ + 1 ≤ n ′ ( h ′′ − 1) + 1 < n ′ h ′′ = h ′ . Step 3: the number of applications of Prep . Let p ( i ) be the number of applications of Prep in U 2 ( i ). Then p ( i ) ≤ 2 ( D + 1) 4 for i ≥ κ − 3, and p ( i ) = w W p ( i + 2) for i ≤ κ − 4; hence p ( i ) ≤ 2 ( D + 1) 4 w ⌊ ( κ − 2 − i ) / 2 ⌋ . For 3 ≤ j ≤ κ − 4 the number of applications of Prep in W U (2 j r ) is ( µ b + 1) 2 ( µ c + 1) p ( j ) ≤ ( D + 1) 3 p ( j ); for j = 2 there is a further factor D + 1, and for j ≥ κ − 3 the number is at most ( D + 1) 3 . Hence every U i applies Prep at most h times. Step 4: size and space. The size and the space are bounded as in the proof of Theorem 32.16 : all representations except U act on group registers; the strings of Definition 35.4 , for the basis of Definition 37.1 , that represent the values of the maps ϕ of Lemma 37.3 consist of the bits of the argument and of zeros, in positions that depend only on µ c , µ b , κ and the normal section; the selection circuits have size poly ( T ), as w W ≤ poly ( T ); every preparation circuit except U (2 κ r ) applies at least two preparation circuits, so that there are fewer than 2 h ′ applications of preparation circuits in it; and the preparation circuits are nested to a depth of at most 2 ℓ . Outside Prep and the circuit for the controlled action of U , the gate diag (1 , 1 , 1 , e 2 π i / 16 ) of Definition A.8 and its inverse occur only in the quantum Fourier transforms and their inverses in the circuits W i . The circuit of Theorem 37.13 retains the stated properties if each of these gates is replaced by a phase shift as in Fact A.10(b) , with an error so small that each W i changes by at most 2 − d /h . In fact, in the notation of the proof, the error of U i is then at most h ′ ε 1 + t ′ ( δ + 2 − d /h ) ≤ h ( ε 1 + δ ), as t ′ < h ′ ≤ h and 2 − d ≤ δ ; and the size of W i is at most poly( T ), as log h ≤ poly( T ).

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-37_13
