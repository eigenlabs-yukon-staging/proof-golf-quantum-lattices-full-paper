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

D | Theorem D | uses 13.4, 13.6, 13.7, 13.8, 9.9, 10.8, 11.4, 11.7, A.2, A.7, B, C.1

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

13.2 | Corollary 13.2 | uses 9.9, 10.8, 11.4, 11.7, A.2, A.5, A.7, B

16.6 | Proposition 16.6 | uses 16.8, 16.9, 17.9

23.6 | Lemma 23.6 | uses 22.1, 22.4, 23.3, C.1, C.3, C.4, D.4, 23.5

24.9 | Corollary 24.9 | uses 1.1, 1.2, 10.9, 24.8, 9.3, A

25.17 | Corollary 25.17 | uses 14.1, 15.7, 24.1, 24.5, 24.6, 24.8, 25.1, A

29.2 | Lemma 29.2 | uses fixed foundations

32.7 | Definition 32.7 | uses 32.5

32.8 | Lemma 32.8 | uses 32.7

D.5 | Lemma D.5 | uses 14.1, 22.18, 23.5, 23.6, 24.6, D.4, A

## Exact contracts of the direct suppliers of every reviewed unit (unchanged in this step)

10.8 [paper new] Corollary 10.8. Corollary 10.8 (The canonical filtration) . Let M ̸ = 0 be a lattice of rank r over O . The submodules M ≥ t , t ∈ R , form a chain 0 = M 0 ⊊ M 1 ⊊ · · · ⊊ M s = M . Let Q i = M i /M i − 1 and µ ( i ) = µ ( Q i ) . (a) The Q i are semistable, µ (1) > · · · > µ ( s ) , and (1 ≤ i ≤ s ) . (10.3) µ max ( M/M i − 1 ) = µ ( i ) = µ min ( M i ) = − µ max ( M ∨ i ) (b) M ≥ t = M i if and only if µ ( i ) ≥ t > µ ( i +1) , where µ (0) = ∞ and µ ( s +1) = −∞ . (c) The corresponding chain for M ∨ consists of the M ⊥ i , with the successive quotients Q ∨ i ; for 0 ≤ a < b ≤ s , that for M b /M a consists of the M i /M a , a ≤ i ≤ b . (Characterization) The chain ( M i ) is the only chain of saturated submodules from 0 to M whose successive quotients are semistable, with strictly decreasing slopes. The points ( rk M i , deg M i ) are the vertices of the upper boundary of the convex hull of the points 57 ( rk W, deg W ) corresponding to all saturated submodules W of M , and a saturated submodule W for which ( rk W, deg W ) is one of these vertices is the corresponding M i . That the vertices correspond to unique saturated submodules, which form a chain with semistable successive quotients, goes back to Stuhler [ Stu76 ] and Grayson [ Gra84 , Theo- rem 1.18, Definition 1.20]; we give a proof by means of the slope filtration.

11.4 [paper new] Corollary 11.4. Corollary 11.4 (The numbers nd j ) . Let X be a Euclidean lattice of rank r ≥ 1 , with the canonical filtration ( X i ) i ≤ s , and let α 0 = 0 , α i = nd ( X i /X i − 1 ) for 1 ≤ i ≤ s , and α s +1 = ∞ . (a) We have X ≤ λ = X i for 0 ≤ i ≤ s and λ > 0 with α i ≤ λ < α i +1 , and, for 1 ≤ j ≤ r and with the maximum taken over all sublattices W of X , nd j ( X ) = min { λ > 0 : rk X ≤ λ ≥ j } , Y nd j ( X ∗ ) = 1 / nd r +1 − j ( X ) , j nd j ( X ) = det X, λ rk W λ n o Y max max 1 , ≤ ρ λ ( X ) ( λ > 0) . (11.2) W ⊆ X det W = nd j ( X ) j ≤ r (b) Let 0 = Y 0 ⊊ · · · ⊊ Y p = X be primitive sublattices, with the successive quotients P i . For rk Y i − 1 < j ≤ rk Y i , min i ′ ≥ i nd min ( P i ′ ) ≤ nd j ( X ) ≤ max i ′ ≤ i η det ( P i ′ ); for the Gram–Schmidt vectors ˜ b i of a basis, min i ≥ j ∥ ˜ b i ∥≤ nd j ( X ) ≤ max i ≤ j ∥ ˜ b i ∥ . 61 (c) nd j ( X ) ≤ λ j ( X ) for 1 ≤ j ≤ r , λ 1 ( X ) ≤ √ r nd 1 ( X ) , and 2 3 nd r ( X ) ≤ η 1 / 2 ( X ) .

