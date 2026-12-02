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

20.11 [paper new] Definition 20.11. Definition 20.11 (The maps π µ,S and W µ,S ) . Let µ be a shape, and S ⊆ [ δ ] a set of c elements such that µ ′ = µ + ϵ S is a shape. For 1 ≤ i ≤ µ 1 + 1 let h i = # { a : µ a ≥ i } , let s i be the number of elements a ∈ S with µ a = i − 1, and let h 0 = δ . As µ ′ is a shape, these a are the first s i of the indices h i + 1 , . . . , h i − 1 ; in particular, µ ′ has the column lengths h i + s i . Let π µ,S : T µ ⊗∧ c →T µ ′ be the comultiplication ∧ c → N i ∧ s i , followed by the exterior products w i ⊗ ξ i ↦ w i ∧ ξ i with the factors ∧ h i of T µ , where ∧ h i = Q for i = µ 1 + 1; the sign is chosen such that π µ,S ( p µ ⊗ e S ) = p µ ′ , which is possible by Lemma 20.12(a) . Let W µ,S be the restriction of pr µ ′ ◦ π µ,S to V µ ⊗∧ c , the Pieri map that is normalized by W µ,S ( p µ ⊗ e S ) = p µ ′ .

3.5 [paper 26 (statement), 26 (proof)] Theorem 3.5 (Stabilizer of the class state in Γ). Theorem 3.5 (Stabilizer of the class state in Γ). The basis states |B mod 2^{κ}J, Gram(B), T⟩
for distinct pairs (B, T) are distinct, and Θ is a unit vector. The state Θ hides the subgroup
H of Γ (Definition 2.4) with respect to the representation ∆of Definition 3.4.

## Units under review · full current arguments, with the parent version of every change

### 20.12 (changed in this step)

title: Lemma 20.12

statement: Lemma 20.12 (Pieri maps) . In the situation of Definition 20.11 : (a) π µ,S ( p µ ⊗ e S ) = p µ ′ , for a suitable sign of π µ,S ; (b) W µ,S W ∗ µ,S is the scalar d ab ( µ ) Y Π S ( µ ) = a<b, a/ ∈ S, b ∈ S d ab ( µ ) − 1 . For the pairs a < b in the product we have µ a > µ b , as µ ′ is a shape; so d ab ( µ ) ≥ b − a + 1. Part (b) is contained in [ KO17 , Propositions 3.5 and 4.5(i)], with a different proof. i ( e [ h i ] ∧ e S i ) over the

uses: 3.5, 20.11

The shuffle defining π_(µ,S) distributes S among the exterior factors of p_µ, with the prescribed sizes s_i. A nonzero term is a basis tensor of weight µ′, so (20.1) forces its index to be that of p_(µ′). This determines each assigned set as {h_i+1,…,h_i+s_i}; hence this term occurs once and a choice of sign proves (a).

By Pieri take an equivariant isometric embedding Φ:V_(µ′)→V_µ⊗∧^c over ℝ and put ŵ=Φ(p_(µ′)). The squared overlap κ=|⟨p_µ⊗e_S,ŵ⟩|² has W_(µ,S)W_(µ,S)*=κ^(-1)I by multiplicity one and (a). Compute κ by induction on i=max S, with κ=1 for S empty. Restrict to GL_i on the first i coordinates. The orbit span of p_µ is isometric to the truncated-shape representation by wedging prefix factors of height >i with e_(i+1)∧⋯∧e_(h). The highest vector from Pieri in this span tensored with ∧^cℝ^i is highest for GL_δ: raising operators E_ab with b>i kill the wedge and the orbit span, since raising across the prefix of length max(a,i) would exceed the prefix sum of µ, contradicting (20.1). The orbit span has the same prefix sums as µ for prefixes of length at least i. Hence the normalized overlap and Π are unchanged by truncating to δ=i.

