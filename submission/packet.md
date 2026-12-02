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

41.2 | Proposition 41.2 | uses 33.2, 35.3

31.4 | Theorem 31.4 | uses 35.3, 36.2, 36.3

41.3 | Theorem 41.3 | uses 31.4, 37.15, 38.2, 41.2

41.4 | Definition 41.4 | uses 5.2

41.5 | Lemma 41.5 | uses fixed foundations

41.6 | Corollary 41.6 | uses 33.2, 41.2, 41.5

31.7 | Theorem 31.7 | uses 31.1, 31.5, 4.10, 41.2, 41.3, 41.4, 41.5, 41.6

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

27.1 [paper new] Proposition 27.1. Proposition 27.1 (List decoder up to distance 1 − τ ) . Let β ≥ m ≥ 1 be integers, 0 < ε ≤ 1 2 and 0 < τ ≤ 1 2 rational numbers, and R 1 > 0 a real number with R 2 1 ∈ Q ; let ε , τ and R 2 1 , and 1 have at most β bits. Let q be the least positive integer with q 2 τ 2 ≥ 4 mR 2 R = max ( 1 /τ, R 2 ) . There is a uniform circuit with parameters m , β , ε , τ and R 2 1 + 1 / (4 τ ) 1 and the following properties. Its input, of at most β bits, consists of the Gram matrix of an integral form b on a lattice Λ of rank m , a full-rank set ( χ i ) in Λ ♯ of norm at most R 1 , and a target t ∈ Λ Q . Let E τ ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 − τ } . 176 (a) Its size is at most q N ( m + 1 , R ) poly( β ) . (b) Every output is a subset of E τ ( t ) , represented as a sorted list; with probability at least 1 − ε it is E τ ( t ) . The set E τ ( t ) has at most ( m + 1) q elements. The proof of Theorem 26.1 uses the case τ = 1 / (10 m ) and R 1 = 12 m . Proposition 38.1 , whose proof is that of Proposition 27.1 and Corollary 27.2 with some changes, is applied with τ = 1 2 in the proof of Proposition 38.2(a) , and with 1 / (10 m ) ≤ τ ≤ 1 2 and 1 ≤ R 1 ≤ 12 m in that of Theorem 38.3 .

27.2 [paper new] Corollary 27.2. Corollary 27.2 (List decoder up to absolute distance one) . In the situation of Proposi- tion 27.1 let τ = 1 / (10 m ) . There is a uniform circuit with parameters m , β , ε and R 2 1 and the same input, of size at most (2 m + 1) q N ( m + 1 , R ) poly ( β ) , every output of which is a subset of E 0 ( t ) = { z ∈ t + Λ : ∥ z ∥≤ 1 } , represented as a sorted list. With probability at least 1 − ε the output is E 0 ( t ) .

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

40.2 [paper new] Lemma 40.2. Lemma 40.2 (Isometries interchanging two orthogonal summands) . Let (Λ , π ) and (Λ ′ , π ′ ) be as in Definition 40.1 , with the same e , let Λ = V 0 ⊃ V 1 ⊃· · · ⊃ V s = π Λ , Λ ′ = V ′ 0 ⊃ V ′ 1 ⊃· · · ⊃ V ′ s = π ′ Λ ′ be sequences of subgroups, where s ≥ 1 , and let θ i : V i − 1 /V i → V ′ i − 1 /V ′ i be isomorphisms, for 1 ≤ i ≤ s . Let N = L = Λ ⊥ Λ ′ , π L = π ⊕ π ′ , Ω= ( { π L } , { p, p ′ } ) for the orthogonal Q , and r = (End L ) Ω . Put projections p and p ′ onto Λ Q and Λ ′ (0 ≤ i < s ) , F 2 i = V i ⊕ V ′ i , F 2 i +1 = { ( x, x ′ ) ∈ F 2 i : θ i +1 ( x + V i +1 ) = x ′ + V ′ i +1 } F i +2 s = π L F i for i ≥ 0 , and p a = { X ∈ r : XF i ⊆ F i + a for all i ≥ 0 } for a ≥ 1 . (a) The groups q j = p 2 j + 2 r , for 0 ≤ j ≤ j 0 = ⌈ log (2 se ) ⌉ , form an admissible chain in r with q 0 = p 1 . If all groups V i − 1 /V i have order two, then dim F 2 q j / q j +1 ≤ 2 j +1 s for j < j 0 . (b) The elements of O( L ; p 1 ) that interchange Λ and Λ ′ are the maps ( x, x ′ ) ↦ ( ψx ′ , φx ) with φ ∈ Isom π (Λ , Λ ′ ) and ψ ∈ Isom π (Λ ′ , Λ) such that φV i = V ′ i and ψV ′ i = V i for all . i , and φ induces the θ i and ψ the θ − 1 i (c) The elements of O( L ; p 1 ) that map Λ onto itself are the maps α ⊕ α ′ with α ∈ Isom π (Λ , Λ) and α ′ ∈ Isom π (Λ ′ , Λ ′ ) that map all V i and all V ′ i onto themselves and induce the identity on all V i − 1 /V i and all V ′ i − 1 /V ′ i .

40.3 [paper new] Theorem 40.3. Theorem 40.3 (Isometries that commute with π ) . Let (Λ , π ) and (Λ ′ , π ′ ) be as in Defini- tion 40.1 , of rank m , with the same e and the same u , where e ≤ m , given by Gram matrices, the matrices of π and π ′ , and e ; let a complete flag ( V i ) of Λ /π Λ be given, and let D be the rank of the ring of endomorphisms of Λ ⊥ Λ ′ that commute with π ⊕ π ′ . Let 0 < ε ≤ 1 2 , let β ≥ 2 bound the bit length of the input, and put T 1 = T 1 ( m, β ) , T 0 = T 0 ( m, β ) and ( D, 2 j +2 u ) . W = D 2 log m Y 0 ≤ j< ⌈ log(2 ue ) ⌉ min (a) The α ∈ Isom π (Λ , Λ) with αV i = V i for all i form a 2 -group P . There is a quantum algorithm that, given in addition a complete flag ( V ′ i ) of Λ ′ /π ′ Λ ′ , returns, in at most T 1 + W T 0 steps and in quantum space at most T 1 , elements of P and either a φ ∈ Isom π (Λ , Λ ′ ) with φV i = V ′ i for all i or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if there is no such φ , and the elements that are returned generate P . (b) There is a quantum algorithm that returns, in at most T 1 + 2 u ( u +1) / 2 W T 0 steps and in quantum space at most T 1 , elements φ i of Isom π (Λ , Λ ′ ) that map the given flag to distinct complete flags of Λ ′ /π ′ Λ ′ , and elements of P . With probability at least 1 − ε the latter generate P , and every element of Isom π (Λ , Λ ′ ) is φ i α for exactly one i and one α ∈ P . (c) The α ∈ Isom π (Λ , Λ) that induce the identity on Λ /π Λ form a 2 -group P 1 . There is a quantum algorithm that, given in addition an isomorphism θ : Λ /π Λ → Λ ′ /π ′ Λ ′ , returns, in at most T 1 + D log( m 2 e ) T 0 steps and in quantum space at most T 1 , elements of P 1 and either a φ ∈ Isom π (Λ , Λ ′ ) that induces θ or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if there is no such φ , and the elements that are returned generate P 1 .

41.2 [paper new] Proposition 41.2. Proposition 41.2 (Properties of P ( L, X )) . Let X ⊆ L be a pair of rank n , let n = Hom( L, X ) , q = { Y ∈ n : Y X ⊆ 2 L } and P = P ( L, X ) . (a) We have 2 n ⊆ q , qq ⊆ q and q 3 ⊆ 2 n , and P = O( L ; q ) for Ω= ∅ . The group P is a 2 -group, and its elements map X onto itself. (b) If n ≥ 2 and P acts absolutely irreducibly on L Q , then it is an extraspecial 2 -group of order 2 n 2 with center {± 1 } , and every z ∈ P with ( z − 1) L ⊆ 2 L and ( z − 1) X ⊆ 2 X is ± 1 . (c) Let P act absolutely irreducibly, let g 1 , . . . , g t and − 1 generate it, let X ′ ⊆ L ′ be a pair, and φ : L → L ′ an isometry with φX = X ′ . Then the h i = φg i φ − 1 lie in P ( L ′ , X ′ ) , and the linear maps T : L Q → L ′ Q with Tg i = h i T for all i are the rational multiples of φ . 240