11.7 [paper new] Definition 11.7. Definition 11.7 (The numbers v J , ς ε ( r ) and Φ r ) . For integers J, r ≥ 1 and 0 < ε ≤ 1 2 let √ r + (14 ln(2 /ε )) 1 / 2 v J = ( J + 1) ( J +1) / (2 J ) , ς ε ( r ) = , Φ r = ( √ r + 7) 2 . J 1 / 2 (2 π ) 1 / 2 2 π Then 2 = v 1 > v 2 > · · · → 1 (Lemma 11.12 ); the canonical filtrations of module lattices of ranks k , k + 1 and at most 2 J − 1 suffice for list decoding at radii less than nd min (Λ) /v J , for a module lattice Λ of rank k (Theorem 11.14 and Corollary 11.17 ). In Theorem B the number ς ε ( r ) is a lower bound for the ratio of the width to η det , and Φ r is an approximation factor; dist( t, Λ) is the distance of a point t from Λ.

13.4 [paper new] Definition 13.4. Definition 13.4 (Mod-GIVP and M-SLWE over K , following [ LS15 ]) . • Mod-GIVP η ε γ on module lattices M of ring degree n and rank d is the problem of computing N linearly independent vectors of M of norm at most γ η ε ( M ). • Ψ ≤ α is the set of elliptical Gaussian distributions on K R /R ∨ , as in [ LS15 , Sections 2.3 and 4.1], all of whose widths in the canonical embedding are at most α , where the width ς corresponds to the Gaussian function ρ ς ; the number α is the noise rate in the canonical embedding. • M-SLWE q, Ψ ≤ α is the search problem of [ LS15 , Definition 4.6]: for an arbitrary secret s ∈ ( R ∨ /qR ∨ ) d and a distribution ψ ∈ Ψ ≤ α , compute s from arbitrarily many independent samples ( a, 1 P ) ∈ ( R/qR ) d × K R /R ∨ , where a is uniform and q i a i s i + e e has the distribution ψ ; an algorithm that solves it must succeed for all ψ . In [ LS15 ] these problems are defined, and Theorem 4.7 is proved, for all cyclotomic fields; here they are restricted to the power-of-two cyclotomic field K . For the relation of α to the number α e of Definition 12.8 see Remark 12.12 . Let f ( n ) = ω ( √ log n ), α ∈ (0 , 1) with √ √ αq > 2 d · f ( n ), γ = 8 Nd f ( n ) /α , and ε = N − ω (1) with ε ≤ 1 2 . By [ LS15 , Theorem 4.7], for moduli q of known factorization there is a quantum reduction from Mod-GIVP η ε γ , for finitely generated R -modules M of rank d in K d with the norm induced by the canonical embedding, to M-SLWE q, Ψ ≤ α .

13.6 [paper new] Corollary 13.6. Corollary 13.6 (Module lattices of rank two) . Let M be a module lattice of ring degree n and rank two. (a) The lattice M is semistable if and only if it has no saturated rank-one submodule L with nd ( L ) < nd ( M ) . It is not semistable if it contains a z ̸ = 0 with nd ( Rz ) < nd ( M ) , in particular if it contains a z ̸ = 0 with ∥ z ∥ < nd( M ) . (b) If M is not semistable, its canonical filtration is 0 ⊊ L ⊊ M , and L = M ≤ λ for nd ( L ) ≤ λ < nd ( M ) 2 / nd ( L ) . In particular, L is the only saturated rank-one submodule of M with nd ( L ) < nd ( M ) , and it contains every saturated rank-one submodule L ′ with nd ( L ′ ) < nd ( M ) 2 / nd ( L ) and every z ̸ = 0 in M with nd ( Rz ) < nd( M ) 2 / nd( L ) , hence every z with ∥ z ∥≤ nd( M ) . (c) In every output of Find on M the chain is either 0 ⊊ L ⊊ M , for the submodule L of (b) , or 0 ⊊ M ; in the second case π is a certificate that nd ( L ′ ) ≥ nd ( M ) for all saturated rank-one submodules L ′ of M .

13.7 [paper new] Definition 13.7. Definition 13.7 (NTRU lattices; for Z [ x ] / ( x N − 1) see [ HPS98 , Section 3.4.1]) . For h ∈ R q the NTRU lattice of h is M h = { ( u, v ) ∈ R 2 : v ≡ uh mod q } . 89 Here h is arbitrary, whereas an NTRU instance in the sense of [ PMS21 , Definition 3.1] is an h for which M h contains a short nonzero vector, the trapdoor or secret key. The lattice M h is Λ A for d = m = 1 and A = ( h ); hence nd ( M h ) = √ q . By f ↦ ¯ f we denote the automorphism of K with ¯ ζ = ζ − 1 .

13.8 [paper new] Corollary 13.8. Corollary 13.8 (The canonical filtration of an NTRU lattice) . Let h ∈ R q , let 0 ̸ = ( f, g ) ∈ M h , and let L be the saturated rank-one submodule of M h that contains ( f, g ) . If the geometric mean Nm ( f ¯ f + g ¯ g ) 1 /n of the images of f ¯ f + g ¯ g under the n embeddings of K into C is less than q , then the canonical filtration of M h is 0 ⊊ L ⊊ M h .