Write N_µ=dim V_µ. Compose Φ⊗I with exterior multiplication ∧^c⊗∧^(δ−c)→det to obtain Ψ from V_(µ′)⊗∧^(δ−c) to V_µ⊗det. In the wedge basis each component of Φ occurs exactly once in Ψ, up to sign, at its complementary wedge; thus tr(ΨΨ*)=tr(Φ*Φ)=N_(µ′). By equivariance ΨΨ*=(N_(µ′)/N_µ)I. The highest vector Ψ*(p_µ⊗e_[δ]) has squared norm N_(µ′)/N_µ, and its overlap with p_(µ′)⊗e_(S^c) is, up to sign, the original overlap. By Pieri the normalized vector computes κ(µ′,S^c), giving κ(µ,S)=(N_(µ′)/N_µ)κ(µ′,S^c).

Now max S^c<δ, as δ∈S. In the Weyl dimension ratio (20.2), pairs a<b both inside or both outside S cancel. Pairs a∈S,b∉S contribute (d_ab+1)/d_ab, which cancel the inductive overlap factors d_ab/(d_ab+1) for the complement. Pairs a∉S,b∈S contribute (d_ab−1)/d_ab and remain. This gives κ=1/Π_S(µ), as required.

parent dependencies: 3.5, 20.11

parent contract: Lemma 20.12. Lemma 20.12 (Pieri maps) . In the situation of Definition 20.11 : (a) π µ,S ( p µ ⊗ e S ) = p µ ′ , for a suitable sign of π µ,S ; (b) W µ,S W ∗ µ,S is the scalar d ab ( µ ) Y Π S ( µ ) = a<b, a/ ∈ S, b ∈ S d ab ( µ ) − 1 . For the pairs a < b in the product we have µ a > µ b , as µ ′ is a shape; so d ab ( µ ) ≥ b − a + 1. Part (b) is contained in [ KO17 , Propositions 3.5 and 4.5(i)], with a different proof. i ( e [ h i ] ∧ e S i ) over the

parent proof:

Proof. (a) The vector π µ,S ( p µ ⊗ e S ) is the sum of the tensors ± N i S i with # S i = s i . A term that is not zero is, up to sign, a tensor e A decompositions S = F of weight µ ′ . By ( 20.1 ) it is ± p µ ′ , which holds only for S i = { h i + 1 , . . . , h i + s i } . (b) We work over R . By Pieri’s formula there is an isometric equivariant map Φ : V µ ′ → V µ ⊗∧ c , and W µ,S = x Φ ∗ for a number x . Let ˆ w = Φ( p µ ′ ); up to sign it is the only highest weight vector of norm one and weight µ ′ of V µ ⊗∧ c . By (a) , 1 = ⟨ W µ,S ( p µ ⊗ e S ) , p µ ′ ⟩ = x ⟨ p µ ⊗ e S , ˆ w ⟩ . As W µ,S W ∗ µ,S = x 2 , the assertion is that the number κ ( µ, S ) = ⟨ p µ ⊗ e S , ˆ w ⟩ 2 is 1 /Π S ( µ ). The proof is by induction on i 0 = max S , simultaneously for all δ and µ ; for S = ∅ both κ ( µ, S ) and Π S ( µ ) are 1. Step 1: reduction to δ = max S . Let GL i 0 act on the span R i 0 of e 1 , . . . , e i 0 , and trivially on the other e a ; let V − be the span of the orbit of p µ under GL i 0 , and µ − = ( µ 1 , . . . , µ i 0 ). The exterior multiplication of the factors with h i > i 0 by e i 0 +1 ∧· · · ∧ e h i is isometric, commutes with GL i 0 , and maps the vector p µ − of V µ − ( R i 0 ) to p µ ; so it maps V µ − ( R i 0 ) onto V − . By Pieri’s formula there is a highest weight vector ˆ w − for GL i 0 , of norm one and weight µ ′ , in V − ⊗∧ c R i 0 . It is a highest weight vector for GL δ as well. Indeed, let a < b and b > i 0 . Then ϵ ab annihilates ∧ c R i 0 . For a weight σ of V − and g ≥ i 0 the first g coordinates of σ have the 125 same sum as those of µ ; with g = max { a, i 0 } < b this shows that σ + ϵ a − ϵ b ̸ ≤ µ . Hence ϵ ab annihilates V − , by ( 20.1 ). Therefore ˆ w − = ± ˆ w , and κ ( µ, S ) is equal to the number κ ( µ − , S ) for GL i 0 . The same holds for Π S ( µ ), whose factors have a < b ≤ i 0 . Hence we may assume that δ = i 0 ∈ S . Step 2: passage to the complement of S . Let N µ = dim V µ , let S c be the complement of S , A Φ A ( y ) ⊗ e A . Let Ψ : V µ ′ ⊗∧ δ − c → V µ ⊗∧ δ = V µ + ω δ be the composition and write Φ( y ) = P of Φ ⊗ 1 and of the exterior product of the last two factors; so Ψ( y ⊗ e B ) = ± Φ B c ( y ) ⊗ e [ δ ] . A Tr Φ A Φ ∗ A = Tr Φ ∗ Φ = The map ΨΨ ∗ , a scalar by (Isotypic components) , has trace P N µ ′ ; so this scalar is N µ ′ /N µ . Hence Ψ ∗ ( p µ ⊗ e [ δ ] ) is a highest weight vector of weight µ + ω δ = µ ′ + ϵ S c , the square of its norm is N µ ′ /N µ , and its inner product with p µ ′ ⊗ e S c is ±⟨ p µ , Φ S ( p µ ′ ) ⟩ = ±⟨ p µ ⊗ e S , ˆ w ⟩ . Hence κ ( µ, S ) = κ ( µ ′ , S c ) N µ ′ /N µ , by the definition of κ for ( µ ′ , S c ) and for ( µ, S ). Step 3: induction. Let d ab = d ab ( µ ); all products are over a < b . We have δ / ∈ S c , and d ab ( µ ′ ) = d ab + 1 for a ∈ S , b / ∈ S . By the induction hypothesis and ( 20.2 ), d ab N µ ′ d ab + 1 d ab − 1 Y Y Y κ ( µ ′ , S c ) = = · , N µ d ab + 1 , d ab d ab a ∈ S, b/ ∈ S a ∈ S, b/ ∈ S a/ ∈ S, b ∈ S and the product of the two is 1 /Π S ( µ ).

