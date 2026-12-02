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

15.9 [paper new] Lemma 15.9. Lemma 15.9 (Properties of integral forms) . Let ϕ be a totally positive definite integral form on ( M, h ) . (a) Slopes. Let Y ̸ = 0 be a sublattice, and Ω v real numbers with ϕ v ≤ e Ω v h v on Y v , for all v . Then deg ϕ Y ≤ 0 and 2 µ ( Y ) ≤ mean v Ω v . In particular 2 µ max ( M ) ≤ ln ∥ ϕ ∥ h . (b) Products and restrictions. For an integral form ϕ ′ on ( M ′ , h ′ ) the forms ϕ ⊗ ϕ ′ on M ⊗ M ′ and ∧ g ϕ on ∧ g M are integral forms, of operator norms at most ∥ ϕ ∥ h ∥ ϕ ′ ∥ h ′ and ∥ ϕ ∥ g h , respectively; the restriction of ϕ to a sublattice is an integral form.

16.4 [paper new] Lemma 16.4. Lemma 16.4 (The number M ) . For every C the following holds if C M is sufficiently large. (a) ln M ≥ C ( L + c Q ) , M ≥ m c and ln D ≤ 2 ln M . (b) c ( D ) + c ϕ + c Q ≤ (ln M ) 2 , and ηM 1 / 4 ≥ δ 3 (ln M ) 4 .

16.9 [paper new] Lemma 16.9. Lemma 16.9 (Estimates for the second stage) . Let A ≥ A ∗ , let H satisfy ( Shape bound ) for g a g ω g ̸ = 0 A and p , and let numbers γ g ( i ) satisfy ( 16.10 ) . Suppose that, for all shapes ν = P with a δ = 0 and with l ≤ D columns, (i) if l > 1 g γ g ( a g ) , the sum over the g with a g > 0 ; 2 D , then H ′ ( ν ) ≤ 3 + P (ii) if l ≤ 1 2 D , then H ′ ( ν ) ≤ 1 2 H l ( λ )+ ϑ 0 + z ( l ) for some shape λ ≤ 2 ν , where H l ( λ ) = H ′ ( λ ) if λ ◦ has more than l columns, and H l ( λ ) = H ( λ ) otherwise. Then H ′ satisfies ( Shape bound ) for ¯ A = (1 − 1 4 τ ) A and p .

17.12 [paper new] Construction 17.12. Construction 17.12 (First stage: forms on the L m,g ) . Input: a chain W of saturated submodules from 0 to U , with p = p W ; a rational number A ≥ A ∗ ; majorized forms as in (Rank one) for 1 ≤ k ≤ D ; and a family C of majorized forms as in Definition 17.11 . For 0 < g < δ let G g ( i ) = C ( i ω g ) if i ≤ M . For g = 1 , . . . , δ − 1 and m = M +2 , M +4 , . . . , D let G g ( m − 1) be the product of G g ( m − 2) and C ( ω g ), and execute the improvement procedure (Construction 22.16 ) for j = 1 2 m and the following input: 1. on L m,g , the product of G g ( m − 2) and C (2 ω g ); 2. on L ν ( α ) , α ∈P j , with a = α 1 , the product G g ( m − a ) ⊗G g ( m − a ) ⊗C ( λ − ( α )) ⊗C ( λ + ( α )); (17.4) 3. the number e Ω sum ≃ e y for y = B g ( m ) − c Q − 2, with B g as in ( 16.8 ). If the improvement procedure returns a saturated submodule W , return W ; otherwise let G g ( m ) be the majorized form that it returns. At the end return all G g ( i ), i ≤ D .

17.13 [paper new] Construction 17.13. Construction 17.13 (Second stage: forms on all L ν ) . Input: the family C and the majorized forms of (Rank one) in the input of the first stage, and forms G g ( i ) that the first stage returns. Output: the family C ′ , as in Definition 17.11 , that is defined as follows. g a g ω g with a δ = 0 and with more than 1 2 D and at most D 1. For a shape ν = P columns, C ′ ( ν ) is the majorized form that Lemma 17.4 computes from the product of the G g ( a g ), for the least power of two s ′ ≥ 4 s , where s is the bound of this product (Definition 17.5 ). 2. For l = 1 2 D, 1 2 D − 1 , . . . , 1 and every shape ν with a δ = 0 and with l columns, C ′ ( ν ) is the majorized form of (Square root) , where the given form on L λ is C ′ ( λ ) if λ ◦ has more than l columns, and C ( λ ) otherwise.

17.14 [paper new] Proposition 17.14. Proposition 17.14 (The two stages) . In Construction 17.12 let C satisfy ( Shape bound ) for A and p = p W , where A ≥ A ∗ . For every sampling oracle and every rank-two oracle, every output is (i) a nonzero proper term W of the canonical filtration of U with deg W > p (rk W ) , or (ii) a list of majorized forms G g ( i ) such that the logarithms γ g ( i ) of their bounds satisfy ( 16.10 ) ; then the family of Construction 17.13 satisfies ( Shape bound ) for (1 − 1 4 τ ) A and p . In every execution of the improvement procedure within Construction 17.12 , Ω in − Ω sum ≤ A + c (2) + c Q + 2 , where Ω in is the logarithm of the bound of the form in part 1 of Construction 17.12 . 111

17.15 [paper new] Construction 17.15. Construction 17.15 (The algorithm Approx) . 1. Initialization. Let W = { 0 , U } . Compute the least integer b ≥ 1 such that the form ϕ 0 = b h is O -valued on U , the number A 0 ≃ max { 1 , ln b − 2 µ ( U ) } , and the majorized forms of (Rank one) for 1 ≤ k ≤ D . For a shape ν ̸ = 0 with a δ = 0 and at most D i ∧ c i ϕ 0 columns, of lengths c i , let C ( ν ) = ( ϕ ν , sT, s ), where ϕ ν is the restriction of N to L ν and s ≃ rk L ν · exp(2 p W ( ν ) + A 0 f ( ν )). 2. Outer iterations. Let A = A 0 . As long as A > A ∗ , execute the following outer iteration : execute the first stage for W , A and C ; as long as it returns a saturated submodule, add this submodule to W and execute the first stage again; then replace C by the family of Construction 17.13 , and A by max { A ∗ , (1 − 1 4 τ ) A } . 3. Output. Let ( ϕ g , s g T, s g ) = C ( m c ω g ) and ( F, ah, a ) = C ( ω 1 ). Return W , m = m c , the ϕ g , F and a .

17.16 [paper new] Theorem 17.16. Theorem 17.16 (The algorithm Approx with a rank-two oracle) . For every sampling oracle and every rank-two oracle, every terminating execution of Construction 17.15 returns objects as described in (a) to (c) of Theorem 14.1 , and (17.5) ln a ≤ 2 p W (1) + 1 + 4 ϑ 0 + C c δ 2 . In every execution there are at most Cδ 2 log (2 β/η ) outer iterations, for an input of at most β bits, and at most δ − 1 executions of the first stage return saturated submodules; and D satisfies ( 16.4 ) . 112