9.9 [paper new] Corollary 9.9. Corollary 9.9 (Running time) . Assume (Sampler) . There is a quantum algorithm that, for Λ , β and m ∗ as in Theorem A , computes the canonical filtration of Λ and a certificate π , with zero error within 2 C log 2 m ∗ β C steps and with at most 2 C log 2 m ∗ β C qubits.

A.2 [paper new] Lemma A.2. Lemma A.2 (Poisson summation; tail bound; monotonicity) . Let s > 0 , c ∈ L R , and δ = ρ 1 /s ( L ∗ \ 0) . (a) We have (Poisson) ρ s ( L + c ) = s m det( L ) − 1 X y ∈ L ∗ ρ 1 /s ( y ) e 2 π i ⟨ y,c ⟩ . Moreover, 1 − δ 1+ δ ρ s ( L ) ≤ ρ s ( L + c ) ≤ ρ s ( L ) , and ρ s ( L ) ≥ s m det( L ) − 1 . (b) Let A ≥ 0 be a nonzero symmetric operator on L R , and let x ≥ 0 . For y ∼D L,s,c , h ρ s ( L ) Pr ⟨ y − c, A ( y − c ) ⟩≥ s 2 ( (Tr A ) 1 / 2 + (2 x ∥ A ∥ ) 1 / 2 ) 2 i ≤ 2 π ρ s ( L − c ) e − x . (c) The function s ↦ ρ s ( L ) is nondecreasing, and s ↦ s − m ρ s ( L ) is nonincreasing.

A.5 [paper new] Lemma A.5. Lemma A.5 (Gaussian mass outside a ball) . Let Λ be a Euclidean lattice with inner product b , L a Euclidean lattice with L R = Λ R , S a positive definite form on Λ R , and let 0 < λ 0 ≤ λ 1 (Λ) and x ≥ 1 satisfy Tr( S − 1 b ) 1 / 2 + (2 x ∥ S − 1 b ∥ ) 1 / 2 ≤ (2 π ) 1 / 2 λ 0 . Then ρ S (Λ \ 0) ≤ 2 e − x and ρ 4 S ( { z ∈ L : ∥ z ∥≥ 1 2 λ 0 } ) ≤ e − x ρ 4 S ( L ) .

A.7 [paper new] Lemma A.7. Lemma A.7 (Proper subspaces and the first minimum of the dual lattice) . Let M be a Euclidean lattice of rank r , and ς > 0 a number with (2 π ) 1 / 2 ς λ 1 ( M ∗ ) ≥ √ r + 5 . Then a vector y ∼D M,ς lies in a given proper subspace of M R with probability at most 3 4 . 249