### 21.4 (changed in this step)

title: Lemma 21.4

statement: Lemma 21.4 (The tensors σ α in the affine chart) . (a) ⟨ ξ ( u ) m ⊗ ξ ( u ′ ) m , σ α ⟩ = D α ( u ′ − u ) . (b) Every highest weight vector of V m ⊗ V m is a multiple of σ α for some α ∈A m .

uses: nothing

Pairing the defining tensor map with p_(ν(α)) factors the expression in (a) into pairings of π_c(ξ(u)⊗ξ(u′)) with e_[g−c]⊗e_[g+c], for the c=c_i. Work over the reals and extend the polynomial identity. By equivariance and ξ(u′)=γ_u ξ(u′−u), both inputs can be translated by −u: the transpose of γ_u fixes the two prefix wedges. In exterior comultiplication of e_[g], only the split [g−c] and {g−c+1,…,g} survives the first pairing. Wedging the second set extracts the minor D_c(u′−u) from ξ(u′−u), with reordering sign (−1)^(c(g−c)) canceled by the sign in π_c. Multiplication gives (a).

For (b), a highest weight vector is determined by its chart pairing Q with ξ(u)^m⊗ξ(u′)^m. The transpose of simultaneous lower unipotent translation fixes the vector, so Q=Q_0(w) with w=u′−u. The block diagonal action on ξ(u) is det(γ_1) ξ(γ_2uγ_1^(-1)). Thus Q_0 is invariant under adding earlier rows to later rows and later columns to earlier columns, and is a diagonal semi-invariant. On the open set where every D_c is nonzero, these operations eliminate all but the successive pivots d_i in positions (g+i,g+1−i). There D_c=±∏_(i≤c)d_i. Diagonal scaling acts transitively and scales the pivots independently, so Q_0 on this set is a nonzero constant times ∏_i d_i^(a_i) for integers a_i. In minors this is a product of D_c^(a_c−a_(c+1)), with a_(r_0+1)=0. Polynomiality and the pairwise nonassociate irreducibility of the generic minors force all these differences nonnegative. The degree in w_(g+1,g) is a_1, since each minor has degree one in that entry. The chart pairing at u=0 has degree at most m per entry, so a_1≤m. Thus the partition a lies in A_m, and (a) identifies Q with the chart pairing of a scalar multiple of σ_a.