17.2 [paper new] Lemma 17.2. Lemma 17.2 (Elementary properties of majorized forms) . Let ( ϕ, G, s ) be a majorized form on (Σ , T, P ) , and let Ω= ln s . (a) We have ϕ ≤ G and ∥ ϕ v ∥ P ≤ e Ω . If P v is an orbit of a compact group that acts irreducibly on Σ v ⊗ C and preserves the Hermitian form T v ( x, ¯ y ) , then G ′ ≤∥ G ′ ∥ P rk Σ · T v for all positive semidefinite forms G ′ on Σ v ; in particular G v ≤ s rk Σ · T v . (b) If Y is a saturated rank-one submodule of Σ such that, for every v , the space Y v is spanned by a real element of P v , then 2 deg T Y ≤ Ω . (c) Let ( ϕ ′ , G ′ , s ′ ) be a majorized form on (Σ ′ , T ′ , P ′ ) , and Ξ a saturated submodule of Σ ⊗ Σ ′ , with the induced metric and with norming sets whose elements are of the form p ⊗ p ′ with p ∈ P v , p ′ ∈ P ′ v . Then the restrictions of ϕ ⊗ ϕ ′ and G ⊗ G ′ to Ξ , together with the number ss ′ , constitute a majorized form on Ξ . (d) If ϕ ′ is an integral form on Σ with ϕ ′ ≤ x T , and s ′ > 0 is a rational number with s ′ ≥ x rk Σ , then ( ϕ ′ , s ′ T, s ′ ) is a majorized form. (e) For a functional y , a metric G ′ and c > 0 we have Tr (( G ′ + c y 2 ) − 1 y 2 ) ≤ 1 /c at every place, where y 2 is the form y ( x ) y ( x ′ ) . If ( G 1 , s 1 ) satisfies ( 17.1 ) for a metric K 1 , and c i ∥ y i,v ∥ 2 P ≤ s i for functionals y i on Σ E and rational c i , s i > 0 , 1 < i ≤ l , then i> 1 c i y 2 i> 1 c i y 2 i . ( l G 1 + l P i , l P i ≥ 1 s i ) satisfies ( 17.1 ) for every metric K ≤ K 1 + P

17.4 [paper new] Lemma 17.4. Lemma 17.4 (Majorized forms of bounded bit length) . Let ( ϕ, G, s ) be a majorized form on (Σ , T, P ) whose norming sets P v are orbits as in Lemma 17.2 (a) , let (Σ , T ) be given by at most β Σ bits, and let s ′ ≥ 4 s be a power of two. A metric G ′ such that ( ϕ, G ′ , s ′ ) is a majorized form of at most ( β Σ + | log s | + | log s ′ | ) C bits can be computed in polynomial time.

17.6 [paper new] Convention 17.6. Convention 17.6 (Powers of two) . For a real number B > 0 that is given by a formula, we write x ≃ B if x is the following power of two in [ B, 4 B ]: a rational number ˜ B ∈ [ B, 2 B ] is computed from the parameters of the formula, by a fixed algorithm, and x is the least power of two with x ≥ ˜ B . A statement in which x ≃ B occurs holds for every power of two x ∈ [ B, 4 B ]. The number x depends only on the parameters that occur in the formula; | log x | ≤| log B | + 2; and x is an integer if B ≥ 1.

17.7 [paper new] Definition 17.7. Definition 17.7 (The metrics g r,t ; rank-two oracles) . For a power of two r and t ∈ E let g r,t = r ( z 1 − tz 2 ) 2 + z 2 2 /r , a metric on O 2 in the coordinates z 1 , z 2 ; its Gram determinant is one at every place. Let a 0 ≃ C a Θ 0 ( N ) 4 , for the absolute constant C a ≥ 6 of Proposition 23.5 . A rank-two oracle over O returns, for every lattice ( O 2 , g ) with g = g r,t and every number κ ≥ 0 for which e 2 κ is a power of two, a symmetric form on E 2 or a saturated rank-one 108 submodule of O 2 ; the answer may be random, and may depend on all that precedes the call. An answer is correct if it has one of the following properties. (Form) It is an integral form h on O 2 with 1 3 g ≤ h ≤ a 0 e 2 κ g . (Rank-one submodule) It is a saturated rank-one submodule ℓ of ( O 2 , g ) with deg ℓ> κ . A rank-two oracle is correct if all its answers are correct. A rank-two algorithm over O is a Las Vegas algorithm with a sampling oracle (Convention 17.8 ) that, given a lattice ( O 2 , g r,t ) and a number κ , returns a correct answer. In contrast to the oracles for modules of rank two in [ LPMSW19 ], a rank-two oracle is not required to return a short vector. For the order in which C a and the other constants are chosen see Remark 23.7 . By ( 10.2 ) the lattices ( O 2 , g r,t ) have degree 0. By Lemma 15.9(a) , 2 deg ℓ ≤ ln ∥ h ∥ g for every saturated rank-one submodule ℓ and every integral form h .