B [paper new] Theorem B. Theorem B (Decoding, approximate SIVP and CVP, and Gaussian sampling in module lattices over R ) . Assume (Sampler) . There are quantum algorithms with the following properties. Let n be a power of two, Λ a module lattice of ring degree n ( over R = Z [ x ] / ( x n + 1)) and rank k , and r = kn . In (a) let γ > 1 be a rational number, J the least integer with v J < γ , and k ∗ = max { k + 1 , 2 J − 1 } ; in the other parts let k ∗ = k + 1 . Let m ∗ = ⌈ (2 n ) Ck 2 ∗ 2 Ck 4 ∗ ⌉ . Given Λ and the data named in the respective part, of at most β bits in total, the algorithms compute the following within 2 C log 2 m ∗ β C steps, those in (a) to (c) with zero error. (a) Bounded distance decoding (BDD) and list decoding, up to distance nd min (Λ) /γ . For t ∈ Λ ⊗ Q and the number γ : a number ϱ ≥ nd min (Λ) /γ with ϱ 2 ∈ Q and the list of all x ∈ Λ with ∥ t − x ∥≤ ϱ . The list has at most (1 + 2 /v J ) J − 1 elements, at most one 3 e if γ > 2 ; and J < 1 + 2( γ − 1) ln γ − 1 if γ ≤ 2 . (b) Approximate SIVP and successive minima problem. Linearly independent vectors y 1 , . . . , y r ∈ Λ with ∥ y j ∥≤ Φ r nd j (Λ) ≤ Φ r λ j (Λ) for all j . (c) Approximate CVP. For t ∈ Λ ⊗ Q : a point y ∈ Λ and a number L ≥ 0 with L 2 ∈ Q , L ≤ dist ( t, Λ) ≤∥ t − y ∥≤ (1 + 4Φ 2 r ) 1 / 2 L and ∥ t − y ∥≤ ( 1 4 + Φ 2 r ) 1 / 2 nd r (Λ) . If dist( t, Λ) ≤ 0 . 49 nd 1 (Λ) , then y is the point of Λ closest to t . 63 (d) Discrete Gaussian sampling. For c ∈ Λ ⊗ Q , rational 0 < ε ≤ 1 2 and ς ≥ ς ε ( r ) η det (Λ) with ς 2 ∈ Q : a sample whose distribution is within statistical distance ε of D Λ ,ς,c (Appendix A.2 ) . Part (a) , which is proved at the end of Section 11.4 , follows from a deterministic classical reduction to the computation of the canonical filtrations of the following module lattices (Corollary 11.17 ): one of ring degree n and rank k , one of ring degree n and rank k + 1, and, if γ ≤ 2, at most one of rank at most 2 J − 1 for each of the ring degrees n/ 2 h , 1 ≤ h ≤ log n . Parts (b) to (d) are proved in Section 13 ; their algorithms also use the quantum step of Regev’s reduction (Proposition B.2 ), in which the decoder of Corollary 11.15 , for the dual lattice, is applied to a superposition of targets. In all four parts the oracle of (Sampler) , a hypothesis that follows from Corollary 1.5 , is called only by Find , on sampling instances of rank at most m ∗ (Theorem A(c) ), that is, for discrete Gaussians on the duals of integral lattices of rank at most m ∗ (Definition 9.5 ). Part (d) yields samples on the given module lattice Λ, with a lower bound for the width that is proportional to η det (Λ). If Λ is the dual of an integral lattice, then η det (Λ) ≤ 1; for the comparison with Corollary 1.5 in this case see Section 13.2 . In the literature the distance in BDD is measured relative to λ 1 : BDD a is the problem for targets at distance less than a λ 1 (Λ) [ LM09 , Definition 2], and decoding is unique at distances less than 1 2 λ 1 (Λ); list decoding up to distance ϱ is the computation of all points of Λ within distance ϱ of the target. As nd 1 ≤ λ 1 ≤ √ r nd 1 , the algorithm of part (a) solves BDD a for a = 1 / ( γ √ r ) and rational targets. The distance nd min (Λ) /γ can be less than 1 2 λ 1 (Λ) for every γ > 1; for example, the Leech lattice ( n = 1, k = 24) has nd min = 1 and λ 1 = 2. By the same inequalities, an algorithm for the canonical filtration of module lattices over R of rank k also solves the problem GapSVP, restricted to these lattices, √ within the approximation factor kn ; for k = 1 this problem can be solved in classical polynomial time, as nd 1 = nd (compare [ LS15 , Section 1]). By [ LS15 , Theorem 4.7], the variant Mod-GIVP of SIVP on module lattices has a quantum reduction to the search problem M-SLWE (Definition 13.4 ); its approximation factor is inversely proportional to the noise rate α in the canonical embedding. For the power-of-two cyclotomic field K the algorithm of part (b) solves Mod-GIVP with the approximation factors that correspond to the noise rates α ≤ f ( n ) / √ n , where f ( n ) = ω ( √ log n ) (Proposition 13.5(a) ); for larger noise rates see Proposition 13.5(b) . Ideals. With the Euclidean norm of the vector of coefficients, the fractional ideals of K are module lattices of rank k = 1 (Section 9.2 ). For k = 1 the canonical filtration of Λ is 0 ⊊ Λ (Lemma 11.5(b) ), and the proof of Theorem B uses Theorem A for module lattices of rank two and, in part (a) for γ ≤ 2, of rank at most 2 J − 1. In parts (b) to (d) we have k ∗ = 2, the approximation factor in part (b) is Φ n = (1 + o (1)) n/ (2 π ), and for n ≥ 2 some of the sampling instances have rank greater than n 52 · 2 2 = n 208 (Remark 23.9 ). The algorithm of Theorem 26.3(b) for short vectors in ideals does not use canonical filtrations, and it is not the case k = 1 of the algorithm of part (b) (Remark 26.4(d) ).

C.1 [paper new] Lemma C.1. Lemma C.1 (HNF bases; eigenvalues) . Let X be a Euclidean lattice of rank r that is given by a rational Gram matrix Q of at most β bits. (a) The HNF basis of a sublattice of Z r of rank g and determinant d has entries of absolute value at most g d 2 . (b) The least eigenvalue of Q is at least 2 − poly( β ) . (c) Let W be a primitive sublattice of X with det W ≤ 2 G , where G ≥ 0 . Then the HNF basis of W has poly ( β, G ) bits; given X and this basis, Gram matrices of the lattices W , X/W and X ∗ , and, if X is a module lattice and W a submodule, the matrices of ζ on them, can be computed in polynomial time.

## Units under review · full current arguments, with the parent version of every change

### D (changed in this step)

title: Theorem D