parent dependencies: 

parent contract: Lemma 21.4. Lemma 21.4 (The tensors σ α in the affine chart) . (a) ⟨ ξ ( u ) m ⊗ ξ ( u ′ ) m , σ α ⟩ = D α ( u ′ − u ) . (b) Every highest weight vector of V m ⊗ V m is a multiple of σ α for some α ∈A m .

parent proof:

Proof. The expressions in question are polynomials in the entries of the matrices; so we may assume that the matrices are real. Then ⟨ γx, y ⟩ = ⟨ x, γ T y ⟩ . (a) By the definitions of σ α and R α , and as p ν ( α ) ∈ V ν ( α ) , the left-hand side is Y ⟨ π α ( ξ ( u ) m ⊗ ξ ( u ′ ) m ) , p ν ( α ) ⟩ = i ≤ m ⟨ π c i ( ξ ( u ) ⊗ ξ ( u ′ )) , e [ g − c i ] ⊗ e [ g + c i ] ⟩ . 129 We show that the factor with c = c i is D c ( w ) for w = u ′ − u . We have ξ ( u ) = γ u e [ g ] and ξ ( u ′ ) = γ u ξ ( w ), the map π c commutes with γ u , and γ T u , which is upper unitriangular, fixes e [ g − c ] ⊗ e [ g + c ] ; so the factor is ⟨ π c ( e [ g ] ⊗ ξ ( w )) , e [ g − c ] ⊗ e [ g + c ] ⟩ . Only the term e [ g − c ] ⊗ e { g − c +1 ,...,g } of the comultiplication of e [ g ] contributes, and ⟨ e { g − c +1 ,...,g } ∧ ξ ( w ) , e [ g + c ] ⟩ is ( − 1) c ( g − c ) times the coordinate of ξ ( w ) at e [ g − c ] ∪{ g +1 ,...,g + c } , which is D c ( w ). The sign cancels that of π c . (b) Let σ ̸ = 0 be a highest weight vector of V m ⊗ V m , possibly complex, and Q ( u, u ′ ) = ⟨ ξ ( u ) m ⊗ ξ ( u ′ ) m , σ ⟩ , a polynomial of degree at most m in each entry, which determines σ . By (a) it suffices to show that Q is a multiple of D λ ( u ′ − u ) for some λ ∈A m . The transpose of a lower unitriangular matrix fixes σ . For γ w this gives Q ( u + w, u ′ + w ) = Q ( u, u ′ ); so Q = Q 0 ( u ′ − u ) for a polynomial Q 0 . For γ = diag ( γ 1 , γ 2 ), with blocks of sizes g and δ − g , we have γ ξ ( u ) = det ( γ 1 ) ξ ( γ 2 uγ − 1 1 ). For lower unitriangular blocks this shows that Q 0 is invariant under adding multiples of rows to later rows and of columns to earlier columns; and diagonal matrices γ multiply it by a character. The row and column operations preserve the D c . If D c ( w ) ̸ = 0 for all c , Gaussian elimination with pivots in the positions ( g + i, g + 1 − i ), i ≤ r 0 , transforms w into a matrix with entries d i ̸ = 0 in these positions and 0 elsewhere; then D c = ± d 1 · · · d c . These matrices form one orbit of the group of diagonal matrices; so on them Q 0 is a monomial i , with x ∈ C and a i ∈ Z . Hence, on a dense open set and with a r 0 +1 = 0, we have x Q d a i c c D a c − a c +1 . The D c are irreducible polynomials, of different degrees, and Q 0 is a Q 0 = ± x Q nonzero polynomial, as σ ̸ = 0; so x ̸ = 0, no exponent is negative, and Q 0 = ± x D λ for the partition λ = ( a 1 , . . . , a r 0 ). Every D c with c ≥ 1 has degree one in the entry w g +1 ,g , hence D λ has degree λ 1 in this entry; so λ 1 ≤ m .

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-20_12

proof-21_4