41.3 [paper new] Theorem 41.3. Theorem 41.3 (Generators of P ( L, X ); isometries) . Let an integral lattice X of rank n ≥ 2 , a lattice L with X ♯ ⊆ L ⊆ X Q and 0 < ε ≤ 1 2 be given; in each part let β ≥ 2 bound the bit length of the input. (a) There is a quantum algorithm that computes, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , elements of P ( L, X ) , which generate it with probability at least 1 − ε . (b) Let P ( L, X ) act absolutely irreducibly. There is a quantum algorithm that, given in addition an integral lattice X ′ of rank n and a lattice L ′ with X ′ ♯ ⊆ L ′ ⊆ X ′ Q , returns, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , isometries φ : X → X ′ with φL = L ′ . With probability at least 1 − ε these are all such isometries.

41.4 [paper new] Definition 41.4. Definition 41.4 (Barnes–Wall lattices) . Let l ≥ 1 and n = 2 l . √ √ • Let R = Z [ ⊆ R n , 2 ], v 1 = ( 2 , 0), v 2 = (1 , 1), M 1 = R v 1 + R v 2 , and let M = M ⊗ l 1 with tensor products over R , be the balanced Barnes–Wall lattice . The Barnes–Wall √ 2 x ∈ M } [ NRS01 , Section 5, lattices of rank n are L l = M ∩ Q n and L ′ l = { x ∈ Q n : Lemma 5.2]. √ • Let ⟨· , ·⟩ be the standard bilinear form on Q ( 2 ) n ; the form on L l and L ′ l is its restriction to Q n , unless stated otherwise. ( 0 1 ( 1 0 ) be two of the Pauli matrices; let E ∼ = 2 1+2 l be the • Let σ x = 1 0 ) and σ z = 0 − 1 + extraspecial 2-group [ NRS01 , Section 2] generated by the 2 l matrices 1 ⊗· · ·⊗ σ ⊗· · ·⊗ 1 with σ ∈{ σ x , σ z } , and J = σ x σ z ⊗ 1 ⊗· · · ⊗ 1, which is a complex structure on R n , as J 2 = − 1.

41.5 [paper new] Lemma 41.5. Lemma 41.5 (Properties of Barnes–Wall lattices) . √ 2 L ′ (a) We have M = L l ⊕ l and 2 L ′ l ⊆ L l ⊆ L ′ l , with [ L ′ l : L l ] = 2 n/ 2 . (b) For all e ∈ E we have ( e − 1) L ′ l ⊆ L l and ( e − 1) L l ⊆ 2 L ′ l ; and (1 + J ) L l = 2 L ′ l . (c) The lattice L l is integral with respect to 2 −⌈ l/ 2 ⌉ ⟨· , ·⟩ , and its dual with respect to this form is L ′ l if l is even and L l if l is odd. (d) The group E has order 2 n 2 , and its elements span Q n × n . These properties, and those in Corollary 41.6 , are well known; for the automorphism groups of the Barnes–Wall lattices see [ NRS01 , Section 5] and the references given there.

41.6 [paper new] Corollary 41.6. Corollary 41.6 (The group P ( L ′ l , L l )) . Let l ≥ 2 and X = L l , and let the form on X and on L ′ l , X ) = E , this group acts absolutely irreducibly, and l be 2 −⌈ l/ 2 ⌉ ⟨· , ·⟩ . Then P ( L ′ L ′ l = 1 2 (1+ J ) X ⊇ X ♯ . If l is even, then L ′ l = X ♯ , P ( X ♯ , X ) = E , and X is indecomposable.

42.1 [paper new] Proposition 42.1. Proposition 42.1 (The graph of an isometry as an orthogonal summand) . Let G 1 = U T G 2 U with symmetric positive definite matrices G 1 , G 2 ∈ Z m × m and U ∈ GL m ( Z ) , and let c ≥ 3 be an integer. Let M = { ( u, w ) ∈ Z m × Z m : w ≡ Uu mod c } , b ( ( u, w ) , ( u ′ , w ′ ) ) = 1 c ( u T G 1 u ′ + ( c − 1) w T G 2 w ′ ) . Then b is an integral form on M , and M is the orthogonal sum of { ( x, Ux ) : x ∈ Z m } , on which the form is x T G 1 x ′ , and of { ( − ( c − 1) z, Uz ) : z ∈ Z m } , on which it is ( c − 1) z T G 1 z ′ . 243

42.4 [paper new] Corollary 42.4. Corollary 42.4 (Orthogonal decomposition from a basis of small Gram–Schmidt norm) . There are an absolute constant C and a quantum algorithm that, given a symmetric positive definite matrix G ∈ Z m × m and 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , computes a matrix U with the properties stated in Theorem 31.1 . It runs in at most ( m 2 +1) log g + C β C steps and in quantum space at most β C , where √ g is the Gram–Schmidt norm of the standard basis of Z m with respect to the inner product x T Gy .

42.6 [paper new] Corollary 42.6. Corollary 42.6 (Isometries of Construction A lattices of codes with trivial hull) . (a) There are an absolute constant C and a quantum algorithm with the following properties. Let L be a lattice isometric to C + q Z m for an integer q ≥ 2 and a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0 . Given q , Gram matrices of L and of a lattice L ′ of rank m , and a number 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , the algorithm returns, in at most T m ( m, β ) + 2 (log 2 m ) C β C steps and in quantum space at most T 1 ( m, β ) , an isometry L → L ′ or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if L and L ′ are not isometric. (b) Let m ≥ 2 be even, p ≥ max ( m, 71) a prime, and C uniformly distributed among the subspaces of dimension m/ 2 of F m p . With probability at least 1 − 3 /p − 2 1 − m we have C ∩ C ⊥ = 0 and gap( C + p Z m ) < 4 . For odd primes q the isomorphism problem for the lattices in part (a) is reduced to that for Z m and to graph isomorphism in [ DG23 , Section 5], where lattices as in part (b) serve as a counterexample to [ DvW22 , Conjecture 7.1] (which is revised in [ DG23 , Section 6.1], with the hull-gap in place of the gap); for odd prime powers q , and for free codes if 4 ∤ q , see [ NTM25 , Section 4].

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

A [paper new] Theorem A. Theorem A (Computation and certification of the canonical filtration) . There are a constant C , which may depend on the constant c s of Definition 9.5 , a classical randomized algorithm Find with a sampling oracle, and a deterministic polynomial-time algorithm Verify with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , given by at most β bits, and m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ . (a) For every sampling oracle, every output of Find on Λ consists of the canonical filtration ( Y i ) of Λ and a string π of at most (2 kn ) Ck 2 β C bits such that Verify accepts (Λ , ( Y i ) , π ) . (b) Verify accepts no triple (Λ , ( Y ′ i ) , π ′ ) in which ( Y ′ i ) is a chain of sublattices other than the canonical filtration of Λ . (c) Every call of Find to the sampling oracle is made on a sampling instance of rank at most m ∗ and of at most ( m ∗ β ) C bits. If the sampling oracle is Gaussian, the expected number of steps of Find , a call counting as one step, is at most 2 C log 2 2 n ( m ∗ β ) C . The string π is called a certificate of the canonical filtration; it encodes sets of saturated submodules and certificates of bounds for canonical polygons in the sense of Definition 15.13 (Construction 24.6 ). Theorem A is proved in Part 3 . Its assertions remain true if C is increased; in the definitions of the numbers m ∗ of this part we take C ≥ 2, so that ln 2 n ≤ ln m ∗ and k 4 ≤ ln m ∗ . Moreover ln m ∗ ≤ C ( k 2 ln 2 n + k 4 ). Theorem 9.1 is deduced from Corollary 9.9 below, applied to a module lattice of rank d + m + 1.

## Units under review · full current arguments, with the parent version of every change

### 31.7 (changed in this step)

title: Theorem 31.7

statement: Theorem 31.7 (The group P ( X ♯ , X ); Barnes–Wall lattices) . Let X be an integral lattice of rank n ≥ 2 , let 0 < ε ≤ 1 2 , and let the inputs below have at most β bits, where β ≥ 2 . 194 (a) The group P ( X ♯ , X ) is a normal 2 -subgroup of O( X ) , and φ P ( X ♯ , X ) φ − 1 = P ( X ′ ♯ , X ′ ) for every isometry φ : X → X ′ . There is a quantum algorithm that, given ε and a Gram matrix of X , computes, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , elements of P ( X ♯ , X ) , which generate it with probability at least 1 − ε . (b) Suppose that the elements of P ( X ♯ , X ) span End X Q . There is a quantum algorithm that, given Gram matrices of X and of a lattice X ′ , and ε , returns, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , isometries X → X ′ . With probability at least 1 − ε these are all the isometries. (c) The hypothesis of (b) is satisfied by the Barnes–Wall lattices X (Definition 41.4 ) of rank n = 4 j ≥ 4 over Z , scaled so that the discriminant group X ♯ /X is isomorphic to F n/ 2 . 2 The lattices X in (c) are 2-modular, that is, isometric to X ♯ with twice the form (see the proof of Theorem 31.7 ); the Barnes–Wall lattices of rank 2 · 4 j over Z , such as E 8 , are unimodular in a suitable scaling (Lemma 41.5(b) and (c) ). For the lattices X in (c) other scalings reduce to the given one: if G is a rational Gram matrix of X with respect to a positive multiple of its form, then G and the Gram matrix of the lattice X ′ in (b) are multiplied by the number a > 0 with a n det G = 2 n/ 2 , which is rational because aG has integer entries. The following results are proved in Sections 39 , 40 and 42 ; the inputs Further results. have at most β bits, where β ≥ 2, and contain a number 0 < ε ≤ 1 2 . • Let A be a connected CM-order, and Λ an A -lattice of rank m over Z that is A - linearly isometric to the orthogonal sum A u of u copies of the standard A -lattice (Section 39.4 ). An A -linear isometry Λ → A u can be computed in at most T u ( m, β ) steps, with probability at least 1 − ε (Corollary 39.8 and Remark 39.9 ). For u = 1 it can be computed in classical polynomial time [ LS19 , Theorem 1.5]. For A = Z [ ζ ] this is the problem of Theorem 31.5 for Λ ′ = A u , except that an isometry is assumed to exist and only one is computed; neither statement is a special case of the other. The algorithm of Theorem 31.5 obtains all Z [ ζ ]-linear isometries, for arbitrary Λ and Λ ′ , from isometries of Λ ⊥ Λ ′ that interchange Λ and Λ ′ , and its bound contains the factor 2 u ( u +1) / 2 . That of Corollary 39.8 decomposes Λ, by means of the A -linear changes of sign, into u pairwise orthogonal submodules that are isomorphic to the standard A -lattice, and applies [ LS19 , Theorem 1.5] to each of them. • Theorem 31.5 is a special case of Theorem 40.3 , which concerns integral lattices Λ with an endomorphism π such that 2Λ ⊆ π Λ and π e Λ ⊆ 2Λ for some e ≥ 1. • Let G 1 = U T G 2 U with symmetric positive definite matrices G 1 , G 2 ∈ Z m × m and U ∈ GL m ( Z ), and let c ≥ 3 be an integer. The graph of U is an orthogonal summand of an integral lattice that is determined by G 1 , G 2 , c and the residue of U modulo c (Proposition 42.1 and Remark 42.2 ). • For a symmetric positive definite matrix G ∈ Z m × m , a matrix U as in Theorem 31.1 can be computed in quantum space at most β C ; the exponent in the bound for the number of steps depends on the Gram–Schmidt norm of the standard basis of Z m with respect to the inner product x T Gy (Corollary 42.4 ). 195 • For lattices L that are isometric to the Construction A lattice C + q Z m of a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0, where q is given, an isometry of L onto a given lattice, if there is one, can be computed in at most T m ( m, β )+2 (log 2 m ) C β C steps, with probability at least 1 − ε (Corollary 42.6 ). The reduction of this problem to the isomorphism problems for Z m and for graphs, the hull attack, is due to Ducas and Gibbons [ DG23 , Section 5] for odd primes q , and to Nishimura, Takashima and Miezaki [ NTM25 , Theorems 4.2 and 4.14, Corollary 4.10] for odd prime powers q and, for free codes, for all q that are not divisible by 4. Sections 32 to 35 contain the algorithm for stabilizers in finite 2-groups, Organization. the class states of pairs, their preparation, and the groups in which they hide the images of the groups O( L ; q ). The theorems above are proved in the following sections: Theorem 31.4 Section 36 Theorem 31.2(a) Section 37 Theorem 31.2(b) , Theorem 31.1 Section 39 Theorem 31.5 Section 40 Theorem 31.7 Section 41 The main statements depend on each other as follows; in those marked with an asterisk, and in parts (b) to (d) of Theorem 38.3 , the input contains full-rank sets. • Theorems 32.16 and 34.3 and Proposition 35.3 yield Theorem 36.3 ∗ , on generators of O( L ; q 0 ) for an admissible chain ( q j ) (Definition 35.2 ); Theorem 31.4 ∗ is obtained for the chain of powers of q . Theorems 36.3 and 37.13 yield Theorem 37.14 ∗ , on the groups O( L ; 2 r ). • Theorem 37.14 and Corollary 36.5 yield Theorem 31.2(a) ∗ and, with the proofs of Proposition 27.1 and Corollary 27.2 , Proposition 38.1 ∗ on list decoding. With the proof of Proposition 7.3 , Proposition 38.1 yields Proposition 38.2(a) ∗ on Gaussian sampling; with the proof of Proposition 7.5 , the latter yields Proposition 38.2(b) on short dual vectors, in which no full-rank set is given. With the proofs of Sections 28 and 30 , these statements yield Theorems 38.3 and 38.5 and Corollary 38.4 . • Proposition 38.2(b) yields Proposition 39.3 ; Proposition 39.3 and Theorem 37.14 yield Theorem 31.2(b) , hence Theorem 31.1 , which is used in the proof of Corollary 42.6 . • Theorem 36.3 yields Theorem 39.6 ∗ ; Proposition 39.3 and Theorem 39.6 yield Corol- lary 39.8 and Theorem 40.3 , hence Theorem 31.5 . Thus Theorem 31.5 is derived from Theorem 36.3 , for the admissible chain of Lemma 40.2 , and not from Theorem 31.4 . • Proposition 38.2(b) and Theorem 31.4 yield Theorem 41.3 , hence Theorem 31.7 .

uses: 31.1, 31.5, 4.10, 41.2, 41.3, 41.4, 41.5, 41.6

Proof of Theorem 31.7 . Isometries X → X ′ map X ♯ onto X ′ ♯ ; with Proposition 41.2(a) this gives the first two assertions of (a) . The rest of (a) , and (b) , follow from Theorem 41.3 for L = X ♯ and L ′ = X ′ ♯ ; if X ′ is not integral or not of rank n , there is no isometry. For L l , where l = 2 j , part (c) follows from Corollary 41.6 , as the lattice X of that corollary satisfies X ♯ /X ∼ = F n/ 2 2 by Lemma 41.5(a) and (c) ; the order of the discriminant group X ♯ /X determines the scaling. The case of L ′ l reduces to that of L l : the map 1 2 (1+ J ) is an isometry of X onto the lattice L ′ l with twice the form of X , as J T = − J and J 2 = − 1.

The paragraphs headed Further results and Organization in the printed statement belong to the introduction of Section 31: they announce results proved elsewhere (Corollaries 39.8, 42.4 and 42.6, Theorem 40.3, Proposition 42.1) and summarize how other sections depend on one another. They are not assertions of Theorem 31.7, whose assertions are (a), (b), (c) and the reduction of other scalings proved above; no result named only in those paragraphs is used.

parent dependencies: 1.5, 27.1, 27.2, 31.1, 31.2, 31.4, 31.5, 32.16, 35.2, 35.3, 36.3, 36.5, 37.14, 38.1, 38.2, 38.3, 38.4, 39.3, 39.6, 39.8, 4.10, 4.2, 40.2, 40.3, 41.2, 41.3, 41.4, 41.5, 41.6, 42.1, 42.4, 42.6, 7.3, 7.5, A, 34.3, 37.13, 38.5

parent contract: Theorem 31.7. Theorem 31.7 (The group P ( X ♯ , X ); Barnes–Wall lattices) . Let X be an integral lattice of rank n ≥ 2 , let 0 < ε ≤ 1 2 , and let the inputs below have at most β bits, where β ≥ 2 . 194 (a) The group P ( X ♯ , X ) is a normal 2 -subgroup of O( X ) , and φ P ( X ♯ , X ) φ − 1 = P ( X ′ ♯ , X ′ ) for every isometry φ : X → X ′ . There is a quantum algorithm that, given ε and a Gram matrix of X , computes, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , elements of P ( X ♯ , X ) , which generate it with probability at least 1 − ε . (b) Suppose that the elements of P ( X ♯ , X ) span End X Q . There is a quantum algorithm that, given Gram matrices of X and of a lattice X ′ , and ε , returns, in at most T n ( n, β ) steps and in quantum space at most T 1 ( n, β ) , isometries X → X ′ . With probability at least 1 − ε these are all the isometries. (c) The hypothesis of (b) is satisfied by the Barnes–Wall lattices X (Definition 41.4 ) of rank n = 4 j ≥ 4 over Z , scaled so that the discriminant group X ♯ /X is isomorphic to F n/ 2 . 2 The lattices X in (c) are 2-modular, that is, isometric to X ♯ with twice the form (see the proof of Theorem 31.7 ); the Barnes–Wall lattices of rank 2 · 4 j over Z , such as E 8 , are unimodular in a suitable scaling (Lemma 41.5(b) and (c) ). For the lattices X in (c) other scalings reduce to the given one: if G is a rational Gram matrix of X with respect to a positive multiple of its form, then G and the Gram matrix of the lattice X ′ in (b) are multiplied by the number a > 0 with a n det G = 2 n/ 2 , which is rational because aG has integer entries. The following results are proved in Sections 39 , 40 and 42 ; the inputs Further results. have at most β bits, where β ≥ 2, and contain a number 0 < ε ≤ 1 2 . • Let A be a connected CM-order, and Λ an A -lattice of rank m over Z that is A - linearly isometric to the orthogonal sum A u of u copies of the standard A -lattice (Section 39.4 ). An A -linear isometry Λ → A u can be computed in at most T u ( m, β ) steps, with probability at least 1 − ε (Corollary 39.8 and Remark 39.9 ). For u = 1 it can be computed in classical polynomial time [ LS19 , Theorem 1.5]. For A = Z [ ζ ] this is the problem of Theorem 31.5 for Λ ′ = A u , except that an isometry is assumed to exist and only one is computed; neither statement is a special case of the other. The algorithm of Theorem 31.5 obtains all Z [ ζ ]-linear isometries, for arbitrary Λ and Λ ′ , from isometries of Λ ⊥ Λ ′ that interchange Λ and Λ ′ , and its bound contains the factor 2 u ( u +1) / 2 . That of Corollary 39.8 decomposes Λ, by means of the A -linear changes of sign, into u pairwise orthogonal submodules that are isomorphic to the standard A -lattice, and applies [ LS19 , Theorem 1.5] to each of them. • Theorem 31.5 is a special case of Theorem 40.3 , which concerns integral lattices Λ with an endomorphism π such that 2Λ ⊆ π Λ and π e Λ ⊆ 2Λ for some e ≥ 1. • Let G 1 = U T G 2 U with symmetric positive definite matrices G 1 , G 2 ∈ Z m × m and U ∈ GL m ( Z ), and let c ≥ 3 be an integer. The graph of U is an orthogonal summand of an integral lattice that is determined by G 1 , G 2 , c and the residue of U modulo c (Proposition 42.1 and Remark 42.2 ). • For a symmetric positive definite matrix G ∈ Z m × m , a matrix U as in Theorem 31.1 can be computed in quantum space at most β C ; the exponent in the bound for the number of steps depends on the Gram–Schmidt norm of the standard basis of Z m with respect to the inner product x T Gy (Corollary 42.4 ). 195 • For lattices L that are isometric to the Construction A lattice C + q Z m of a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0, where q is given, an isometry of L onto a given lattice, if there is one, can be computed in at most T m ( m, β )+2 (log 2 m ) C β C steps, with probability at least 1 − ε (Corollary 42.6 ). The reduction of this problem to the isomorphism problems for Z m and for graphs, the hull attack, is due to Ducas and Gibbons [ DG23 , Section 5] for odd primes q , and to Nishimura, Takashima and Miezaki [ NTM25 , Theorems 4.2 and 4.14, Corollary 4.10] for odd prime powers q and, for free codes, for all q that are not divisible by 4. Sections 32 to 35 contain the algorithm for stabilizers in finite 2-groups, Organization. the class states of pairs, their preparation, and the groups in which they hide the images of the groups O( L ; q ). The theorems above are proved in the following sections: Theorem 31.4 Section 36 Theorem 31.2(a) Section 37 Theorem 31.2(b) , Theorem 31.1 Section 39 Theorem 31.5 Section 40 Theorem 31.7 Section 41 The main statements depend on each other as follows; in those marked with an asterisk, and in parts (b) to (d) of Theorem 38.3 , the input contains full-rank sets. • Theorems 32.16 and 34.3 and Proposition 35.3 yield Theorem 36.3 ∗ , on generators of O( L ; q 0 ) for an admissible chain ( q j ) (Definition 35.2 ); Theorem 31.4 ∗ is obtained for the chain of powers of q . Theorems 36.3 and 37.13 yield Theorem 37.14 ∗ , on the groups O( L ; 2 r ). • Theorem 37.14 and Corollary 36.5 yield Theorem 31.2(a) ∗ and, with the proofs of Proposition 27.1 and Corollary 27.2 , Proposition 38.1 ∗ on list decoding. With the proof of Proposition 7.3 , Proposition 38.1 yields Proposition 38.2(a) ∗ on Gaussian sampling; with the proof of Proposition 7.5 , the latter yields Proposition 38.2(b) on short dual vectors, in which no full-rank set is given. With the proofs of Sections 28 and 30 , these statements yield Theorems 38.3 and 38.5 and Corollary 38.4 . • Proposition 38.2(b) yields Proposition 39.3 ; Proposition 39.3 and Theorem 37.14 yield Theorem 31.2(b) , hence Theorem 31.1 , which is used in the proof of Corollary 42.6 . • Theorem 36.3 yields Theorem 39.6 ∗ ; Proposition 39.3 and Theorem 39.6 yield Corol- lary 39.8 and Theorem 40.3 , hence Theorem 31.5 . Thus Theorem 31.5 is derived from Theorem 36.3 , for the admissible chain of Lemma 40.2 , and not from Theorem 31.4 . • Proposition 38.2(b) and Theorem 31.4 yield Theorem 41.3 , hence Theorem 31.7 .

parent proof:

Proof of Theorem 31.7 . Isometries X → X ′ map X ♯ onto X ′ ♯ ; with Proposition 41.2(a) this gives the first two assertions of (a) . The rest of (a) , and (b) , follow from Theorem 41.3 for L = X ♯ and L ′ = X ′ ♯ ; if X ′ is not integral or not of rank n , there is no isometry. For L l , where l = 2 j , part (c) follows from Corollary 41.6 , as the lattice X of that corollary satisfies X ♯ /X ∼ = F n/ 2 2 by Lemma 41.5(a) and (c) ; the order of the discriminant group X ♯ /X determines the scaling. The case of L ′ l reduces to that of L l : the map 1 2 (1+ J ) is an isometry of X onto the lattice L ′ l with twice the form of X , as J T = − J and J 2 = − 1.

### Retired 26.2

parent statement: Definition 26.2. Definition 26.2 (Number fields; complex conjugations) . Let K be a number field of degree n , with ring of integers O K and root discriminant rd K = | ∆ K | 1 /n , where ∆ K is the discriminant; let σ run through the n embeddings of K into C . • If K is Galois over a totally real subfield, let c σ , for every σ , be the unique automor- phism of K with σ ( c σ ( x )) = σ ( x ) for all x ∈ K . In this case the c σ are the complex conjugations of K , where c σ is the identity if σ is real; let C be their set and k = | C | their number, and put Z = k + ln 2 n . (P • On K we use the norm ∥ x ∥ = σ | σ ( x ) | 2 ) 1 / 2 induced by the canonical embedding. Fractional ideals are nonzero. For a fractional ideal I of O K let Nm ( I ) be its absolute norm, and λ 1 ( I ) = min {∥ x ∥ : 0 ̸ = x ∈ I } its first minimum. • A number field that is Galois over a totally real subfield is given by a Z -basis of O K , the multiplication table of this basis and the matrices of the elements of C ; fractional ideals are given by Z -bases. If K is given in this way, its elements, including those of the given bases of subfields of K and of their fractional ideals, are given by their coordinates with respect to the given basis of O K . If the output of an algorithm is required to consist of elements of a given fractional ideal I , these elements are represented by their coordinates with respect to the given basis of I . For K = Q [ x ] / ( x n + 1), with n a power of two, the norm ∥·∥ is √ n times the norm of Part 2 , the Euclidean norm of the vector of coefficients. For an embedding σ let ¯ σ be the embedding x ↦ σ ( x ) , and let στ = σ ◦ τ for an automorphism τ of K . A number field K is Galois over a totally real subfield if and only if for every σ there is an automorphism c σ of K with σc σ = ¯ σ , and then c σ is unique; totally real fields, CM fields and Galois extensions of Q have this property. Indeed, if K is Galois over a totally real subfield, then σ and ¯ σ agree on it, so that ¯ σ = στ for an element τ = c σ of the Galois group, which is unique because σ is injective; conversely, if the c σ exist, then the fixed field F 0 of the group generated by them is totally real, because σ ( x ) = σ ( c σ ( x )) = ¯ σ ( x ) for x ∈ F 0 , and K is Galois over F 0 . An automorphism c σ with σc σ = ¯ σ exists if and only if σ ( K ) is closed under complex conjugation; hence the number fields that are Galois over a totally real subfield are those that are closed under complex conjugation in the sense of [ MSD20 , Section 1.2.1]. The automorphism c σ may depend on σ (Example 29.5 ).

(The source gives the argument in surrounding text.)

former consumers: none

### Retired 29.1

parent statement: Definition 29.1. Definition 29.1 (Notation for K R ) . Let K be a number field of degree n ; as in Section 26.1 , ¯ σ is the embedding x ↦ σ ( x ), and στ = σ ◦ τ for an automorphism τ of K . • We identify K R = K ⊗ R with the ring of all x = ( x σ ) σ ∈ C n with x ¯ σ = x σ , so that x σ = σ ( x ) for x ∈ K . σ x σ and ¯ x = ( x σ ) σ . An automorphism τ of K acts on K R by ( τx ) σ = • Let Tr x = P x στ . 181 • Norms ∥ x ∥ and determinants det of lattices are taken with respect to the inner product σ x σ y σ on K R , which induces on K the norm of Definition 26.2 . ⟨ x, y ⟩ = P • For a fractional ideal I of O K let I ∨ = { x ∈ K : Tr ( xI ) ⊆ Z } be the dual ideal ; O ∨ K is the codifferent, or inverse different, of K .

(The source gives the argument in surrounding text.)

former consumers: none

### Retired 30.5

parent statement: Proposition 30.5. Proposition 30.5 (Short vectors in ideals of subfields) . There is an absolute constant C with the following property. Let K be a number field of degree n that is Galois over a totally real subfield, and F a subfield of K , of degree n F ; let the norm, λ 1 and rd F be defined for F , and k and Z for K , as in Definition 26.2 . There is a Las Vegas quantum algorithm that, given K , a Q -basis of F and a fractional ideal I of the ring of integers of F , of at most β bits in total, computes linearly independent y 1 , . . . , y n F ∈ I with ∥ y i ∥≤ CnZ 1 / 2 rd F λ 1 ( I ) . The expected number of its steps is at most k log n T ( n, β ) , and the number of its qubits is at most T ( n, β ) .

Proof. Let Nm F , ∥·∥ F , I ∨ and F R be defined for F as in Definitions 26.2 and 29.1 ; we identify F R with the real subspace of K R spanned by F , on which x σ depends only on the restriction of σ to F . Step 1: the form. Let m = I ∨ O K , and let θ and T be as in the proof of Theorem 26.3(a) for m . As Nm ( a O K ) = Nm F ( a ) n/n F for every fractional ideal a of the ring of integers of F , ( 29.1 ) for F gives Nm ( m ) 1 /n = Nm F ( I ∨ ) 1 /n F = rd − 1 F Nm F ( I ) − 1 /n F . Every embedding of F into C is the restriction of n/n F embeddings of K , so that ∥ x ∥ 2 = ( n/n F ) ∥ x ∥ 2 F on F R ; hence the inner product b F = ( n F /n ) b ω satisfies 7 8 ∥ x ∥ 2 F ≤ b F ( x, x ) ≤ 9 8 ∥ x ∥ 2 F . The restriction of b θ to I ∨ ⊆ m is integral, and 2 b θ ≤ 8 3 T ( n/n F ) b F on F . Step 2: the algorithm and the norms. As in the proof of Theorem 26.3(b) , execute the algorithm of Proposition 7.5 for the restriction of b θ to I ∨ , and that of Proposition 30.1 for the restriction of 2 b θ , the inner product b F and the width s with s 2 = 8 3 T ( n/n F ) s 2 n F , where s n F is defined as s n in that proof, with n F in place of n ; the hypothesis on s holds by the choice of s n F and by Step 1. This yields linearly independent y ′ 1 , . . . , y ′ n F in the dual lattice of I ∨ with respect to b F such that b F ( y ′ i , y ′ i ) ≤ 2 n F s 2 ≤ 96 n n F T . Let ι F be the linear bijection of F R with Tr F/ Q ( ι F ( y ) x ) = b F ( y, x ) for all x . Return the vectors y i = ι F ( y ′ i ) ∈ ( I ∨ ) ∨ = I . The proof of Lemma 29.10 shows that ∥ ι F ( y ) ∥ 2 F ≤ 9 8 b F ( y, y ), because F R is closed under x ↦ ¯ x . By ( 30.2 ), and by ( 29.1 ) for F , ∥ y i ∥ 2 F ≤ 108 n n F T ≤ 216 A K n n F rd 2 F Nm F ( I ) 2 /n F ≤ 216 A K n rd 2 F λ 1 ( I ) 2 . 189 Here A K ≤ CnZ , by ( 30.1 ) , and the expected number of steps and the number of qubits are bounded as in the proof of Theorem 26.3 .

former consumers: none

### Retired 30.6

parent statement: Proposition 30.6. Proposition 30.6 (Gaussian sampling on ideals) . There are an absolute constant C and quantum algorithms I 0 and I 1 with the following properties. Let K be a number field of degree n that is Galois over a totally real subfield, I a fractional ideal of O K , and 0 < ε ≤ 1 2 a rational number. (a) Given K , I and ε , of at most β bits in total, I 0 computes an advice string of poly ( β ) bits, in an expected number of at most k log n T ( n, β ) steps, with at most T ( n, β ) qubits. (b) Given K , I , ε , a point u ∈ K and a rational number s 2 with s 2 ≥ CnZ ( n + ln(1 /ε ) ) rd 2 K Nm( I ) 2 /n , of at most β bits in total, and the output of I 0 , the algorithm I 1 returns, in at most T ( n, β ) steps and with at most T ( n, β ) qubits, an element of I whose distribution, conditionally on the output of I 0 and on all previous executions of I 1 , is within statistical distance 2 ε of the discrete Gaussian D I,s,u with respect to the norm ∥·∥ . For K = Q [ x ] / ( x n + 1), with n a power of two, we have Z = 1 + ln 2 n and rd K = n , and the ) 1 / 2 Nm ( I ) 1 /n . With n − 1 / 2 times lower bound for s is of order n 3 / 2 ( ln 2 n ) 1 / 2 ( n + ln (1 /ε ) the norm ∥·∥ , the ideal I is a module lattice of rank one (Remark 26.4(d) ); it is semistable (Lemma 11.5(b) ), so that η det ( I ) is the normalized determinant nd ( I ) (Definition 9.3 ), which is n − 1 / 2 rd 1 / 2 Nm ( I ) 1 /n = Nm ( I ) 1 /n . Hence the algorithm of Theorem B(d) samples from K D I,s,u , with respect to ∥·∥ and within statistical distance ε , for all s ≥ ς ε ( n ) n 1 / 2 Nm ( I ) 1 /n with s 2 ∈ Q , where ς ε ( n ) is of order ( n + ln (1 /ε ) ) 1 / 2 (Definition 11.7 ); this lower bound is smaller than that of the proposition by a factor of order n (ln 2 n ) 1 / 2 .

Proof. Step 1: the algorithms. Let m = I ∨ , so that m ∨ = I . Algorithm I 0 computes θ , T and ( χ i ) as in the proof of Theorem 26.3(b) , and, by the algorithm of Lemma 29.8(b) for η = ε/ (16 kn ), a family ˜ ω . Let ˜ ι be the linear bijection of K R with Tr ( ˜ ι ( y ) x ) = b ˜ ω ( y, x ) for all x ; it maps the dual lattice of m with respect to b ˜ ω onto I . Algorithm I 1 applies Proposition 7.3 to the form 2 b θ on m , the set ( 1 2 χ i ), the inner product b ˜ ω , the width s , the error bound ε and the center ˜ ι − 1 ( u ), and returns z = ˜ ι ( y ) for the sample y . Let Q be the quadratic form on K R with Q ( ˜ ι ( y )) = b ˜ ω ( y, y ) for all y . The distribution of z is within ε of the distribution on I with probabilities proportional to exp ( − πQ ( z − u ) /s 2 ) . Step 2: condition ( 7.1 ) . As 2 b θ ≤ 8 3 T b ω ≤ 3 T ⟨· , ·⟩≤ 4 T b ˜ ω , the operators that represent 2 b θ with respect to ⟨· , ·⟩ and to b ˜ ω , as in Section 7.1 , have trace at most 4 nT and norm at most 4 T . By ( 30.2 ) and ( 29.1 ) we have T ≤ CnZ rd 2 K Nm ( I ) 2 /n . Hence ( 7.1 ) holds for both inner products, if the constant C of the proposition is large enough; and δ = ρ 1 /s ( m \ 0) ≤ ε 2 / 32 ≤ ε/ 64, by Lemma 7.2(b) for ⟨· , ·⟩ and x = 2 ln (8 /ε ). The proof of Lemma 7.2 does not use the rationality of the Gram matrix of ⟨· , ·⟩ . Step 3: comparison of the distributions. The numbers Q ( z ) and ∥ z ∥ 2 are the squared norms of the linear form x ↦ Tr ( zx ) with respect to b ˜ ω and ⟨· , ·⟩ , respectively. By Lemma 29.8(a) for ˜ ω , where kη = ε/ (16 n ), it follows that | Q ( z ) −∥ z ∥ 2 | ≤ η ′ ∥ z ∥ 2 for η ′ = ε/ (8 n ). The dual lattice of I is { ¯ x : x ∈ m } . For z ∼D I,s,u let f = exp ( π ( ∥ z − u ∥ 2 − Q ( z − u )) /s 2 ) and g = exp ( πη ′ ∥ z − u ∥ 2 /s 2 ); then g − 1 ≤ f ≤ g . By the proof of Lemma A.2(b) , applied to the identity operator, and by Lemma A.2(a) , E g ≤ (1 − η ′ ) − n/ 2 1 + δ 8 ε. 1 − δ ≤ e ε/ 15 1 + ε/ 64 1 − ε/ 64 ≤ 1 + 1 190 As | f − 1 | ≤ g − 1, the statistical distance between D I,s,u and the distribution with probabilities proportional to exp ( − πQ ( z − u ) /s 2 ) is 1 2 E | f/ E f − 1 | ≤ E | f − 1 | / E f ≤ 1 8 ε/ (1 − 1 8 ε ) ≤ ε. These bounds hold for every output of I 0 , hence conditionally on this output and on all previous executions of I 1 (Convention A.9 ); the numbers of steps and of qubits are bounded as in the proof of Theorem 26.3 . 191

former consumers: none

### Retired 38.3

parent statement: Theorem 38.3. Theorem 38.3 (Bounds for integral lattices) . Let b be an integral form on a lattice Λ of rank m ≥ 1 , given by its Gram matrix on a basis of Λ , let k − 1 be the rank of this matrix modulo 2 , and let 0 < ε ≤ 1 2 be a rational number. Let R 1 be a real number with 1 ≤ R 1 ≤ 12 m and R 2 1 ∈ Q , ( χ i ) a full-rank set in Λ ♯ of Gram–Schmidt norm at most R 1 , and 0 ≤ τ ≤ 1 2 a rational number. In each part let β ≥ 2 bound the bit length of the input, and put T k,R = ( km ) log R T 0 ( m, β ) , R = max ( R 2 1 , min(1 /τ, 10 m ) ) , with the convention min(1 /τ, 10 m ) = 10 m for τ = 0 . (a) (Short dual vectors) There is a Las Vegas quantum algorithm that computes from the Gram matrix, in an expected number of at most T 1 ( m, β ) steps and in quantum space at most T 1 ( m, β ) , a full-rank set in Λ ♯ of norm at most 12 m and a basis of Λ ♯ of Gram–Schmidt norm at most 12 m . (b) (List decoding) There is a quantum algorithm that, given the Gram matrix, ( χ i ) , R 2 1 , τ , ε and a target t ∈ Λ Q , returns, in at most T k,R steps and in quantum space at most β C , a set of points of Λ within distance 1 − τ of t . With probability at least 1 − ε it is the set of all these points. (c) (Gaussian sampling) Let Σ be a positive definite operator on Λ R that is symmetric with respect to b and has a rational matrix, let c ∈ Λ Q , and suppose that (Tr Σ − 1 ) 1 / 2 + ( 28 ln(2 /ε ) ∥ Σ − 1 ∥ ) 1 / 2 ≤ (1 − τ ) (8 π ) 1 / 2 . (Width for radius 1 − τ ) There is a quantum algorithm that, given the Gram matrix, ( χ i ) , R 2 1 , τ , ε , Σ and c , returns, in at most T k,R steps and in quantum space at most T k,R , an element of Λ ♯ √ whose distribution is within statistical distance ε of D Λ ♯ , Σ ,c . Moreover, there is a √ y D Λ ♯ , Σ ,c ( y ) 1 / 2 | y ⟩⊗ unitary circuit of size at most T k,R that maps | 0 ⟩ to within ε of P | 0 ⟩ , where y is represented by the integers b ( y, e i ) for the given basis ( e i ) of Λ . 230 (d) (Unimodular summands) There is a quantum algorithm that, given the Gram matrix, ( χ i ) , R 2 1 and ε , returns, in at most ( km ) log R 2 1 T 0 ( m, β ) steps and in quantum space at most β C , pairwise orthogonal unimodular summands of Λ . With probability at least 1 − ε they are all the indecomposable unimodular summands of Λ . For R 1 = 12 m and τ = 0 the bounds in (b) , (c) and (d) hold with T k ( m, β ) in place of T k,R and of ( km ) log R 2 1 T 0 ( m, β ) .

Proof. (a) Execute the algorithm of Proposition 38.2(b) with ε = 1 2 until its output is not ‘failure’, and apply Lemma A.1 ; the expected number of executions is at most two. (b) If τ ≥ 1 / (10 m ), let C 0 be the circuit of Proposition 38.1(a) ; otherwise let C 0 be that of Proposition 38.1(b) , followed by the deletion, from its output, of the elements z with b ( z, z ) > (1 − τ ) 2 . Execute C 0 , and return the points t − z for the z in its output. As R ≤ 144 m 2 and q ≤ Cm 5 / 2 , by Lemma 37.15(a) the size of C 0 is at most ( km ) log R poly ( β ), and its space is at most poly( β ). (c) The proof is that of Theorem 26.1(b) , with ϱ = 1 − τ , with the circuit C 0 of the proof of (b) , constructed for 2 − 8 ε 2 in place of ε , and with ( Width for radius 1 − τ ) in place of ( Width for radius 1 ). The size of the circuit is that of C 0 up to a factor poly( β ). (d) Apply Theorem 31.2(a) to Λ ⊆ Λ ♯ , with ( χ i ) as the full-rank set in L and in N ♯ ; as R 1 ≥ 1, the number denoted by R in that theorem is at most R 2 1 . Here dim F 2 (Λ+2Λ ♯ ) / 2Λ ♯ = k − 1, so that the number denoted by k in that theorem is max (1 , k − 1) ≤ k ; the bound on the number of steps follows from Lemma 37.15(a) . For R 1 = 12 m and τ = 0 we have R = R 2 1 = 144 m 2 , and ( km ) log 144 ≤ poly( β ).

former consumers: 31.7

### Retired 38.4

parent statement: Corollary 38.4. Corollary 38.4 (Bound for the Gaussian sampler) . There are quantum algorithms A 0 and A 1 with the following properties. Let b be an integral form on a lattice Λ of rank m ≥ 1 with basis ( e i ) , let Σ be a positive definite operator on Λ R that is symmetric with respect to b and has a rational matrix, let c ∈ Λ Q , let 0 < ε ≤ 1 2 be a rational number, and suppose that √ (Tr Σ − 1 ) 1 / 2 + ( 28 ln(2 /ε ) ∥ Σ − 1 ∥ ) 1 / 2 ≤ (4 π ) 1 / 2 . (Width for radius 1 / 2) (a) Given the Gram matrix of b , of at most β bits, where β ≥ 2 , the algorithm A 0 computes an advice string χ of poly ( β ) bits. The expected number of steps and the quantum space are at most T 1 ( m, β ) . (b) Given the Gram matrix, Σ , c and ε , of at most β bits in total, and the output χ of A 0 , the algorithm A 1 returns, in at most T 1 ( m, β ) steps and in quantum space at most T 1 ( m, β ) , an element y of Λ ♯ , represented by the integers b ( y, e i ) , which have poly ( β ) bits. Conditionally on χ and on all previous executions of A 1 , the distribution of y is √ within statistical distance ε of D Λ ♯ , Σ ,c . √ 2 ) in place This is Corollary 1.5 with T 1 ( m, β ) in place of T ( m, β ), ( Width for radius 1 / of ( Width ) , and the quantum space in place of the number of qubits. Neither of the two √ conditions implies the other: for Σ = s 2 , condition ( Width for radius 1 / 2 ) is the weaker one for fixed ε and large m , and the stronger one for fixed m and small ε . The algorithm A 1 applies that of Theorem 38.3(c) to the form 2 b , for which k = 1; distance 1 with respect √ to 2 b is distance 1 / 2 with respect to b . Applied to b itself, with R 1 = 12 m and τ = 0, that algorithm requires only ( Width for radius 1 − τ ) , in which (8 π ) 1 / 2 takes the place of (4 π ) 1 / 2 , and takes at most T k ( m, β ) steps, where k − 1 is the rank modulo 2 of the Gram matrix of b . 231

Proof. Let A 0 be the algorithm of Theorem 38.3(a) ; the advice string is the full-rank set ( χ i ) that it returns. With respect to the integral form 2 b , whose Gram matrix vanishes modulo 2, the dual of Λ is 1 2 Λ ♯ , and ( 1 2 χ i ) has norm at most 12 m . Let A 1 execute 1 the algorithm of Theorem 38.3(c) for 2 b , ( 1 2 χ i ), R 1 = 12 m , τ = 0, 2 Σ and 1 2 c , and return y = 2 y ′ for its output y ′ . Condition ( Width for radius 1 − τ ) for 1 2 Σ and τ = 0 √ is ( Width for radius 1 / 2 ) , and 2 b ( y ′ , e i ) = b ( y, e i ). The distribution of y is as required, because 2 b ( y ′ − 1 2 c, 2Σ − 1 ( y ′ − 1 2 c )) = b ( y − c, Σ − 1 ( y − c )); the bound holds conditionally, as in the proof of Corollary 1.5 .

former consumers: 31.7

### Retired 38.5

parent statement: Theorem 38.5. Theorem 38.5 (Bounds for ideals) . There are an absolute constant C , quantum algorithms for the problems (a) , (b) and (c) , and quantum algorithms I 0 and I 1 with the properties stated in (d) ; in all four parts K is a number field of degree n that is Galois over a totally real subfield. The algorithms for (a) , (b) and (c) are Las Vegas algorithms; on an input of at most β bits, where β ≥ 2 , each of them runs in an expected number of at most | C | log n T 1 ( n, β ) steps and in quantum space at most T 1 ( n, β ) . (a) (Sums of Hermitian scaled trace forms) Given K and a fractional ideal m of O K , compute elements θ c ∈ K with c ( θ c ) = θ c , for c ∈ C , and a rational number a > 0 such ( θ c x c ( y ) ) is integral on m , and c ∈ C Tr K/ Q that the form b ( x, y ) = P 1 for all x ∈ K , a ≤ CnZ Nm( m ) − 2 /n . 3 a ∥ x ∥ 2 ≤ b ( x, x ) ≤ a ∥ x ∥ 2 (b) (Short vectors) Given K and a fractional ideal I of O K , compute linearly independent y 1 , . . . , y n ∈ I with ∥ y i ∥≤ Cn 3 / 2 Z 1 / 2 rd K Nm( I ) 1 /n ≤ CnZ 1 / 2 rd K λ 1 ( I ) . (c) (Subfields) Given K , a Q -basis of a subfield F of K , of degree n F , and a fractional ideal I of the ring of integers of F , compute linearly independent y 1 , . . . , y n F ∈ I with ∥ y i ∥≤ CnZ 1 / 2 rd F λ 1 ( I ) , where norms, λ 1 and rd F are defined for F as in Definition 26.2 , and Z is defined for K . (d) (Gaussian sampling) Let I be a fractional ideal of O K , and 0 < ε ≤ 1 2 a rational number. Given K , I and ε , of at most β bits in total, the algorithm I 0 computes an advice string of poly ( β ) bits, in an expected number of at most | C | log n T 1 ( n, β ) steps and in quantum space at most T 1 ( n, β ) . Given K , I , ε , a point u ∈ K and a rational number s 2 with s 2 ≥ CnZ ( n + ln(1 /ε ) ) rd 2 K Nm( I ) 2 /n , of at most β bits in total, and the output of I 0 , the algorithm I 1 returns, in at most T 1 ( n, β ) steps and in quantum space at most T 1 ( n, β ) , an element of I whose distribution, conditionally on the output of I 0 and on all previous executions of I 1 , is within statistical distance 2 ε of the discrete Gaussian D I,s,u with respect to the norm ∥·∥ .

Proof. With T ( n, β ) in place of T 1 ( n, β ) and the number of qubits in place of the quantum space, parts (a) and (b) are Theorem 26.3 , part (c) is Proposition 30.5 , and part (d) is 232 Proposition 30.6 . In the proofs of these statements the integral form in every execution of the circuit of Proposition 7.3 and of the algorithm of Proposition 30.1 is 2 b ′ for an integral form b ′ ; so its Gram matrix vanishes modulo 2. By Proposition 38.2 for k = 1, each of these executions, and each execution of the algorithm of Proposition 7.5 , runs in at most n 2 log n poly( β ) steps and in quantum space at most n 2 log n poly( β ).

former consumers: 31.7

### Retired 39.8

parent statement: Corollary 39.8. Corollary 39.8 (Isometries onto A u ) . Let A be a connected CM-order of rank n , let u ≥ 1 and m = un , and let Λ be an A -lattice that is isomorphic to the orthogonal sum A u of u copies of the standard A -lattice. Let A be given by the multiplication table of a Z -basis and the matrix of x ↦ ¯ x , as in [ LS19 , Section 1], and Λ by the Gram matrix of a basis and the matrices, in this basis, of multiplication by the elements of the given basis of A ; let 0 < ε ≤ 1 2 . There is a quantum algorithm that, given this input, of at most β bits in total, where β ≥ 2 , runs in at most T u ( m, β ) steps and in quantum space at most T 1 ( m, β ) , and with probability at least 1 − ε returns an A -linear isometry Λ → A u . For u = 1 such an isometry can be computed in classical polynomial time by the algorithm of Lenstra and Silverberg [ LS19 , Theorem 1.5]; our proof reduces the general case to this one. For the relation to the algorithm of Theorem 31.5 in the case A = Z [ ζ ] see Section 31.1 .

Proof. Take the pair N = L = Λ, with the endomorphism structure Ωthat consists of the sets { ω } for the given matrices ω of multiplication. The ring r of A -linear endomorphisms of Λ has rank D = u 2 n = um . As b ( ax, y ) = b ( x, ¯ ay ), the orthogonal complement of a 236 submodule is a submodule; so p ↦ p Λ is a bijection of B Ω (Λ , Λ) onto the set of orthogonal summands of Λ that are submodules; compare [ Eic52 , Satz 3]. An A -linear isometry Λ → A u maps them to those of A u . Among the latter are the u copies of A , which are pairwise orthogonal, with sum A u . None of them is the orthogonal sum of two nonzero submodules: if A = I 1 ⊥ I 2 with ideals I i , and 1 = e 1 + e 2 with e i ∈ I i , then e 1 e 2 ∈ I 1 ∩ I 2 = 0, so that e 2 1 = e 1 ; as A is connected, e 1 ∈{ 0 , 1 } , and I 1 = 0 or I 2 = 0. Hence B Ω (Λ , Λ), whose elements commute with each other and which is closed under products (Theorem 33.2(c) , Proposition 35.3(e) ), has exactly u atoms p i (compare, over maximal orders, [ vGvW25 , Theorem 3.3]), and each p i Λ is isomorphic to the standard A -lattice. Compute elements of O(Λ; 2 r ) by the algorithms of Proposition 39.3 and Theorem 39.6 , each with ε/ 2, and from them a list of projections as in Construction 36.4 ; return the zero map if the first algorithm returns ‘failure’. The list has at most u members, as in the proof of Corollary 5.3 , and with probability at least 1 − ε it consists of the p i . For each member p of the list, p Λ is an A -lattice, and the algorithm of [ LS19 , Theorem 1.5] computes in polynomial time an A -linear isometry φ p of p Λ onto A or decides that there is none; in the second case put φ p = 0. Return the map Λ → A u whose components are the φ p p , followed by zero maps if the list has fewer than u members. The bounds follow from Proposition 39.3 and Theorem 39.6 , where j 0 = 0 and D 2 log m = ( um ) 2 log m .

former consumers: 31.7

### Retired 42.1

parent statement: Proposition 42.1. Proposition 42.1 (The graph of an isometry as an orthogonal summand) . Let G 1 = U T G 2 U with symmetric positive definite matrices G 1 , G 2 ∈ Z m × m and U ∈ GL m ( Z ) , and let c ≥ 3 be an integer. Let M = { ( u, w ) ∈ Z m × Z m : w ≡ Uu mod c } , b ( ( u, w ) , ( u ′ , w ′ ) ) = 1 c ( u T G 1 u ′ + ( c − 1) w T G 2 w ′ ) . Then b is an integral form on M , and M is the orthogonal sum of { ( x, Ux ) : x ∈ Z m } , on which the form is x T G 1 x ′ , and of { ( − ( c − 1) z, Uz ) : z ∈ Z m } , on which it is ( c − 1) z T G 1 z ′ . 243

Proof. Both sets lie in M . For ( u, w ) ∈ M the vectors z = 1 c ( U − 1 w − u ) and x = u + ( c − 1) z are integral, and ( u, w ) = ( x, Ux ) + ( − ( c − 1) z, Uz ). As ( Ux ) T G 2 Uz = x T G 1 z , the two sets are orthogonal, and the form on them is as stated, because ( c − 1) 2 + ( c − 1) = c ( c − 1). Proposition 42.1 may be compared with Kani’s lemma on isogenies [ Rob22 , Lemma 3.6].

former consumers: 31.7

### Retired 42.4

parent statement: Corollary 42.4. Corollary 42.4 (Orthogonal decomposition from a basis of small Gram–Schmidt norm) . There are an absolute constant C and a quantum algorithm that, given a symmetric positive definite matrix G ∈ Z m × m and 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , computes a matrix U with the properties stated in Theorem 31.1 . It runs in at most ( m 2 +1) log g + C β C steps and in quantum space at most β C , where √ g is the Gram–Schmidt norm of the standard basis of Z m with respect to the inner product x T Gy .

Proof. Apply Theorem 31.2(a) to N = L = ( Z m , G ). As L ⊆ L ♯ , the standard basis is a full-rank set in L and in N ♯ ; so R = g , where g ≥ 1 because det G ≥ 1. The matrix U is constructed as in the proof of Theorem 31.1 .

former consumers: 31.7

### Retired 42.6

parent statement: Corollary 42.6. Corollary 42.6 (Isometries of Construction A lattices of codes with trivial hull) . (a) There are an absolute constant C and a quantum algorithm with the following properties. Let L be a lattice isometric to C + q Z m for an integer q ≥ 2 and a linear code C ⊆ ( Z /q ) m with trivial hull, that is, C ∩ C ⊥ = 0 . Given q , Gram matrices of L and of a lattice L ′ of rank m , and a number 0 < ε ≤ 1 2 , of at most β bits in total, where β ≥ 2 , the algorithm returns, in at most T m ( m, β ) + 2 (log 2 m ) C β C steps and in quantum space at most T 1 ( m, β ) , an isometry L → L ′ or ‘none’ . With probability at least 1 − ε , ‘none’ is returned only if L and L ′ are not isometric. (b) Let m ≥ 2 be even, p ≥ max ( m, 71) a prime, and C uniformly distributed among the subspaces of dimension m/ 2 of F m p . With probability at least 1 − 3 /p − 2 1 − m we have C ∩ C ⊥ = 0 and gap( C + p Z m ) < 4 . For odd primes q the isomorphism problem for the lattices in part (a) is reduced to that for Z m and to graph isomorphism in [ DG23 , Section 5], where lattices as in part (b) serve as a counterexample to [ DvW22 , Conjecture 7.1] (which is revised in [ DG23 , Section 6.1], with the hull-gap in place of the gap); for odd prime powers q , and for free codes if 4 ∤ q , see [ NTM25 , Section 4].

Proof. (a) Step 1: reduction to rotations of Z m (for prime q see [ DG23 , Lemma 9], for all q [ NTM25 , Lemmas 4.3 and 4.7]). Let L 0 = C + q Z m . A vector y lies in L ♯ 0 if and only if qy ∈ Z m and the class of qy lies in C ⊥ ; so qL ♯ 0 = C ⊥ + q Z m , and L 0 ∩ qL ♯ 0 = q Z m . As det ( L 0 ) = q m / | C | and det ( L ♯ 0 ) = 1 / | C ⊥ | have product 1, we have | C | | C ⊥ | = q m ; so ( Z /q ) m = C ⊕ C ⊥ . Let Y = 1 q ( L ∩ qL ♯ ), where L ∩ qL ♯ is the q -hull of L [ DG23 , Definition 12]. It follows that Y is a rotation of Z m with qY ⊆ L ⊆ Y , and that Y/qY is the direct sum of L/qY and qL ♯ /qY , which are orthogonal with respect to the induced form with values in Z /q . Step 2: signed permutations. Compute Y , and an orthonormal basis ( u i ) of Y by the algorithm of Theorem 31.1 , with ε/ 2. Let P ∈ ( Z /q ) m × m be the matrix, in this basis, of the projection of Y/qY onto L/qY along qL ♯ /qY (for codes over a field and permutations see [ BOST19 , Proposition 3 and Theorem 5], for free codes over Z /q and permutations [ NTM25 , Lemma 4.6]); it is symmetric, as the two summands are orthogonal. Compute Y ′ and ( u ′ i ) for L ′ likewise, and return ‘none’ if one of the two bases that the algorithm of Theorem 31.1 returns is not orthonormal, or if L ′ + qL ′ ♯ ̸ = Y ′ ; otherwise Y ′ /qY ′ is the direct sum of L ′ /qY ′ and qL ′ ♯ /qY ′ , as qY ′ = L ′ ∩ qL ′ ♯ , and P ′ is computed in the same way as P . An isometry L → L ′ maps L ♯ onto L ′ ♯ , hence Y onto Y ′ , and the two summands of Y/qY onto those of Y ′ /qY ′ . Hence its matrix S in the orthonormal bases is a signed permutation matrix with SPS T = P ′ . Conversely, every such S maps the image of P onto that of P ′ , and so L onto L ′ . Step 3: reduction to string isomorphism. Let I = { 1 , . . . , m } × {± 1 } , and let c P be the string on I × I , that is, the map I × I → ( Z /q ) ∪{∗} , with c P (( i, a ) , ( j, a ′ )) = aa ′ P ij , except that c P (( i, a ) , ( i, − a )) = ∗ , where ∗ is a symbol that is not in Z /q . For the signed permutation matrix S of the map u i ↦ a i u ′ σ ( i ) , where σ is a permutation of { 1 , . . . , m } and a i ∈{± 1 } , let ˆ S ( i, a ) = ( σ ( i ) , a i a ); the ˆ S are the permutations of I that permute the pairs { ( i, 1) , ( i, − 1) } . As ( SPS T ) σ ( i ) σ ( j ) = a i a j P ij , we have SPS T = P ′ if and only if c P ′ ◦ ( ˆ S × ˆ S ) = c P ; and every permutation ˆ σ of I with c P ′ ◦ ( ˆ σ × ˆ σ ) = c P permutes these pairs, because both strings take the value ∗ exactly at the elements (( i, a ) , ( i, − a )). Hence the isometries L → L ′ correspond to the isomorphisms of the strings c P and c P ′ on I × I under the action of the symmetric group of I . In time at most 2 (log 2 m ) C β C one can find 245 one of them or decide that there is none [ Bab16 , Theorem 1.1.1, Definition 3.1.2], [ HBD17 , Theorem 1.1, proof of Proposition 5.8]. (b) Step 1: the hull (compare [ DG23 , Section 5.1], where the statement that the hull of a random code is trivial with high probability is attributed to Sendrier). A vector x ̸ = 0 i x 2 i = 0 and x ∈ C ⊆ x ⊥ . The equation has at most 2 p m − 1 solutions, in C ∩ C ⊥ satisfies P and the nonzero solutions lie in at most 2 p m − 1 / ( p − 1) one-dimensional subspaces of F m p . For a solution x ̸ = 0 we have x ∈ C with probability ( p m/ 2 − 1) / ( p m − 1); conditionally on this, C / F p x , a uniformly distributed subspace of dimension m/ 2 − 1 of F m p / F p x , lies in the hyperplane x ⊥ / F p x with probability ( p m/ 2 − 1) / ( p m − 1 − 1). The product of these two numbers is less than 1 / ( p m − 1 − 1). Hence C ∩ C ⊥ ̸ = 0 with probability at most 2 p m − 1 / ( ( p − 1)( p m − 1 − 1) ) ≤ 2 p/ ( p − 1) 2 ≤ 3 /p . Step 2: the gap. Let L = C + p Z m , let v m be the volume of the unit ball, and r 0 = gh ( L ) = √ p v − 1 /m m . As v m ≤ (2 π e /m ) m/ 2 and p ≥ 8 π e, we have r 0 ≥ 2 √ m ; as a ball of radius 1 √ m 2 √ pm < 4 p . The unit cubes centered at the points contains a unit cube, we have r 0 ≤ 1 2 x ∈ Z m with ∥ x ∥≤ r 0 / 4 have disjoint interiors and lie in a ball of radius r 0 / 4+ 1 √ m ≤ r 0 / 2; 2 so there are at most v m ( r 0 / 2) m = 2 − m p m/ 2 such x . If such an x is not 0, then x / ∈ p Z m , as ∥ x ∥ < p , and the class of x lies in C with probability ( p m/ 2 − 1) / ( p m − 1) ≤ p − m/ 2 . Hence λ 1 ( L ) > r 0 / 4, except with probability at most 2 − m . The same holds for pL ♯ = C ⊥ + p Z m , as C ⊥ has the same distribution as C ; and scaling does not change gh /λ 1 . 246

former consumers: 31.7

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-31_7

retire-26_2

retire-29_1

retire-30_5

retire-30_6

retire-38_3

retire-38_4

retire-38_5

retire-39_8

retire-42_1

retire-42_4

retire-42_6

target-31_7