statement: Theorem D (Module-SIS; module lattices of rank two) . Assume (Sampler) , and let Φ ∞ = ( √ r + 7) ( ln (16 r )) 1 / 2 /π for integers r ≥ 1 . There are quantum algorithms that r compute the following, with zero error within 2 C log 2 m ∗ β C steps, for m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ , where k = 2 in (b) . (a) For integers 1 ≤ d < k and q ≥ 2 and A ∈ R d × k q : a vector y ̸ = 0 in R k with Ay = 0 modulo q , ∥ y ∥≤ Φ kn q d/k and ∥ y ∥ ∞ ≤ Φ ∞ kn q d/k . 87 (b) For a module lattice M over R of rank two: the unique saturated rank-one submodule L with nd ( L ) < nd ( M ) , if there is such a submodule, and otherwise a certificate that M is semistable, that is, that nd( L ′ ) ≥ nd( M ) for all saturated rank-one submodules L ′ of M . In (a) the matrix A is arbitrary; by Minkowski’s first theorem there is a vector y ̸ = 0 in √ R k with Ay = 0 modulo q and ∥ y ∥≤ kn q d/k . The trivial solutions, q times a vector of the standard basis of R k , have both norms equal to q ; this exceeds the first bound of (a) if q 1 − d/k > Φ kn , and the second if q 1 − d/k > Φ ∞ kn . A reduction from Module-SIS over R to Mod-GIVP (Definition 13.4 ) is given in [ LS15 , Section 5]. An NTRU lattice M (Definition 13.7 ) has nd ( M ) = √ q ; therefore the algorithm of (b) computes the saturated rank-one submodule L that contains the secret key, a short vector ( f, g ) ̸ = 0 of M , if nd( L ) < √ q (Corollary 13.8 ).

uses: 13.4, 13.6, 13.7, 13.8, 9.9, 10.8, 11.4, 11.7, A.2, A.7, B, C.1

For (a), form the module lattice M=ker(A mod q) in R^k by Hermite normal form. It contains qR^k and has index at most q^(dn), hence nd(M)≤q^(d/k). Try 9.9 twice independently to obtain its canonical filtration, returning ‘failure’ if neither succeeds. Its first nonzero term X is semistable by 10.8, with λ=η_det(X)=nd(X)=nd_1(M)≤nd(M) by 11.4. Since X is integral, λ≥1, and det X≤q^(dn) since its dimension is at most kn. The primitive lattice X and its module data therefore have polynomial bit length by C.1.

Write r=kn, x=ln(16r), ε=1/16. Choose rational squared ς between the squared widths (√r+6.98)λ/√(2π) and (√r+7)λ/√(2π). Choose rational squared cutoffs τ and τ′ at least the squares of (√r+4)ς/√(2π) and (1+√(2x))ς/√(2π), and at most the squares of Φ_rλ and Φ_r^∞λ respectively. The intervals have inverse-polynomial relative slack by √r+4<√r+7 and 1+√(2x)<2√x for x≥ln 32. Hence these choices are computable with polynomial-bit approximations; λ is a root of the determinant. B(d) applies to X at width ς since its dimension is at most r and √(14 ln 32)<6.98.

Draw up to twelve samples by fresh independent calls of B(d) at center zero. Return the first nonzero one with Euclidean norm ≤τ and maximum coordinate ≤τ′, or ‘failure’. For the ideal Gaussian, A.2(b) gives Euclidean cutoff failure ≤e^(−5). Each squared ambient coordinate is a rank-at-most-one form on X with trace and norm ≤1, so the same inequality gives coordinate failure ≤e^(−x) (zero coordinates never fail), and the union is ≤1/16. By 11.4 and semistability, λ_1(X*)≥1/λ. Hence the probability of zero is ≤3/4 by A.7. Adding the statistical error ε, each draw succeeds conditionally with probability ≥1/4−e^(−5)−2/16>0.11. Thus missing all draws costs less than 0.89^12<1/4, and filtration failure costs at most 1/4. Every returned vector meets both bounds as λ≤q^(d/k). The bounded number of calls at module ranks at most k, with polynomial-bit input, fits the stated time.

For (b), use 9.9 at rank two and apply 13.6(c) to the returned filtration and certificate. A nontrivial filtration identifies the unique rank-one term of smaller normalized determinant by 13.6(b); the trivial filtration certifies semistability.

parent dependencies: 13.4, 13.6, 13.7, 13.8, 9.9, A.2, A.7, B, C.1

parent contract: Theorem D. Theorem D (Module-SIS; module lattices of rank two) . Assume (Sampler) , and let Φ ∞ = ( √ r + 7) ( ln (16 r )) 1 / 2 /π for integers r ≥ 1 . There are quantum algorithms that r compute the following, with zero error within 2 C log 2 m ∗ β C steps, for m ∗ = ⌈ (2 n ) Ck 2 2 Ck 4 ⌉ , where k = 2 in (b) . (a) For integers 1 ≤ d < k and q ≥ 2 and A ∈ R d × k q : a vector y ̸ = 0 in R k with Ay = 0 modulo q , ∥ y ∥≤ Φ kn q d/k and ∥ y ∥ ∞ ≤ Φ ∞ kn q d/k . 87 (b) For a module lattice M over R of rank two: the unique saturated rank-one submodule L with nd ( L ) < nd ( M ) , if there is such a submodule, and otherwise a certificate that M is semistable, that is, that nd( L ′ ) ≥ nd( M ) for all saturated rank-one submodules L ′ of M . In (a) the matrix A is arbitrary; by Minkowski’s first theorem there is a vector y ̸ = 0 in √ R k with Ay = 0 modulo q and ∥ y ∥≤ kn q d/k . The trivial solutions, q times a vector of the standard basis of R k , have both norms equal to q ; this exceeds the first bound of (a) if q 1 − d/k > Φ kn , and the second if q 1 − d/k > Φ ∞ kn . A reduction from Module-SIS over R to Mod-GIVP (Definition 13.4 ) is given in [ LS15 , Section 5]. An NTRU lattice M (Definition 13.7 ) has nd ( M ) = √ q ; therefore the algorithm of (b) computes the saturated rank-one submodule L that contains the secret key, a short vector ( f, g ) ̸ = 0 of M , if nd( L ) < √ q (Corollary 13.8 ).