17.9 [paper new] Proposition 17.9. Proposition 17.9 (Properties of majorized forms) . Let the norming sets of the lattices L ν = L ν ( U ) consist of the unit flag vectors, and let one computes be understood as in Convention 17.8 . (Weak duality) The logarithm of the bound of a majorized form on L m,g , 0 < g < δ , is at least 2 m deg W for every saturated submodule W of rank g of U ; in particular, it is at least 2 m d U ( g ) . (Product) The product of majorized forms with bounds e Ω on L ν and e Ω ′ on L ν ′ is a majorized form on L ν + ν ′ with bound e Ω+Ω ′ . (Rank one) For k ≥ 1 one computes a majorized form on ( ∧ δ U ) ⊗ k with bound at most exp(2 k deg U + c ϕ ) . 109 (Square root) For a shape ν with l ≥ 1 columns there are finitely many shapes λ ≤ 2 ν , with at most 2 l columns, such that from one majorized form on each L λ , with bounds at most e Ω , one computes a majorized form ( F, sT, s ) on L ν with 3 ln s ≤ 1 (17.2) 10 s T ≤ rk( L ν ) F ≤ s T, 2 Ω+ ϑ 0 + z ( l ) . (Improvement) For every D ≥ 4 there is a number c Q = O ( log 2 N + δ 2 + log log D ) that depends on N , δ and D only, with the following property. Let 0 < g < δ and 4 ≤ m = 2 j ≤ D , and let w α > 0 , α ∈P j , be the numbers of Definition 21.10 . Let a majorized form on L m,g , majorized forms with bounds e Ω α on the L ν ( α ) , α ∈P j , and a number Ω sum be given, where e Ω sum is a power of two and X (17.3) 2 Ω α ) ≤ exp Ω sum . α ∈P j w α exp( 1 For every sampling oracle and every rank-two oracle, every output of the improvement procedure (Construction 22.16 ) is a majorized form on L m,g , computed by Lemma 17.4 , with bound at most exp (Ω sum + c Q ) , or a saturated submodule W of rank g of U with 2 m deg W ≥ Ω sum . The numbers w α depend on δ , g , m and α only, and they satisfy the inequalities ( 16.5 ) if m ≥ 2 δ 2 .

19.2 [paper new] Lemma 19.2. Lemma 19.2 (Samples of O -valued functionals) . Let ϕ be an integral form on Σ , ε ∈{ 1 4 , 1 8 } , v Tr( S − 1 v ϕ v ) ≤ 2 − 6 and c a family of functionals, both defined over E . S a metric with P (a) The map χ ↦ tr ◦ χ identifies Σ ∨ with Hom ( O ♯ Σ , Z ) , and (4 tr ◦ ϕ, tr ◦ S, tr ◦ c, ε ) , on a Z -basis of O ♯ Σ , is a sampling instance (Definition 9.5 ) of rank N rk Σ , with Tr( S − 1 b ) ≤ 2 − 4 for b = 4 tr ◦ ϕ . √ (b) For χ ∼D Σ ∨ , S,c , v ∈ V , z ∈ Σ v ⊗ C and x ≥ 1 we have | ( χ v − c v )( z ) | 2 ≤ x N S v ( z, ¯ z ) , except with probability at most 5 e − x .

19.3 [paper new] Proposition 19.3. Proposition 19.3 (Randomized rounding) . Let ( ϕ, G, s ) be a majorized form on (Σ , T, P ) , Σ ̸ = 0 , and c a functional on Σ E . Let ι be an injective E -linear map from Hom E (Σ E , E ) to the space of symmetric forms on an E -vector space X of finite dimension, and let A be a symmetric form on X that is positive definite at every place. Let ε ι > 0 and m Z ≥ 1 be numbers such that for every v there is a set Z v ⊆ P v of at most m Z elements with ± ι v ( u ) ≤ ε ι max z ∈ Z v | u ( z ) | · A v ( u ∈ Σ ∗ (19.3) v ) , and let ϱ ≥ Θ 0 ( N, m Z ) ε ι s 1 / 2 be rational. One computes (Convention 17.8 ) a χ ∈ Σ ∨ with ± ι ( χ − c ) ≤ ϱA . If the sampling oracle is Gaussian, the expected number of calls to it is at most two.

19.5 [paper new] Lemma 19.5. Lemma 19.5 (Randomized rounding along a filtration) . For a filtered space of forms on Σ let B = { α : α − ≤ α ≤ α + } be an interval of A , let m Z ≥ # Z α,v for all α ∈B and v ∈ V , and for α ∈B let a majorized form with bound e Ω α on Σ α and a rational ϱ α ≥ Θ 0 ( N, m Z ) ε α e Ω α / 2 be given. With # B randomized roundings one computes (Convention 17.8 ) , for F ∗ ∈S ≥ α − , an O -valued F ∈S ≥ α − and an F e ∈S ≥ α − with X ( v ∈ V ) . F − F ∗ − F e ∈S >α + , ∥ F e ∥ v ≤ 2 α ∈B ϱ α

19.6 [paper new] Corollary 19.6. Corollary 19.6 (The square-root step) . For a filtered space of forms on Σ let majorized α ϱ α be forms and numbers ϱ α as in Lemma 19.5 be given for all α ∈A , and let X ≥ 16 P rational. One computes (Convention 17.8 ) an integral form F on Σ with 3 4 X T ≤ F ≤ 5 4 X T .

19.7 [paper new] Proposition 19.7. Proposition 19.7 (An integral form on a lattice of rank one) . Let ( L, h ) be a lattice of rank one over O whose metric is defined over E . With a sampling oracle one computes (Convention 17.8 ) an integral form ϕ on L and a rational s with ϕ ≤ s h and ln s ≤ 2 deg L + c ϕ , where c ϕ = 2 ln Θ 0 ( N ) + 12 . In particular, ( ϕ, sh, s ) is a majorized form for every choice of norming sets on L .

21.14 [paper new] Proposition 21.14. Proposition 21.14 (The square-root step on the L ν ) . There is an absolute constant C z for which (Square root) of Proposition 17.9 holds, with the shapes λ = λ ( α ) , α ∈A ( ν, ν ) , of Definition 20.14 .

22.10 [paper new] Construction 22.10. Construction 22.10 (Improvement step) . Input: majorized forms as in Definition 22.5 ; a rank-two oracle. 1. Compute the numbers λ , I , k , the form q , the functional χ and the metric G of Proposition 22.6 . Let Φ ′ = 2 7 N G and J = Σ E ; the notation of Definition 22.7 refers to (Σ , q, χ, k , r, Φ ′ ). 2. Execute the following trial repeatedly, until an output is returned: (a) Call the sampling oracle on the sampling instance of Lemma 19.2 for the integral form q + χ 2 , the metric Φ, the center 0 and ε = 1 8 ; replace the answer ξ by the element of ξ + O χ for which the coordinates of t ( ξ ) lie in ( − 1 2 , 1 2 ]. (b) Test whether ± ι 0 ( ξ ◦ ) ≤ Θ λ 1 / 2 T ′ ; if not, the trial ends. (c) Call the rank-two oracle on the lattice ( O 2 , ˜ g ) and the number κ , where ˜ g = g r, ˜ t and ˜ t is the number of Lemma 22.1 for r and t ( ξ ). Test whether its answer has one of the properties (Form) and (Rank-one submodule) of Definition 17.7 ; if not, the trial ends. (d) If the answer is a form h : apply Lemma 17.4 , with s ′ = Θ − 2 s , to the majorized form of Proposition 22.8(a) , with h ◦ f in place of F , for ( G K , s K ) = ( G, Θ λ ), a = 3 2 a 0 Θ 4 , Υ ′ = Θ λ 1 / 2 , Υ = 5 4 I and Υ ′′ = 3 r Θ 2 λ , and return the resulting majorized form (Definition 17.5 ). 140 (e) If the answer is a saturated rank-one submodule ℓ , let z ℓ ∈ E be the number with ( z ℓ , 1) ∈ ℓ E . Replace J by J ∩ ker ( ξ − z ℓ χ ). If dim J ≥ 2, the trial ends. If dim J ≤ 1, let Y = Σ ∩ J . If Y = c y 0 is a saturated rank-one submodule with 2 deg T Y ≥ Ω, and R α ( y 0 ⊗ y 0 ) = 0 for all α ∈P j , return the saturated submodule W with Y = ( ∧ g W ) ⊗ m ; otherwise let J = Σ E . The number z ℓ exists, because the saturated rank-one submodule that contains (1 , 0) has degree − 1 2 ln r < 0 with respect to ˜ g . The space J is given by the HNF basis of Σ ∩ J .

22.11 [paper new] Proposition 22.11. Proposition 22.11 (Properties of the improvement step) . Let an input of an improvement step be given (Definition 22.5 ) . For every sampling oracle and every rank-two oracle, every output of Construction 22.10 is a saturated submodule W of rank g of U with 2 m deg W ≥ Ω , or a majorized form on Σ , computed by Lemma 17.4 , with the bound Θ − 2 s . If the sampling oracle is Gaussian and the rank-two oracle is correct, the expected number of trials is at most 16 rk Σ . In the following lemmas the notation is that of an arbitrary execution of Construction 22.10 on an input as in Definition 22.5 , and 2(a) to 2(e) refer to the parts of a trial. Let κ ′ = κ − 1 k ′ 2 = 2 H ′ = q + 2 χ 2 / k ′ 2 . 2 ln 3 2 , 9 r Θ 4 = I 2 e 2 κ ′ / Υ ′′ , As e 2 κ = Θ 4 ≥ 3 2 , we have κ ′ ≥ 0; as r = Θ 11 , we have k ′ ≤ k , hence H ′ ≥ K .

22.12 [paper new] Lemma 22.12. Lemma 22.12 (Properties of the samples) . (a) The tuple (Σ , q, χ, k , r, Φ ′ ) has the prop- erties of Definition 22.7 . Moreover ∥ Φ ′ v ∥ P ≤ 2 7 N Θ λ and Φ ′ v ( u, u ) ≤ 1 / ( Nr 2 ) . (b) In every execution the call in 2(a) is made on a sampling instance of Lemma 19.2 whose discrete Gaussian is D . (c) For ξ ∼D we have ± ι 0 ( ξ ◦ ) ≤ Θ λ 1 / 2 T ′ , except with probability at most 2 − 4 . (d) Let the sampling oracle be Gaussian, and consider an event that is determined by ξ ◦ , the degrees of the saturated rank-one submodules of ( O 2 , g ξ ) and the restriction of ξ to Γ . Its probability for the ξ of a trial, conditionally on the history, exceeds its probability for ξ ∼D by at most 1 8 .

22.16 [paper new] Construction 22.16. Construction 22.16 (Improvement procedure) . Input: a rank-two oracle, majorized forms on Σ = L m,g and on the Σ α , α ∈P j , and a number Ω sum , as in (Improvement) . 1. Let ( ϕ, G Σ , s ) be the majorized form that Lemma 17.4 computes from the given majorized form on Σ, for the least power of two s that is at least four times the given bound (Definition 17.5 ). 2. While s > Θ 22 e Ω sum : execute the improvement step, Construction 22.10 , for ( ϕ, G Σ , s ); if it returns a saturated submodule, return this submodule; otherwise replace ( ϕ, G Σ , s ) by the majorized form that it returns. 3. Return ( ϕ, G Σ , s ).

22.18 [paper new] Lemma 22.18. Lemma 22.18 (Random low-rank approximation modulo S e ∗ ) . Let b > 0 be rational, B ∈S with 0 ≤ B ≤ b T , and n s ≃ Θ 1 / 4 . One computes, without calls to the oracles and with an expected number of at most two iterations, functionals f i on Σ E , i ≤ n s , such that 1 P A = n s i f 2 i satisfies ( v ∈ V ) . ∥ A v ∥ P ≤ n s b, ∥ pr ∗ ( B − A ) ∥ v ≤ 2 − 5 b The bit length of each f i is bounded by a polynomial in the bit lengths of (Σ , T ) and b that does not depend on B . The use of random signs in the proof is standard, as in constructions of Johnson– Lindenstrauss embeddings.

22.19 [paper new] Proposition 22.19. Proposition 22.19 (The metrics K and G ) . Let λ > 0 be rational, F ∈S be O -valued, and Ψ , K 0 ∈S with F + Ψ − K 0 ∈S e ∗ and 1 2 λT ≤ K 0 ≤ 2 λT . Let λ 0 = 2 − 4 λ/ rk Σ . For every α ∈P j with | α | ≥ e ∗ let a majorized form on Σ α with the bound s α and a rational α ϱ α ≥ Θ 1 / 2 ε α s 1 / 2 be given, with 2 P ϱ α ≤ λ 0 . One computes (Convention 17.8 ) an O -valued F ′ ∈ F + S e ∗ such that K = F ′ + Ψ is a metric with K ≥ λ 0 T and K − K 0 ∈S e ∗ , and a metric G such that ( G, Θ λ ) satisfies ( 17.1 ) for K .

22.4 [paper new] Theorem 22.4. Theorem 22.4 (Properties of the improvement procedure) . Property (Improvement) of Proposition 17.9 holds, with the number c Q of Definition 22.2 . In every execution of the improvement procedure (Construction 22.16 ) there are at most 2 + max { 0 , Ω in − Ω sum } improvement steps (Construction 22.10 ) , where Ω in is the logarithm of the bound of the given form on L m,g ; and the rank-two oracle is called on lattices ( O 2 , g r,t ) of O ( N ( N + c Q ) ) bits and the number κ of Definition 22.2 , where r and κ depend on N , δ and D only. For Ω sum > 2 m d U ( g ) no saturated submodule W of rank g of U satisfies 2 m deg W ≥ Ω sum . Hence, if 2 m d U ( g ) is at least the natural logarithm of the left-hand side of ( 17.3 ) for some majorized forms on the Σ α , α ∈P j , the infimum of the logarithms of the bounds of the majorized forms on Σ lies between 2 m d U ( g ) and 2 m d U ( g ) + c Q + O (1) (see Remark 17.10 ). Informal outline of the proof. The case N = 1, δ = 2 is described in Examples 18.4 and 18.5 . Let a majorized form on Σ with the bound s = Θ 22 e Ω , Ω > Ω sum , be given. An improvement step yields one with the bound Θ − 2 s , or a saturated submodule W with 2 m deg W ≥ Ω; it is repeated until Ω ≤ Ω sum . The improvement step depends on three statements, for the numbers I , λ , k of Proposition 22.6 and k ′ ≤ k of Section 22.4 ; in this outline the order of magnitude of a form or a functional is that of its values at the unit flag vectors. (Vanishing at flag vectors) By randomized roundings one computes an O -valued form q that vanishes at all flag vectors, and an O -valued functional χ whose values at the real unit flag vectors are of the order of I . The form K = q + χ 2 / k 2 is a metric of order of magnitude λ , up to a factor Θ, and the saturated rank-one submodules of Σ of positive degree with respect to K are spanned by flag vectors (Proposition 22.6 ). (Pull-back) Let ξ be an O -valued functional and f = ( ξ, χ ) : Σ →O 2 . If h is an integral form on O 2 with h ◦ f ≥ χ 2 / k 2 , then q + h ◦ f is an integral form; and a saturated rank- one submodule of O 2 of large degree yields a linear equation for all saturated rank-one submodules of Σ of large degree that are spanned by flag vectors (Proposition 22.8 ). (Rank-one submodules of large degree) If no saturated rank-one submodule of Σ has posi- tive degree with respect to H ′ = q + 2 χ 2 / k ′ 2 ≥ K , then for a random ξ the lattice ( O 2 , g ξ ) of Definition 22.7 has a saturated rank-one submodule of large degree only with small probability (Lemma 22.9 ). The integral form q + χ 2 has order of magnitude I 2 ≫ s . For random ξ the rank-two oracle returns a form h for which q + h ◦ f yields a majorized form with the bound Θ − 2 s , or a saturated rank-one submodule of O 2 of large degree. If no saturated rank-one submodule of Σ has positive degree with respect to H ′ , a form is returned with probability at least 1 2 , by (Rank-one submodules of large degree) (Lemma 22.14 ). Otherwise a saturated rank-one submodule of Σ of positive degree with respect to H ′ is spanned by a flag vector, by (Vanishing at flag vectors) ; as q vanishes there, its degree with respect to T is large; and by (Pull-back) the submodules of O 2 that are returned yield equations that determine it, and with it a saturated submodule W . The number λ is determined by the errors of the randomized roundings on the Σ α , which are bounded by means of ( 17.3 ) ; the number I is larger than the error of the randomized rounding that yields χ , which is of the order of s 1 / 2 ; and the probability that O 2 has a saturated rank-one submodule of degree at least κ is small if e 2 κ is large compared with ( N 2 r ) 1 / 3 : λ ≈ Θ e Ω , I = r Θ λ 1 / 2 ≈ Θ 12 . 5 e Ω / 2 ≫ s 1 / 2 , e 2 κ = Θ 4 ≫ ( N 2 r ) 1 / 3 . 138 Here k = r Θ; the metric of O 2 is r ( z 1 − tz 2 ) 2 + z 2 2 /r , where ξ − tχ is of the order of Θ λ 1 / 2 , so that both terms of the pull-back of the metric are of the order of r Θ 2 λ ; and the new bound is of the order of a 0 e 2 κ r Θ 2 λ ≈ a 0 Θ 18 e Ω ≪ s .

22.6 [paper new] Proposition 22.6. Proposition 22.6 (A form that vanishes at the flag vectors) . Let an input of an improvement step be given (Definition 22.5 ) . Let λ > 0 be the number with λ 1 / 2 ≃ (Θe Ω ) 1 / 2 , and let I = r Θ λ 1 / 2 and k = r Θ ; then Θ e Ω ≤ λ ≤ 16 Θ e Ω . One computes (Convention 17.8 ) an O -valued symmetric form q on Σ , a functional χ ∈ Σ ∨ and a metric G on Σ such that K = q + χ 2 / k 2 is a metric and the following holds. 5 (a) We have q ( p , p ) = 0 for all flag vectors p over E . Moreover ∥ χ v ∥ P ≤ 4 I , and | χ v ( p ) | ≥ 3 4 I for real p ∈ P v . (b) ( G, Θ λ ) satisfies ( 17.1 ) for K . (c) If a saturated rank-one submodule c y 0 of Σ , with a fractional ideal c and y 0 ∈ Σ E , has positive degree with respect to K , then R α ( y 0 ⊗ y 0 ) = 0 for all α ∈P j . By (Flag vectors) of Proposition 21.13 the vector y 0 in (c) is a flag vector over E ; so q vanishes on the saturated rank-one submodules of positive degree with respect to K . The proof is in Section 22.6 . In Definition 22.7 , Proposition 22.8 , and Lemma 22.9 and in Section 22.7 , Σ is any finitely generated torsion-free O -module.

24.1 [paper new] Proposition 24.1. Proposition 24.1 (Verification; bit lengths) . Let U be a lattice of rank δ ≥ 2 over O whose metric is defined over E , given by at most β bits. 154 (a) There is a deterministic classical algorithm, the same for all δ , that, given U , a finite set W of saturated submodules of U , a rational number 0 < η ≤ 1 , an integer m ≥ 1 and matrices ( ϕ g ) 0 <g<δ , accepts or rejects in time polynomial in the bit length of its input. If it accepts, then W contains 0 and U , and the ϕ g are a certificate that p U ≤ p W + η , with the exponent m . It accepts every certificate that p U ≤ p W + 3 4 η with an exponent m ≥ δ 2 . (b) A certificate that p U ≤ p W + η , with the exponent m , has at most ((1 + m ) δ 2 β ) C bits, and a term of the canonical filtration of U has at most β C bits.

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

9.5 [paper new] Definition 9.5. Definition 9.5 (Sampling oracles) . A sampling instance of rank D ≥ 1 consists of the Gram matrix b ∈ Z D × D of a basis of a lattice L of rank D , a positive definite rational symmetric bilinear form S and a rational linear functional c on L R , and ε ∈{ 1 4 , 1 8 } , such that 1 Tr( S − 1 b ) ≤ 4 ln(2 /ε ) . √ Let D L ∨ , S,c be the discrete Gaussian on L ∨ with probabilities proportional to exp( − πS − 1 ( y − c, y − c )), and let c s ≥ 1 be a constant. • A sampling oracle returns, for every sampling instance of bit length β ′ , an element y of L ∨ of at most β ′ c s bits; y may be random, and may depend on all that precedes the call. • A sampling oracle is Gaussian if for every call, conditionally on all that precedes it, √ the distribution of y is within statistical distance ε of D L ∨ , S,c . √ For S = ς 2 b , ς > 0, the distribution D L ∨ , S,c is a discrete Gaussian of width ς on the dual of an integral lattice of rank D , and the condition on the sampling instance is ς ≥ 2 ( D ln(2 /ε )) 1 / 2 , as Tr( S − 1 b ) = D/ς 2 . (Sampler) There are quantum algorithms A 0 and A 1 such that, for some value of the constant c s , the following sampling oracle is Gaussian: at the first call with a given Gram matrix b it executes A 0 on b and stores the output; at every call it executes A 1 on the sampling instance and on the stored output for its Gram matrix, and it returns the output of A 1 . On sampling instances of rank D and of at most β bits the expected number of steps of A 0 , the bit length of its output and the number of steps of A 1 in every execution, and the numbers of qubits that they use are at most D 4 log D +4 log log 4 D β C , that is, T ( D, β ) as in ( 1.1 ), with C in place of C T . By part (c) of the following lemma, (Sampler) follows from Corollary 1.5 .

9.7 [paper new] Definition 9.7. Definition 9.7 (Algorithms with a sampling oracle) . An algorithm with a sampling oracle is a classical randomized algorithm on a random access machine that may call a sampling oracle. • Its steps are its bit operations, each of which reads and writes a bounded number of bits; a call counts as one step. The history of a call, or of a part of an execution, consists of all random bits of the execution, and all answers to its calls, that precede it. • The algorithm solves a problem in an expected number of at most T steps , for a function T of the input, if the following holds on every input that satisfies the hypotheses of the problem: every output is correct in every execution, the algorithm terminates with probability one, and the expected number of its steps is at most T . It is then a Las Vegas algorithm . • Statements about every execution are understood to hold for every sampling oracle. Bounds for probabilities and for expected numbers of steps are understood to hold for every Gaussian sampling oracle; those on a call, or on a part of an execution, hold conditionally on its history. • The constants in statements on algorithms with a sampling oracle may depend on the constant c s of Definition 9.5 ; all others are absolute. The algorithm Find of Theorem A , and all classical algorithms in Part 3 , are algorithms with a sampling oracle. If the calls of an execution are answered by algorithms, the expected total number of their steps is bounded by the following inequality, a variant of Wald’s identity. (Wald) Let x i ≥ 0 be the number of steps that the i -th call of an execution takes, with x i = 0 if this call is not made, and I the number of calls. If the history of the i -th call determines whether it is made, and the expectation of x i conditionally on this history i x i ≤ T E I . is at most T , then E P Indeed, E x i is at most T times the probability that the i -th call is made, and the sum of these probabilities is E I . 45

A.10 [paper new] Fact A.10. Fact A.10 (Reversible computation, by the method of [ Ben73 ]; rotations [ vMW12 , Theo- rem 4.3]) . (a) A function F on bit strings of a fixed length that a deterministic algorithm computes in time T , where T is at least this length and the bit length of a description of the algorithm, can be computed by a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩| 0 ⟩ to | t ⟩| F ( t ) ⟩| 0 ⟩ . If F is a bijection and F − 1 can be computed in time T as well, by an algorithm whose description has at most T bits, there is a unitary circuit of size poly ( T ) that maps | t ⟩| 0 ⟩ to | F ( t ) ⟩| 0 ⟩ . These circuits depend only on the algorithms, on the length of the bit string t and on T , and they can be constructed from these data in time poly( T ) . (b) A rotation of a qubit, or a phase shift, by the angle 2 πk/ 2 j , where the integer 0 ≤ k < 2 j is contained in a register, can be carried out within ε by a unitary circuit of size poly ( j, log (1 /ε )) . This circuit can be constructed from j and ⌈ log (1 /ε ) ⌉ in time poly( j, log(1 /ε )) . (c) If two unit vectors are within ε of each other, the outcome distributions of any measurement on them are within statistical distance ε of each other.

A.8 [paper new] Definition A.8. Definition A.8 (Circuits, algorithms, steps) . We fix a finite set of gates with algebraic entries, closed under inverses, that contains the NOT, Hadamard, controlled Hadamard, controlled-NOT and Toffoli gates and the gate diag (1 , 1 , 1 , e 2 π i / 16 ) and is universal in the following sense: for every n ≥ 1 the gates of the set, applied to n qubits, generate a subgroup of the unitary group of ( C 2 ) ⊗ n whose image in the projective unitary group is dense. • A circuit is a finite sequence of gates from this set and of measurements of single qubits in the computational basis; these gates and measurements are its elementary operations . It may have an input register , which contains a bit string and is used only as a control. It may have an output register ; the output of the circuit is then the outcome of a measurement of this register in the computational basis at the end. All qubits outside the input register start in the state | 0 ⟩ , and a measured qubit is afterward used only as a control. The size of a circuit is its number of elementary operations; a circuit without measurements is unitary ; and C ◦ is the unitary circuit obtained from a circuit C by omitting the measurements. • A quantum algorithm is a classical randomized algorithm on a random access machine that may construct circuits, execute them on fresh qubits and use the outcomes. A quantum algorithm is Las Vegas if it terminates with probability one and its output is always correct. The steps of a quantum algorithm are its bit operations, including those for the construction of the circuits, and the elementary operations of these circuits; its number of qubits is the largest number of qubits of these circuits. • Let β be an integer, and let a list of rational numbers of at most β bits each be given; the integer β and these numbers are called parameters . A uniform family of circuits assigns to every choice of the parameters a circuit that reads its input , of at most β bits, from its input register, and whose elementary operations are computed one after the other, in poly ( β ) steps each, by a fixed algorithm that is given the parameters. A uniform circuit with given parameters is the circuit that a uniform family of circuits assigns to these parameters; in a statement on uniform circuits the family does not depend on the values of the parameters. In contrast to a polynomial-time uniform family in the usual sense, which has one circuit for each input length, a uniform family of circuits is indexed by the parameters, and the 250 size of its circuits need not be polynomial in β . Quantum random access to classical or quantum memory is not among the elementary operations. As measured qubits are used only as controls, the outcomes of the measurements of C , together with the output of C , have the same joint distribution as the outcomes of a measurement of the same qubits and of the output register at the end of C ◦ (principle of deferred measurement). The bounds for quantum algorithms also hold, with other absolute constants, if the set of gates is replaced by the set that consists of the NOT, Hadamard, controlled-NOT and Toffoli gates and the gates diag (1 , i) and diag (1 , e 2 π i / 8 ). In fact, the inverses of these six gates and the controlled Hadamard gate are products of a bounded number of them; the proof of Fact A.10 applies to them; and the gate diag (1 , 1 , 1 , e 2 π i / 16 ), which is used only in the quantum Fourier transform of Definition 37.4 , can be replaced by a phase shift (see the paragraph after the proof of Theorem 37.13 ). Conversely, each of the six gates is a product of a bounded number of gates of the set fixed in Definition A.8 , applied to its qubits and one further qubit.

C.6 [paper new] Lemma C.6. Lemma C.6 (Integrality; bit lengths) . Let the lattice ( M, h ) , M = L most β bits. (a) Whether a functional on M E lies in M ∨ , and whether a bilinear form is O -valued, can be decided in polynomial time. The following can be computed in polynomial time: a Z -basis of O ♯ M ; generators of M ∨ and of the groups of O -valued bilinear forms and of O -valued symmetric bilinear forms; and, for y ∈ Hom ( O ♯ M, Z ) , the χ ∈ M ∨ with tr ◦ χ = y . (b) | deg M | ≤ β C , and deg W ≤ β C for all saturated submodules W of M . (c) The HNF basis of a saturated submodule W with deg W ≥− G has at most ( β + G ) C bits, for G ≥ 0 . 258 (d) A vector of M , an O -valued functional, or an O -valued bilinear form on M , of norm at most Y ≥ 1 at every place, has at most ( β + ln Y ) C bits. (e) The HNF basis of M ∩ J , where J is the intersection of the kernels of at most rk M functionals on M E , of at most β ′ bits in total, has at most ( β + β ′ ) C bits.

C.8 [paper new] Lemma C.8. Lemma C.8 (Computation of Weyl modules) . There is a deterministic algorithm, inde- pendent of δ , with the following properties for every lattice U over O of rank δ and of at most β bits and every shape ν with l ≥ 1 columns. (a) In time ((1 + l ) δ 2 β ) C the algorithm computes the following: • the encoding of L ν ( U ) ; • lower unitriangular matrices γ k with entries in { 0 , . . . , l } such that the w k = γ k p ν form a basis of V ν ( Q ) , the coordinates of the w k in the basis ( y Q ) , and their Gram matrix with respect to the standard inner product; • for a column-increasing tableau A of shape ν , the functional x ↦ x A on V ν . (b) For ν = m ω g with 0 < g < δ and m ≥ δ 2 this computation takes time (rk( L m,g ) β ) C . 259

D.2 [paper new] Definition D.2. Definition D.2 (Elementary computations) . The elementary computations are the gen- eration of random bits, the calls to the sampling oracle, each of which counts as one step (Definition 9.7 ) and returns at most b c s bits for a sampling instance of at most b bits, and the executions of finitely many polynomial-time algorithms: • arithmetic and linear algebra over E , the computation of Hermite normal forms, and the LLL algorithm; • the tests and computations of Appendix C ; • the tests and computations of Convention 17.6 and Lemmas 17.4 , 22.1 and D.1 , and of one iteration in Lemma 22.18 . The input of each consists of the number X in unary and of a bounded number of lists of encodings; the executions of one such algorithm on all elements of a list, or on all factors of a product of majorized forms, count as one elementary computation. Two of these algorithms use approximations of real numbers. • In Convention 17.6 a rational number ˜ B ∈ [ B, 2 B ] is obtained from an approximation of ln B with an error of at most 1 4 . For each of the formulas that occur, this approximation is computed from approximations of logarithms, in time polynomial in X and the bit 262 length of the parameters; then ˜ B is computed in time polynomial in these numbers and | ln B | . • In an iteration in Lemma 22.18 it suffices to approximate the coordinates of the families 2 ℓ ( ˆ f i,v ( e a )) v in the basis ( θ j ) with errors of at most 1 j<N | θ j,v | ≤ 2 N 2 , because P (Lemma 15.2(a) ). These approximations are computed from approximations of the numbers θ j,v and h 1 / 2 l,v , in time polynomial in n s and the bit length of the input of the iteration. Here | ln B | ≤ X C and n s ≤ X C , by Step 1 of the proof of Proposition D.4 , in which elementary computations are not used. Thus an elementary computation on an input of at most b bits, where b ≥ X , takes at most b C steps and returns at most b C bits. In a randomized rounding along a filtration (Lemma 19.5 ) the functionals χ α are computed successively, and the center for χ α depends on all preceding ones. A polynomial bound for the bit length of each χ α in terms of the bit lengths of the preceding ones yields only a bound whose exponent grows exponentially with # B . Therefore Lemma C.5 is applied to the family ( χ α ).

D.3 [paper new] Lemma D.3. Lemma D.3 (Bit lengths in a randomized rounding along a filtration) . In the situation of Lemma 19.5 let x be the total bit length of F ∗ , of the Gram matrix of T and, for all α ∈B , of the matrices of the maps F ↦ [ F ] α , ι α and ϑ α , of the lattice Σ α and of ϱ α . In every execution the χ α that have passed the test in the proof of Proposition 19.3 , the centers 1 2 c α and the partial sums of the sums that define F and F e in the proof of Lemma 19.5 have at most x C bits in total.

## Units under review · full current arguments, with the parent version of every change

### D.4 (changed in this step)

title: Proposition D.4

statement: Proposition D.4 (Bit lengths and numbers of steps; ranks of the sampling instances) . There is a constant C , which depends on c s only, with the following properties. Let Approx (Construction 17.15 ) be executed on an input ( U, η ) of at most β bits, with a correct rank-two oracle (Definition 17.7 ) ; let δ be the rank of U , and X = N (2 D + 1) δ 2 β . (a) In every execution, for every sampling oracle, every object that is computed outside the calls to the rank-two oracle has at most X C bits. 263 (b) In every execution, for every sampling oracle, the calls to the sampling oracle outside the calls to the rank-two oracle are made on sampling instances (Definition 9.5 ) of rank at most N (2 D + 1) δ ( δ − 1) / 2 and of at most X C bits. (c) If the sampling oracle is Gaussian (Definition 9.5 ) , the expected number of steps outside the calls to the rank-two oracle, conditionally on the history of the execution (Definition 9.7 ) , is at most X C .

uses: 15.9, 16.4, 16.9, 17.12, 17.14, 17.15, 17.16, 17.2, 17.4, 17.6, 19.2, 22.10, 22.11, 22.12, 22.18, 22.19, 22.4, 24.1, 9.5, C.6, C.8, 9.7, 17.7, 17.9, 17.13, 19.3, 19.5, 19.6, 19.7, 21.14, 22.16, 22.6, D.2, D.3

Proof. All inequalities used below hold in every execution: they are tested, or follow from tested inequalities. Step 1 (numerical parameters). Each computed numerical parameter is a power of two x ≃ B (Convention 17.6), or the value of an arithmetic expression (sums, products, quotients) in which such numbers and rationals of at most X^C bits occur at most X^C times in total. As x ≃ B has at most |log B|+4 bits, it suffices that |ln B| ≤ X^C. • δ, N, ln(1/η) ≤ β and D ≤ X; hence c_Q, ln Θ, ϑ_0, z(l), c(l), |ln ε_α| ≤ X^C. Also ∆ = 2δ²N log D ≤ X², so Θ ≤ X^C, and so is the number n_s ≃ Θ^{1/4} of functionals of Lemma 22.18. • The numbers A of Construction 17.15 satisfy A ≤ A_0 ≤ β^C (proof of Theorem 17.16), and A is A* or the integer A_0 times a power of 1−4τ with exponent at most the number of outer iterations; so A has at most X^C bits. • The logarithm of the bound of a majorized form on L_ν is at least 2µ(L_ν) − ln rk L_ν (Lemmas 17.2(a), 15.9(a)), with |deg L_ν| ≤ X^C (Lemmas C.8(a), C.6(b)); upper bounds are given in Propositions 17.9, 17.14, Lemma 16.9, Theorem 17.16 and the proof of Proposition 19.7 (where |p_W| ≤ β^C), and an improvement step decreases the bound. The same holds for the numbers Ω_sum of Construction 17.12. • The lattices L(i) in the proof of Proposition 19.7, for L = (∧^δ U)⊗k with k ≤ D, are lattices L_{l,δ} with l ≤ DN columns. As N ≤ M ≤ D (Lemma 16.4(a)), (1+l)δ² ≤ (2D+1)²δ², so Lemmas C.8(a), C.6(b) bound their encodings and |deg L(i)| by X^C.

Step 2 (objects passed between iterations). Outside rank-two oracle calls, the nesting depth of calls among Approx and the algorithms it runs (Constructions 17.12, 17.13, 22.10, 22.16, Proposition 19.3, Lemma 19.5, Corollary 19.6, Propositions 19.7, 21.14, 22.6, Lemma 22.18, Proposition 22.19) is bounded by an absolute constant, and each consists of boundedly many parts: elementary computations (Definition D.2), rank-two oracle calls, executions of another of these algorithms, or loops. In every loop, if the objects given at its start (X in unary included) have at most b bits, those passed from one iteration to the next have at most b^C bits; every bound below is of this form. • Calls and random sign choices repeated until a test passes (Proposition 19.3, Lemma 22.18): nothing is passed on, and a randomized rounding uses the same sampling instance for all its calls. • Randomized roundings along a filtration: the bit lengths of the χ_α are bounded in Lemma D.3, independently of the majorized forms, which occur only in sampling instances. • The loop in the proof of Proposition 22.19: the functionals of Lemma 22.18 have bit lengths independent of the approximated form, hence so do the A_i, and the W_i by (22.4), which expresses W_i through K_1 and the A_i′. • Trials (Construction 22.10): q+χ² and the sampling metric are the same for all trials, so ξ has bounded bit length, as does an answer of a correct rank-two oracle, which determines z_ℓ when it is a saturated rank-one submodule ℓ (Lemma C.6(c), (d)). Only Σ∩J is passed on; J is the intersection of the kernels of fewer than rk Σ functionals ξ − z_ℓχ, so Lemma C.6(e) bounds Σ∩J. • The loops of Constructions 17.12, 17.13, 17.15, 22.16 and of the proof of Proposition 19.7: the forms passed on are majorized forms computed by Lemma 17.4 and bounded there, or integral forms ϕ ≤ s′T with s′T and s′, bounded by Lemma C.6(d), or products of two of these (Construction 17.12); each bound depends only on the lattice and on numbers as in Step 1. A list has at most (1+D)δ ≤ X forms. Elements of W are terms of the canonical filtration, of at most β^C bits (Proposition 24.1(b)).

Step 3 ((a) and (b)). By induction on the nesting depth of calls and loops, innermost first, an execution of one of these algorithms, or of a loop, on an input of b ≥ X bits computes only objects of at most b^C bits: for an algorithm since it has boundedly many parts, for a loop by Step 2 and the claim for one iteration. As there are boundedly many algorithms, (a) follows. The sampling oracle is called only in randomized roundings and trials; by Lemma 19.2, the proof of Proposition 19.3 and Lemma 22.12(b), each call is on a sampling instance of rank N rk Σ, where Σ has rank one, or is L_{m,g} with m ≤ D, or L_ν(α) or L_λ(α) with at most 2D columns. With (Dimension) this proves (b).

Step 4 ((c)). In every execution, at most X^C occur of each of: the outer iterations and first-stage executions (Theorem 17.16); the executions of the improvement procedure, products and square-root steps in an outer iteration, indexed by shapes; the executions of the algorithm of Proposition 19.7 in part 1 of Construction 17.15, one per k ≤ D; the improvement steps in one improvement procedure, by Theorem 22.4 since Ω_in − Ω_sum ≤ X^C (Proposition 17.14); and the iterations of a randomized rounding along a filtration and of the loops in the proofs of Propositions 19.7 and 22.19. For a Gaussian sampling oracle, the expected numbers of calls in a randomized rounding, of iterations in Lemma 22.18 and of trials, conditionally on the history of the loop, are at most 2, 2 and 16 rk Σ (Proposition 19.3, Lemma 22.18, Proposition 22.11). By (a), an elementary computation takes at most X^C steps. Inequality (Wald) (Section 9.3) holds with the same proof for the iterations of a loop, with expectations conditional on the loop's history. Applying it to the loops, innermost first, proves (c): inductively, an iteration's expected number of steps given its history is at most X^C, and this history determines whether the iteration occurs.

parent dependencies: 15.9, 16.4, 16.9, 17.12, 17.14, 17.15, 17.16, 17.2, 17.4, 17.6, 19.2, 22.10, 22.11, 22.12, 22.18, 22.19, 22.4, 24.1, 9.5, C.6, C.8, 9.7, 17.7, 17.9, 17.13, 19.3, 19.5, 19.6, 19.7, 21.14, 22.16, 22.6, D.2, D.3

parent contract: Proposition D.4. Proposition D.4 (Bit lengths and numbers of steps; ranks of the sampling instances) . There is a constant C , which depends on c s only, with the following properties. Let Approx (Construction 17.15 ) be executed on an input ( U, η ) of at most β bits, with a correct rank-two oracle (Definition 17.7 ) ; let δ be the rank of U , and X = N (2 D + 1) δ 2 β . (a) In every execution, for every sampling oracle, every object that is computed outside the calls to the rank-two oracle has at most X C bits. 263 (b) In every execution, for every sampling oracle, the calls to the sampling oracle outside the calls to the rank-two oracle are made on sampling instances (Definition 9.5 ) of rank at most N (2 D + 1) δ ( δ − 1) / 2 and of at most X C bits. (c) If the sampling oracle is Gaussian (Definition 9.5 ) , the expected number of steps outside the calls to the rank-two oracle, conditionally on the history of the execution (Definition 9.7 ) , is at most X C .

parent proof:

Proof. The inequalities used below hold in every execution, as they are tested or follow from tested inequalities. Step 1: the numerical parameters. Every numerical parameter that is computed is a power of two x ≃ B (Convention 17.6 ), or is the value of an arithmetic expression, formed by additions, multiplications and divisions, in which such numbers and rational numbers of at most X C bits occur at most X C times in total. A number x ≃ B has at most | log B | + 4 bits; hence it suffices that | ln B | ≤ X C , which holds for the following reasons. • The numbers δ , N , ln (1 /η ) are at most β , and D ≤ X . Hence c Q , ln Θ, ϑ 0 , z ( l ), c ( l ) and | ln ε α | are at most X C . Moreover ∆= 2 δ 2 N log D ≤ X 2 ; so Θ ≤ X C , and the number n s ≃ Θ 1 / 4 of functionals in Lemma 22.18 is at most X C . • The numbers A of Construction 17.15 satisfy A ≤ A 0 ≤ β C (proof of Theorem 17.16 ). 1 Moreover A is A ∗ or the product of the integer A 0 and a power of 1 − 4 τ , whose exponent is at most the number of outer iterations; so A has at most X C bits. • The logarithm of the bound of a majorized form on L ν is at least 2 µ ( L ν ) − ln rk L ν , by Lemma 17.2(a) and Lemma 15.9(a) , where | deg L ν | ≤ X C (Lemma C.8(a) , Lemma C.6(b) ); upper bounds are given in Propositions 17.9 and 17.14 , Lemma 16.9 , and Theorem 17.16 , and in the proof of Proposition 19.7 , where | p W | ≤ β C ; and an improvement step decreases the bound. Bounds of the same form hold for the numbers Ω sum of Construction 17.12 . • The lattices L ( i ) in the proof of Proposition 19.7 , for L = ( ∧ δ U ) ⊗ k with k ≤ D , are lattices L l,δ with l ≤ DN columns. As N ≤ M ≤ D (Lemma 16.4(a) ), we have (1 + l ) δ 2 ≤ (2 D + 1) 2 δ 2 ; hence Lemma C.8(a) and Lemma C.6(b) yield the bound X C for the bit lengths of their encodings and for the numbers | deg L ( i ) | as well. Step 2: objects passed between iterations. Outside the calls to the rank-two oracle, the depth of nesting of the calls among Approx and the algorithms that it executes (Constructions 17.12 , 17.13 , 22.10 and 22.16 , Proposition 19.3 , Lemma 19.5 , Corollary 19.6 , Propositions 19.7 , 21.14 and 22.6 , Lemma 22.18 , Proposition 22.19 ) is bounded by an absolute constant, and each of these algorithms consists of a bounded number of parts; a part is an elementary computation (Definition D.2 ), a call to the rank-two oracle, an execution of another of these algorithms, or a loop. We show that, in every loop, the objects that are passed from one iteration to the next have at most b C bits in total, if the objects that are given at the beginning of the loop, X in unary included, have at most b bits in total; all bounds for bit lengths in the following list are of this form. • Calls, and random choices of signs, that are repeated until a test is passed (Propo- sition 19.3 and Lemma 22.18 ). No object is passed to the next iteration, and the sampling instance of a randomized rounding is the same for all its calls. • Randomized roundings along a filtration. The bit lengths of the χ α are bounded in Lemma D.3 ; the bound does not depend on the majorized forms, which occur only in the sampling instances. 264 • The loop in the proof of Proposition 22.19 . The bit lengths of the functionals of Lemma 22.18 are bounded independently of the form that is approximated. Hence the bit lengths of the forms A i are bounded, and so are those of the W i , by ( 22.4 ) , which expresses W i in terms of K 1 and the A i ′ . • Trials (Construction 22.10 ). The form q + χ 2 and the metric of the sampling instance are the same for all trials; so the bit length of ξ is bounded, and so is that of an answer of a correct rank-two oracle, which determines z ℓ if it is a saturated rank-one submodule ℓ (Lemma C.6(c) , (d) ). Only Σ ∩ J is passed to the next trial. The space J is the intersection of the kernels of fewer than rk Σ of the functionals ξ − z ℓ χ ; hence the bit length of Σ ∩ J is bounded by Lemma C.6(e) . • The loops of Constructions 17.12 , 17.13 , 17.15 and 22.16 and of the proof of Proposi- tion 19.7 . The forms that are passed to the next iteration are majorized forms that Lemma 17.4 computes, whose bit lengths are bounded in this lemma, or integral forms ϕ ≤ s ′ T together with s ′ T and s ′ , whose bit lengths are bounded in Lemma C.6(d) , or products of two of these (Construction 17.12 ); in each case the bound depends on the lattice and on numbers as in Step 1 only. There are at most (1 + D ) δ ≤ X forms in a list. The elements of W are terms of the canonical filtration, of at most β C bits (Proposition 24.1(b) ). Step 3: parts (a) and (b) . By induction on the depth of nesting of the calls and the loops, beginning with the innermost ones, an execution of one of these algorithms, or of a loop, on an input of at most b bits, where b ≥ X , computes only objects of at most b C bits. Indeed, for an algorithm this holds because the number of its parts is bounded, and for a loop by Step 2 and by the assertion for a single iteration. As the number of these algorithms is an absolute constant, (a) follows. The sampling oracle is called in randomized roundings and in trials only. By Lemma 19.2 , the proof of Proposition 19.3 and Lemma 22.12(b) every call is made on a sampling instance of rank N rk Σ, where Σ has rank one, or is a lattice L m,g , m ≤ D , or a lattice L ν ( α ) or L λ ( α ) , with at most 2 D columns. With (Dimension) this proves (b) . Step 4: part (c) . In every execution the numbers of the following iterations and executions are at most X C : the outer iterations and the executions of the first stage (Theorem 17.16 ); the executions of the improvement procedure, the products and the square-root steps in an outer iteration, which are indexed by shapes; the executions of the algorithm of Proposition 19.7 in part 1 of Construction 17.15 , one for every k with 1 ≤ k ≤ D ; the improvement steps in an execution of the improvement procedure, by Theorem 22.4 and as Ω in − Ω sum ≤ X C (Proposition 17.14 ); and the iterations in an execution of a randomized rounding along a filtration, or of one of the loops in the proofs of Propositions 19.7 and 22.19 . The expected numbers of the calls in a randomized rounding, of the iterations in Lemma 22.18 and of the trials, conditionally on the history of the loop, are at most 2, 2 and 16 rk Σ, respectively (Proposition 19.3 , Lemma 22.18 , Proposition 22.11 ); here the sampling oracle is assumed to be Gaussian. By (a) an elementary computation takes at most X C steps. The inequality (Wald) (Section 9.3 ) holds, with the same proof, for the iterations of a loop in place of the calls of an execution, with all expectations taken conditionally on the history of the loop. In this form, applied to the loops, beginning with the innermost ones, it proves (c) : by induction the expected number of steps of an iteration, conditionally on its history, is at most X C , and this history determines whether the iteration takes place. 265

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

proof-D_4

proof-37_13