parent proof:

Proof of Theorem D (a) . Step 1: the lattice. The vectors y ∈ R k with Ay = 0 modulo q form a module lattice M of rank k that contains qR k and has index at most q dn in R k ; hence nd 1 ( M ) ≤ nd ( M ) ≤ q d/k . A Z -basis of M , the kernel of the map y ↦ Ay from R k to R d q , can be obtained by the computation of a Hermite normal form. The canonical filtration of M is computed by the algorithm of Corollary 9.9 , executed at most twice, until its output is not ‘failure’; if both outputs are ‘failure’, so is the output of the algorithm. Let X be the first nonzero term of this filtration. It is semistable; hence we may put λ = η det ( X ) = nd( X ) = nd 1 ( M ) ≤ q d/k . The module lattices M and X , of determinant at most q dn , are given by poly ( β ) bits (Lemma C.1(a) , (c) ); and λ ≥ 1, as X ⊆ R k is an integral lattice. Step 2: the width and the bounds. Let r = kn , ε = 2 − 4 , so that (14 ln (2 /ε )) 1 / 2 ≤ 6 . 97, and x = ln (16 r ). As k ≥ 2, x ≥ ln 32, and therefore 1 + (2 x ) 1 / 2 < 2 x 1 / 2 . Compute numbers ς, τ, τ ′ > 0 with rational squares such that ( √ r + 6 . 97) λ ≤ (2 π ) 1 / 2 ς ≤ ( √ r + 7) λ, ( √ r + 3 . 17) ς ≤ (2 π ) 1 / 2 τ, τ ≤ Φ r λ, ( 1 + (2 x ) 1 / 2 ) ς ≤ (2 π ) 1 / 2 τ ′ , τ ′ ≤ Φ ∞ r λ. Such numbers exist, because ( √ r + 3 . 17)( √ r + 7) < 2 π Φ r and ( 1 + (2 x ) 1 / 2 ) ( √ r + 7) < 2 x 1 / 2 ( √ r + 7) = 2 π Φ ∞ r . In these two inequalities, and in √ r + 6 . 97 < √ r + 7, the right-hand side is at least 1 + 1 / poly ( r ) times the left-hand side, and 1 ≤ λ ≤ q ; hence ς 2 , τ 2 and τ ′ 2 can be chosen with poly ( β ) bits and computed in polynomial time. Moreover ς ≥ ς ε ( rk X ) λ , as Theorem B(d) requires for X . Step 3: the algorithm. Draw up to 12 samples by the algorithm of Theorem B(d) , for X , ς , ε and the center 0; return the first y ̸ = 0 with ∥ y ∥≤ τ and ∥ y ∥ ∞ ≤ τ ′ , and ‘failure’ if there is none. Step 4: the probability of failure. Let y ∼D X,ς . • By Lemma A.2(b) , ∥ y ∥ > τ with probability at most e − 5 . • The square of a given coefficient of y is ⟨ y, By ⟩ for a symmetric operator B ≥ 0 on X R with Tr B = ∥ B ∥≤ 1. If B = 0, the coefficient is 0; otherwise, by the same lemma, it exceeds τ ′ in absolute value with probability at most e − x = 1 / (16 r ). As y has r 1 coefficients, ∥ y ∥ ∞ > τ ′ with probability at most 16 . 88 • As λ 1 ( X ∗ ) ≥ 1 /λ , the event y = 0 has probability at most 3 4 (Lemma A.7 ). Hence a sample satisfies the conditions of Step 3 with probability at least 1 − 3 4 − e − 5 − 1 16 − 2 − 4 > 0 . 11, and 0 . 89 12 < 1 4 . In Step 1 both outputs are ‘failure’ with probability at most 1 4 ; therefore ‘failure’ has probability at most 1 4 + 1 4 . The bound for the number of steps in Theorem B(d) , with k ∗ ≤ k + 1 ≤ 2 k , is of the asserted form.

Proof of Theorem D (b) . This is Corollary 13.6(c) , with Corollary 9.9 . The uniqueness of L in Corollary 13.6(b) , and the inclusions in L stated there, are [ FPMS22 , Lemma 2.8]. In the terminology of [ FPMS22 , Section 2.4] the gap of M is γ ( M ) = nd ( M ) / min L ′ nd ( L ′ ), where L ′ ranges over the saturated rank-one submodules of M , and L is the densest rank-one submodule of M . The problem γ -wc-uSVP mod [ FPMS22 , Definition 2.14] is defined over all number fields, and its instances have gap at least γ ; therefore the algorithm of Theorem D(b) solves it over K for every γ > 1, and certifies that γ ( M ) ≤ 1 if this holds. The computation of a rank-one submodule whose normalized determinant is within a given factor of the least one is the dense ideal problem [ MSD20 , Definition 2.7] (compare the densest-ideal oracle in [ DEdP25 , Section 1.3]); for semistable M the algorithm does not compute a densest rank-one submodule.

### 13.2 (changed in this step)

title: Corollary 13.2

statement: Corollary 13.2 (Short vectors and close vectors; bounds in terms of η det ) . Assume (Sampler) . There are two quantum algorithms with the following properties. Let M be a module lattice of ring degree n and rank k , and λ ≥ η det ( M ) a number with λ 2 a ∈ Q for an integer a ≥ 1 ; the number λ is given by a , in unary, and λ 2 a . Let r = kn and κ r = 1 + 1 / (30 r ) , and let m ∗ be as in Theorem B , with k ∗ = k + 1 . (a) Given M and λ , the first computes, with zero error within 2 C log 2 m ∗ β C steps, linearly independent vectors y 1 , . . . , y r ∈ M of norm at most Φ r λ/κ r . (b) Given M , λ and t ∈ M ⊗ Q , the second computes, with zero error within 2 C log 2 m ∗ β C steps, a vector y ∈ M with ∥ t − y ∥≤ Φ r λ/κ r . The algorithm for (a) follows Regev’s reduction of the computation of short linearly indepen- dent vectors to discrete Gaussian sampling [ Reg09 , Lemma 3.17]; that for (b) is standard (compare [ Kle00 , GPV08 ]). 83

uses: 9.9, 10.8, 11.4, 11.7, A.2, A.5, A.7, B

Use B(d) with error ε=1/16. Choose rational squared widths and cutoffs with (√r+6.98)λ≤√(2π)ς≤(√r+7)λ and (√r+4)ς≤√(2π)τ≤√(2π)Φ_r λ/κ_r. The second interval has slack since (√r+4)κ_r≤√r+4+1/6<√r+7. Both choices are polynomial-bit and computable by approximation and rational rounding: the relative interval widths are inverse polynomial in r, and λ is specified by a unary root degree and a rational power. The lower width bound exceeds the sampling threshold from 11.7, since √(14 ln 32)<6.98 and λ≥η_det(M).

By 11.4, λ_1(M*)≥nd_1(M*)=1/η_det(M)≥1/λ. For x=4, A.5 with the dual metric scaled by ς² gives ξ=ρ_(1/ς)(M*\0)≤2e^(−4), using the lower width bound. For an ideal sample at any center c, A.2 with the identity and x=5 bounds the probability of distance >τ by e^(−5)(1+ξ)/(1−ξ), or by e^(−5) at zero. For each draw run B(d) afresh with independent randomness and no inherited advice, adding ε to tail bounds even conditional on earlier draws.

For (a), draw at zero and retain vectors of norm ≤τ outside the K-span of the retained vectors. Until k have been kept, the span is proper, so A.7 and the zero-center bound give conditional retention probability ≥1/4−e^(−5)−ε≥1/6. The expected draws to keep k are ≤6k and stopping after 12k draws gives failure probability ≤1/2. On success return ζ^i times the retained vectors for 0≤i<n. They are rationally independent by the field basis and K-independence, and ζ preserves length. For (b), draw once at t and return the sample only if its distance is ≤τ. The shifted tail plus ε is less than 1/2. Every nonfailure output meets the bound, and the polynomial number of B(d) calls at ranks ≤k, with polynomial-bit data, fits the stated time.

For using these algorithms along the canonical filtration, 9.9 computes its terms and quotients in polynomial-bit encodings. The successive normalized determinants α_i have rational even powers and by 10.8 satisfy η_det(M_i)=α_i=nd_min(M/M_(i−1)). The factor Φ_r/κ_r is increasing in r, so one can use it for all the terms. In B(b,c) at most k+2 calls of ranks up to k+1 are needed, each with at most ⌈log₂(2k+4)⌉ attempts, giving total failure probability at most 1/2 by a union bound.

parent dependencies: 9.9, A.2, A.5, A.7, B

parent contract: Corollary 13.2. Corollary 13.2 (Short vectors and close vectors; bounds in terms of η det ) . Assume (Sampler) . There are two quantum algorithms with the following properties. Let M be a module lattice of ring degree n and rank k , and λ ≥ η det ( M ) a number with λ 2 a ∈ Q for an integer a ≥ 1 ; the number λ is given by a , in unary, and λ 2 a . Let r = kn and κ r = 1 + 1 / (30 r ) , and let m ∗ be as in Theorem B , with k ∗ = k + 1 . (a) Given M and λ , the first computes, with zero error within 2 C log 2 m ∗ β C steps, linearly independent vectors y 1 , . . . , y r ∈ M of norm at most Φ r λ/κ r . (b) Given M , λ and t ∈ M ⊗ Q , the second computes, with zero error within 2 C log 2 m ∗ β C steps, a vector y ∈ M with ∥ t − y ∥≤ Φ r λ/κ r . The algorithm for (a) follows Regev’s reduction of the computation of short linearly indepen- dent vectors to discrete Gaussian sampling [ Reg09 , Lemma 3.17]; that for (b) is standard (compare [ Kle00 , GPV08 ]). 83

parent proof:

Proof. Samples are drawn by the algorithm of Theorem B(d) for M , with ε = 2 − 4 . Step 1: the width ς and the bound τ . We have (14 ln (2 /ε )) 1 / 2 ≤ 6 . 97 and (2 · 5) 1 / 2 ≤ 3 . 17, and for all r ≥ 1 1 ( √ r + 6 . 97)( √ r + 3 . 17) ( 1 + 1 )( 1 + ) ≤ ( √ r + 7) 2 . 2 r 30 r Indeed, the product of the last two factors on the left-hand side is at most 1+0 . 55 /r . Hence the left-hand side is at most r + 10 . 14 √ r + 22 . 1 + 0 . 55 + 5 . 58 + 12 . 2, and the right-hand side is r + 14 √ r + 49. Because of the factor 1 + 1 2 r there are numbers ς, τ > 0 with rational squares and ( √ r + 6 . 97) λ ≤ (2 π ) 1 / 2 ς, ( √ r + 3 . 17) ς ≤ (2 π ) 1 / 2 τ, τ ≤ Φ r λ/κ r , and such numbers can be computed in polynomial time. Then ς ≥ ς ε ( r ) η det ( M ), as Theorem B(d) requires. Step 2: tail bounds. We have λ 1 ( M ∗ ) ≥ nd min ( M ∗ ) = 1 /η det ( M ) ≥ 1 /λ , and therefore (2 π ) 1 / 2 ς λ 1 ( M ∗ ) ≥ √ r + 6 . 97 . Let ξ = ρ 1 /ς ( M ∗ \ 0). Lemma A.5 , applied to M ∗ , to S = ς 2 b for the inner product b of M ∗ and to x = 4, gives ξ ≤ 2 e − 4 . By Lemma A.2(a) , (b) , applied to the identity operator and to x = 5, for every center c a vector y ∼D M,ς,c satisfies ∥ y − c ∥ > τ with probability at most 1+ ξ 1 − ξ e − 5 , and at most e − 5 if c = 0. Step 3: the algorithm for (a) . 1. Draw samples y for the center 0. Keep y if ∥ y ∥≤ τ and y does not lie in the span over K of the samples that were kept. 2. Stop when k samples are kept, and return the vectors ζ i y , 0 ≤ i < n , for these k samples y . Return ‘failure’ if a further sample is needed after 12 k samples. The vectors that are returned are linearly independent, and of norm at most τ . As long as fewer than k samples are kept, their span is a proper subspace. Therefore, by Lemma A.7 , a sample is kept with probability at least 1 − 3 4 − e − 5 − 2 − 4 ≥ 1 6 , conditionally on the preceding samples. The expected number of samples that are needed is therefore at most 6 k ; by Markov’s inequality ‘failure’ has probability at most 1 2 . Step 4: the algorithm for (b) . Draw a sample y for the center t ; return it if ∥ t − y ∥≤ τ , and ‘failure’ otherwise. The vector y is returned with probability at least 1 − 1+ ξ 1 − ξ e − 5 − 2 − 4 ≥ 1 2 . Terms and quotients of the canonical filtration. In the proofs of parts (b) and (c) of Theorem B let M be the module lattice of the theorem, of ring degree n and rank k , let r = kn , and let κ r = 1 + 1 / (30 r ) as in Corollary 13.2 . Let ( M i ) i ≤ s be the canonical filtration of M , computed by the algorithm of Corollary 9.9 , and α i = nd( M i /M i − 1 ). • The terms M i and the quotients M/M i are module lattices, given by poly( β ) bits. • By ( 10.3 ) the term M i , i ≥ 1, satisfies η det ( M i ) = α i , some even power of which is rational, and nd min ( M/M i ) = α i +1 for i < s . • The function r ′ ↦ Φ r ′ /κ r ′ increases; hence the bounds of Corollary 13.2 , with Φ r /κ r , hold for all terms. 84 • Each of the algorithms of the two parts makes at most k + 2 calls to algorithms with zero error, in ranks at most k + 1. Each call is executed at most ⌈ log (2 k + 4) ⌉ times, until its output is not ‘failure’; therefore ‘failure’ has probability at most 1 2 .

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-D

proof-13_2

target-D

target-13_2
