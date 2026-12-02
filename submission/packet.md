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

25.5 | Lemma 25.5 | uses 20.2, 20.5

25.6 | Corollary 25.6 | uses 20.16, 25.5

16.1 | Definition 16.1 | uses fixed foundations

20.1 | Definition 20.1 | uses 16.1

25.7 | Definition 25.7 | uses 20.1, 6.3

25.8 | Definition 25.8 | uses fixed foundations

25.9 | Lemma 25.9 | uses fixed foundations

25.10 | Definition 25.10 | uses fixed foundations

25.11 | Lemma 25.11 | uses fixed foundations

25.13 | Fact 25.13 | uses fixed foundations

25.14 | Proposition 25.14 | uses 25.13, 25.9, 6.1

25.15 | Proposition 25.15 | uses 10.5, 15.10, 15.11, 16.2, 20.4, 20.5, 25.5, 25.6, 25.7, 25.8, 25.9, 25.10, 25.11, 25.14

25.16 | Fact 25.16 | uses fixed foundations

10.4 | Definition 10.4 | uses 1.4, 10.5

25.4 | Proposition 25.4 | uses 10.4, 15.2, 15.5, 2.1, 2.3

25.1 | Theorem 25.1 | uses 10.5, 14.1, 15.1, 15.11, 16.2, 16.5, 17.16, 17.2, 20.2, 20.4, 25.15, 25.16, 25.4, 25.6, 4.3, 15.9, 20.5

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

10.5 [paper new] Lemma 10.5. Lemma 10.5 (Properties of the degree) . Let M , M ′ be lattices over O of ranks r , r ′ ; a lattice whose slope µ occurs is assumed to be nonzero. (Additivity) deg M = deg W + deg( M/W ) for every saturated submodule W of M . (Index) deg X = deg M − 1 N ln [ M : X ] for every sublattice X of finite index in M . In particular, a submodule that is not saturated has a smaller degree than its saturation. (Images) Let f : M → M ′ be an O -linear map with kernel Z ̸ = M . Then Z is a saturated sub- module, and the sublattice f ( M ) of M ′ satisfies µ ( M/Z ) ≤ µ ( f ( M )) + mean v ln ∥ f ∥ v . (Duality) µ ( M ∨ ) = − µ ( M ) . The map W ↦ W ⊥ = ( M/W ) ∨ is a bijection from the saturated submodules of M to those of M ∨ , and M ∨ /W ⊥ = W ∨ . In particular, µ max ( M ∨ ) = − µ min ( M ) . (Tensor products) µ ( M ⊗ M ′ ) = µ ( M ) + µ ( M ′ ) , and µ ( ∧ g M ) = g µ ( M ) for 1 ≤ g ≤ r . (Scaling) µ ( M, uh ) = µ ( M, h ) − 1 2 mean v ln u v for every family u = ( u v ) v ∈ V of positive numbers, where uh = ( u v h v ) v ∈ V . (Finiteness) Only finitely many saturated submodules of M have degree greater than a given bound. In particular, the suprema d M ( g ) are attained. These properties are well known; for (Additivity) and (Index) see [ Gra84 , Lemma 1.8, Fact 1.4]. 55

14.1 [paper new] Theorem 14.1. Theorem 14.1 (Approximation of the canonical polygon over O N ) . There are a constant C , which may depend on the constant c s of Definition 9.5 , and a classical randomized algorithm Approx with a sampling oracle such that the following holds. Let N be a power of two, let δ ≥ 2 , let U be a lattice of rank δ over O N whose metric h is defined over E N , and 0 < η ≤ 1 a rational number, given by at most β bits in total; let m ∗ = ⌈ (2 N/η ) Cδ 2 2 Cδ 4 ⌉ , m ♯ = ⌈ C δ 2 log(2 δN/η ) /η ⌉ . For every sampling oracle, every terminating execution on ( U, η ) returns objects as described in (a) to (c) ; moreover (d) and (e) hold. (a) Terms. A chain W : 0 = Y 0 ⊊ · · · ⊊ Y s = U of terms of the canonical filtration of U over O N (Definition 10.9 ) that contains every nonzero proper term whose rank g satisfies µ g ( U ) − µ g +1 ( U ) > 3 8 η . (b) Certificate. An integer m with δ 2 ≤ m ≤ m ♯ and a certificate that p U ≤ p W + 3 16 η , with exponent m (Definition 15.13 ) . 3 (c) An integral form on U . A rational number a and an integral form F on U with 10 δ a h ≤ F ≤ 1 δ a h and ln a ≤ 2 p W (1) + 4 ln Θ 0 ( N ) + C δ 2 , where Θ 0 ( N ) = 17 N ln 1 / 2 (2 N 2 ) ; moreover p W (1) ≤ µ max ( U ) . 91 (d) Oracle calls. Every call is made on a sampling instance (Definition 9.5 ) of rank at most m ∗ and of at most ( m ∗ β ) C bits. (e) Running time. If the sampling oracle is Gaussian, the expected number of steps, a call counting as one step, conditionally on all that precedes the execution, is at most 2 C log 2 2 N ( m ∗ β ) C . The lattice U need not arise from a module lattice (Definition 15.6 ). Applied to the lattices between p U and U , where p is the prime ideal above 2 (Lemma 15.3 ), Theorem 14.1 yields Theorem A (Section 24 ). The proof of Theorem 14.1 is in Section 23 ; there Approx over O N/ 2 is applied to restrictions of scalars of lattices over O N .

15.1 [paper new] Definition 15.1. Definition 15.1 (The field E , the ring O , the normalized trace) . Let N ≥ 1 be a power of two, z a primitive 4 N -th root of unity, and E = E N = Q ( z + z − 1 ) , O = O N = Z [ z + z − 1 ] , θ 0 = 1 , θ j = z j + z − j ( j ≥ 1) . Let V be the set of real places of E , x v ∈ R the image of x ∈ E at v , and E R = E ⊗ Q R . Let tr = 1 N Tr E/ Q , the normalized trace , and O ♯ = { x ∈ E : tr( x O ) ⊆ Z } . The field E is totally real of degree N , and O is its ring of integers [ Was97 , Proposition 2.16]; P O 1 = Z . Hence V has N elements, E R = R V , mean v x v = 1 N v x v and tr x = mean v x v . The fractional ideal O ♯ is N times the codifferent of O . In Part 3 , E and O denote E N and O N , except in Sections 15.2 , 20 and 25 and in Section 24.2 up to the end of the proof of Theorem 24.5 , where they are an arbitrary number field and its ring of integers unless stated otherwise. Lemmas 15.2 and 15.3 are well known.

15.10 [paper new] Definition 15.10. Definition 15.10 (Shapes, flag vectors, Weyl modules) . • A shape is a partition with at most δ parts, that is, a vector ν = ( ν 1 ≥· · · ≥ ν δ ≥ 0) g a g ω g with the fundamental weights ω g = (1 g , 0 δ − g ), of integers. We write ν = P g a g columns in 1 ≤ g ≤ δ , of GL δ ; the shape ν has a g columns of length g , and ν 1 = P total. The lengths of its columns are written in increasing order, c 1 ≤· · · ≤ c l , where g a g p U ( g ). l = ν 1 . Let p U ( ν ) = P i ∧ c i U , with the induced metric, where ∥ x 1 ∧· · ·∧ x g ∥ 2 v = • Let T ν ( U ) = N g ( ∧ g U ) ⊗ a g = N det ) (Definition 10.3 ); products of the same factors in another order are ( h v ( x a , x b ) identified with T ν ( U ) by the permutation of the factors. i ( x 1 ∧· · ·∧ x c i ) • For a field F ⊇ E , a flag vector of shape ν over F is a multiple of a tensor N for a basis ( x a ) of U ⊗ F ; let V ν ( F ) be the span of these flag vectors. • The Weyl module of shape ν is the saturated submodule L ν = L ν ( U ) = T ν ( U ) ∩ V ν ( E ) of T ν ( U ), with the induced metric T ; let L m,g = L mω g and V m,g = V mω g . • A unit flag vector of shape ν at a real place v is a flag vector p of shape ν over C , where E is embedded in C by v , with T v ( p , ¯ p ) = 1, for the C -bilinear extension of T v . It is real if it lies in T ν ( U ) v . 99 Thus L m,g is the intersection of ( ∧ g U ) ⊗ m with the span over E of the powers w m = w ⊗ m of the decomposable vectors w ∈∧ g U E . Moreover L 0 = O , the lattice L m,δ = ( ∧ δ U ) ⊗ m has rank one, and L ν ( Z δ ), without the metric, is the usual Weyl module of highest weight ν over Z , that is, the coSchur functor K ν ( Z δ ) of [ ABW82 , Definition II.1.3] (compare Lemma 20.10 ). In particular L m, 1 consists of the symmetric tensors in U ⊗ m ; it is the m -th divided power of U (see [ ABW82 , Section I.4] for free modules), and in general it is not the symmetric power. The Schur functors, which are denoted by the letter L in [ ABW82 ] and include the symmetric powers, are dual to the coSchur functors; there the Schur functor dual to K ν is indexed by the partition conjugate to ν [ ABW82 , Proposition II.4.1]. The space V ν ( F ) is the Cartan component of T ν ( U ) ⊗ F , that is, its irreducible subrepresentation of highest weight ν . The flag vectors of shape ν over a field F ⊇ E are the multiples of the vectors in the orbit under GL ( U ⊗ F ) of a highest weight vector of V ν ( F ) (Section 20.1 ); the name is that of [ Mey09 , Definition 19]. g a g ω g and ν ′ be

15.11 [paper new] Lemma 15.11. Lemma 15.11 (Products; chains of saturated submodules) . Let ν = P shapes. (a) L ν + ν ′ is a saturated submodule of L ν ⊗ O L ν ′ , with the induced metric, and its unit flag vectors are products p ⊗ p ′ of unit flag vectors. (b) Let ( W g ) be a chain of saturated submodules of U , one of rank g for every g with i ∧ c i W c i is a saturated rank-one submodule of L ν , spanned by a flag a g > 0 . Then N g a g deg W g . In particular, for a saturated submodule W of vector over E , of degree P rank g , ( ∧ g W ) ⊗ m is a saturated rank-one submodule of L m,g of degree m deg W .

15.9 [paper new] Lemma 15.9. Lemma 15.9 (Properties of integral forms) . Let ϕ be a totally positive definite integral form on ( M, h ) . (a) Slopes. Let Y ̸ = 0 be a sublattice, and Ω v real numbers with ϕ v ≤ e Ω v h v on Y v , for all v . Then deg ϕ Y ≤ 0 and 2 µ ( Y ) ≤ mean v Ω v . In particular 2 µ max ( M ) ≤ ln ∥ ϕ ∥ h . (b) Products and restrictions. For an integral form ϕ ′ on ( M ′ , h ′ ) the forms ϕ ⊗ ϕ ′ on M ⊗ M ′ and ∧ g ϕ on ∧ g M are integral forms, of operator norms at most ∥ ϕ ∥ h ∥ ϕ ′ ∥ h ′ and ∥ ϕ ∥ g h , respectively; the restriction of ϕ to a sublattice is an integral form.

16.2 [paper new] Lemma 16.2. Lemma 16.2 (Monotonicity) . (a) Let u be a concave function on { 0 , . . . , δ } with u (0) = 0 , and x, x ′ ∈ R δ with x ≤ x ′ . Then u ( x ) ≤ u ( x ′ ) . (b) Let ν be a shape with l columns, none of length δ , and λ ≤ 2 ν a shape. Then f ( λ ) ≤ 2 f ( ν ) ; and if λ ◦ has at most l columns, then f ( λ ) ≤ 2 (1 − 1 2 τ ) f ( ν ) .

16.5 [paper new] Definition 16.5. Definition 16.5 (A bound in terms of p , f and c ) . Let p be a concave function on { 0 , . . . , δ } with p (0) = 0. For a real function H , defined at least on the shapes with at most D columns, and a number A ≥ 0 we consider the condition H ( ν ) ≤ 2 p ( ν ) + A f ( ν ) + c ( ν 1 ) (Shape bound) for all ν ̸ = 0 with a δ = 0 and ν 1 ≤ D .

17.16 [paper new] Theorem 17.16. Theorem 17.16 (The algorithm Approx with a rank-two oracle) . For every sampling oracle and every rank-two oracle, every terminating execution of Construction 17.15 returns objects as described in (a) to (c) of Theorem 14.1 , and (17.5) ln a ≤ 2 p W (1) + 1 + 4 ϑ 0 + C c δ 2 . In every execution there are at most Cδ 2 log (2 β/η ) outer iterations, for an input of at most β bits, and at most δ − 1 executions of the first stage return saturated submodules; and D satisfies ( 16.4 ) . 112

17.2 [paper new] Lemma 17.2. Lemma 17.2 (Elementary properties of majorized forms) . Let ( ϕ, G, s ) be a majorized form on (Σ , T, P ) , and let Ω= ln s . (a) We have ϕ ≤ G and ∥ ϕ v ∥ P ≤ e Ω . If P v is an orbit of a compact group that acts irreducibly on Σ v ⊗ C and preserves the Hermitian form T v ( x, ¯ y ) , then G ′ ≤∥ G ′ ∥ P rk Σ · T v for all positive semidefinite forms G ′ on Σ v ; in particular G v ≤ s rk Σ · T v . (b) If Y is a saturated rank-one submodule of Σ such that, for every v , the space Y v is spanned by a real element of P v , then 2 deg T Y ≤ Ω . (c) Let ( ϕ ′ , G ′ , s ′ ) be a majorized form on (Σ ′ , T ′ , P ′ ) , and Ξ a saturated submodule of Σ ⊗ Σ ′ , with the induced metric and with norming sets whose elements are of the form p ⊗ p ′ with p ∈ P v , p ′ ∈ P ′ v . Then the restrictions of ϕ ⊗ ϕ ′ and G ⊗ G ′ to Ξ , together with the number ss ′ , constitute a majorized form on Ξ . (d) If ϕ ′ is an integral form on Σ with ϕ ′ ≤ x T , and s ′ > 0 is a rational number with s ′ ≥ x rk Σ , then ( ϕ ′ , s ′ T, s ′ ) is a majorized form. (e) For a functional y , a metric G ′ and c > 0 we have Tr (( G ′ + c y 2 ) − 1 y 2 ) ≤ 1 /c at every place, where y 2 is the form y ( x ) y ( x ′ ) . If ( G 1 , s 1 ) satisfies ( 17.1 ) for a metric K 1 , and c i ∥ y i,v ∥ 2 P ≤ s i for functionals y i on Σ E and rational c i , s i > 0 , 1 < i ≤ l , then i> 1 c i y 2 i> 1 c i y 2 i . ( l G 1 + l P i , l P i ≥ 1 s i ) satisfies ( 17.1 ) for every metric K ≤ K 1 + P

20.2 [paper new] Fact 20.2. Fact 20.2 (Representations of GL δ [ FH91 , Lectures 14 and 15], [ Ful97 , §§8.2 and 8.3]) . Let Q ⊆ F ⊆ C . (Irreducibility) V ν ( F ) = V ν ( Q ) ⊗ F is an irreducible representation, of highest weight ν . It is spanned by the γ p ν with γ in any Zariski dense subset of the lower unitriangular matrices. (Isotypic components) Orthogonal complements of subrepresentations are subrepresenta- tions, and adjoints of equivariant maps are equivariant. Every tensor representation X is the orthogonal sum of its isotypic components , one for every shape λ ; the λ -isotypic component is a sum of copies of V λ . Equivariant maps map λ -isotypic components to λ -isotypic components, and those from V λ to itself are scalars. a<b ≤ δ d ab ( ν ) , (Dimension) With d ab ( ν ) = ν a − ν b + b − a and d ( ν ) = Q d ( ν ) d ab ( ν ) Y rk L ν = dim V ν = (20.2) a<b b − a = Q k<δ k ! . Hence rk L m,g ≤ ( m +1) g ( δ − g ) , rk L ν ≤ (1+ ν 1 ) δ ( δ − 1) / 2 and d ( ν ) ≤ ( ν 1 + δ − 1) δ ( δ − 1) / 2 . 121 (Unitary group) The unitary group U( δ ) preserves the standard Hermitian inner products and acts irreducibly on V ν ( C ) . The second equality in ( 20.2 ) is Weyl’s dimension formula. A nonzero λ -isotypic component contains nonzero vectors of weight λ . By ( 20.1 ) , T ν is the orthogonal sum of V ν and of λ -isotypic components with λ < ν . Let pr ν be the orthogonal projection of T ν onto V ν . The flag vectors of shape ν over a field F ⊇ E are the multiples of the vectors γ p ν , γ ∈ GL δ ( F ), in the orbit of the highest weight vector p ν of V ν .

20.4 [paper new] Definition 20.4. Definition 20.4 (Elementary natural map) . An elementary natural map is, up to sign, a composition of tensor products of comultiplications ∧ i + i ′ →∧ i ⊗∧ i ′ , exterior products ∧ i ⊗∧ i ′ →∧ i + i ′ and permutations of factors. An elementary natural map is equivariant, and the same formulas define an O -linear map between the corresponding tensor products of exterior powers of U . These maps are natural transformations that are defined over Z ; other natural transformations over Q , such as the projections pr ν , need not preserve the lattices.

20.5 [paper new] Definition 20.5. Definition 20.5 (Weak Weyl filtration) . Let T be a tensor product of spaces T µ , and X ⊆T a tensor representation. A weak Weyl filtration of X is a family ( λ ( α ) , R α , π α ) α ∈A , indexed by a finite totally ordered set, of shapes λ ( α ), equivariant maps R α : X → V λ ( α ) and elementary natural maps π α : T →T λ ( α ) with the following two properties. α V λ ( α ) . (Decomposition) The map x ↦ ( R α x ) α is an isomorphism of X onto L α ′ >α ker R α ′ . (Integrality) The maps π α and R α agree on X ≤ α = T Let X <α = X ≤ α ∩ ker R α , let B = T ( U ) ∩ X ( E ), where X ( E ) = X ⊗ Q E and T ( U ) is the corresponding tensor product of the lattices T µ ( U ), and let B ≤ α = B ∩ X ≤ α ( E ) and B <α = B ∩ X <α ( E ). As π α maps T ( U ) to T λ ( α ) ( U ), it follows that R α maps B ≤ α to L λ ( α ) ( U ), with kernel B <α . (20.3) Thus the B ≤ α form a filtration of B whose successive quotients are isomorphic to submodules of finite index of the L λ ( α ) ( U ), whereas the successive quotients of a Weyl filtration are isomorphic to Weyl modules [ Mat90 , 1.14]. By (Independence of the place) , ∥ R α ∥ with respect to the standard inner products is also the norm at every place, with respect to the metrics that h induces. 122

25.10 [paper new] Definition 25.10. Definition 25.10 (Optimal weighted flags) . Let ν ̸ = 0 be a shape, and 0 ̸ = y ∈T ν . A weighted flag ξ is optimal for y if w ( y, ξ ) = ∥ ξ ∥ 2 and w ( y, ρ ) ≤⟨ ξ, ρ ⟩ for all weighted flags ρ. 163 a ν a , and

25.11 [paper new] Lemma 25.11. Lemma 25.11 (The optimal weighted flag) . Let ν ̸ = 0 be a shape, b = P 0 ̸ = y ∈T ν . There is exactly one weighted flag ξ that is optimal for y . The coordinates of ξ + are nonnegative rational numbers with sum b .

25.12 [paper new] Definition 25.12. Definition 25.12 ( SL -semistable vectors) . A vector of a finite-dimensional rational repre- sentation of GL ( U C ) is SL -semistable if 0 does not lie in the Euclidean closure of its orbit under the special linear group of U C . The optimal weighted flag ξ maximizes w ( y, ρ ) / ∥ ρ ∥ among the weighted flags ρ with ∥ ρ ∥ > 0; if y is not SL -semistable, then ξ is, up to a translation and a dilation of the numbers x k , the instability flag of Kempf (see [ Che09 , Section 6] for products of general linear groups acting on tensor products). Lemma 25.11 and its proof are analogues of [ Che09 , Proposition 6.7], and the passage to a semistable vector in the proof of Proposition 25.14(b) may be compared with [ Che09 , Proposition 6.8]; these arguments go back to Kempf, Rousseau, Ramanan and Ramanathan, and Totaro (see [ Che09 , Section 6]).

25.14 [paper new] Proposition 25.14. Proposition 25.14 (Isotypic components of tensor powers) . Let ν ̸ = 0 be a shape, 0 ̸ = y ∈ V ν , and ξ the weighted flag that is optimal for y . (a) Let j ≥ 1 be an integer. If the λ ′ -isotypic component of y ⊗ j ∈ V ⊗ j ν is not zero, then ∥ λ ′ ∥≥ j ∥ ξ ∥ . In particular, λ ′ < j ξ + does not hold. (b) There is an integer j ≥ 1 such that j ξ + is integral and the ( j ξ + ) -isotypic component of y ⊗ j is not zero. For j as in (b) , the shape j ξ + is therefore minimal, in the dominance order, among the highest weights of the nonzero isotypic components of y ⊗ j . In terms of the moment polytope of y , the closure of the set of all λ ′ /j such that the λ ′ -isotypic component of y ⊗ j is not zero, Proposition 25.14 is the well-known description of its point of least norm by the optimal weighted flag; compare [ Nes84 , Section 5, Theorem 6.1, Appendix]. a ν a , and g k the dimensions of the subspaces of ξ .

25.16 [paper new] Fact 25.16. Fact 25.16 (A variant of Minkowski’s first theorem [ Che09 , Proposition 2.7]) . Let E be a number field of degree N and discriminant ∆ E . Every lattice M of rank r ≥ 1 over its ring of 1 integers has a saturated rank-one submodule of degree at least µ max ( M ) − 1 2 ln r − 2 N ln | ∆ E | .

25.4 [paper new] Proposition 25.4. Proposition 25.4 (Transference) . Let ( M, h ) be a lattice of rank r ≥ 1 over O N , and let d M (1) be the largest degree of a saturated rank-one submodule of M (Definition 10.4 ) . Then M has a totally positive definite integral form ϕ with ln ∥ ϕ ∥ h ≤ 2 d M (1) + ln(4 r 3 N 3 ) .

25.5 [paper new] Lemma 25.5. Lemma 25.5 (Composition; minimal isotypic components) . Let ( λ ( κ ) , R κ , π κ ) κ ∈K be a weak Weyl filtration of a tensor representation X ⊆T . (a) Let ν be a shape and, for every κ ∈K , let ( λ ( α ) , R α , π α ) α ∈A κ be a weak Weyl filtration ) , for the pairs of V ν ⊗ V λ ( κ ) . Then the triples ( λ ( α ) , R α ◦ (1 ⊗ R κ ) , π α ◦ (1 ⊗ π κ ) ( κ, α ) with α ∈A κ , in the lexicographic order, form a weak Weyl filtration of V ν ⊗ X . (b) Let x ∈ X ⊗ Q F for a field F ⊇ Q , and let λ be a shape such that the λ -isotypic component of x is not zero, while its λ ′′ -isotypic components with λ ′′ < λ , in the dominance order, vanish. Then there is a κ ∈K with λ ( κ ) = λ and π κ ( x ) = R κ ( x ) ̸ = 0 .

25.6 [paper new] Corollary 25.6. Corollary 25.6 (Tensor powers) . For every shape ν ̸ = 0 and every j ≥ 1 the representation V ⊗ j ⊆T ⊗ j ν ν has a weak Weyl filtration with λ ( α ) ≤ j ν and ∥ R α ∥ 2 ≤ d ( ν ) j − 1 for all α .

25.7 [paper new] Definition 25.7. Definition 25.7 (Weighted flags; scalar product; Hilbert–Mumford weight) . • A weighted flag ξ = ( X k , x k ) k ≤ ℓ consists of subspaces 0 = X 0 ⊊ X 1 ⊊ · · · ⊊ X ℓ = U C and real numbers x 1 > · · · > x ℓ . Let g k = dim X k ; let ξ + ∈ R δ be the nonincreasing vector in which x k occurs g k − g k − 1 times, and ∥ ξ ∥ its Euclidean norm. • A basis B = ( e a ) of U C is compatible with ξ if every X k is spanned by a subset of it; then x B ( ξ ) ∈ R δ has the coordinate x k at the indices a with e a ∈ X k \ X k − 1 . Conversely, a basis B and a vector x ∈ R δ define the weighted flag ξ that is compatible with B , with x B ( ξ ) = x . • The scalar product of two weighted flags ξ and ρ = ( X ′ j , x ′ j ) j ≤ ℓ ′ , which is δ times that in [ Che09 , (21)], is X ⟨ ξ, ρ ⟩ = ) . j dim ( X k ∩ X ′ j / ( X k − 1 ∩ X ′ j + X k ∩ X ′ j − 1 ) k,j x k x ′ • For a vector z ̸ = 0 of a tensor representation (Definition 20.1 ) and a basis B let Σ B ( z ) ⊂ Z δ be the set of weights, for the diagonal torus of B , of the nonzero weight components of z . The Hilbert–Mumford weight of z with respect to ξ , with the sign opposite to that of Mumford’s numerical function (see [ Che09 , Proposition 6.3]), is w ( z, ξ ) = min {⟨ σ, x B ( ξ ) ⟩ : σ ∈ Σ B ( z ) } , for a basis B that is compatible with ξ . 162 Two weighted flags ξ and ρ have a common compatible basis: choose, for all k and j , vectors of X k ∩ X ′ j that form a basis modulo X k − 1 ∩ X ′ j + X k ∩ X ′ j − 1 . For every common compatible basis B we have ⟨ ξ, ρ ⟩ = ⟨ x B ( ξ ) , x B ( ρ ) ⟩ . The number w ( z, ξ ) does not depend on B . Indeed, the vectors z of a space T µ with i ( u i 1 ∧· · · ∧ u ic i ) with u ij ∈ X k ( i,j ) and z = 0 or w ( z, ξ ) ≥ t form the span of the tensors N P i,j x k ( i,j ) ≥ t , as the expansion of the u ij in the basis shows. A tensor product of spaces T µ is such a space, up to the order of the factors; and for a vector z of a direct sum of such spaces w ( z, ξ ) is the least of the numbers w ( z i , ξ ) for the nonzero components z i of z .

25.8 [paper new] Definition 25.8. Definition 25.8 (Flag vectors and one-parameter subgroups) . • Let ξ = ( X k , x k ) k ≤ ℓ be a weighted flag, and µ a shape whose column lengths c i are i w i , where w i spans ∧ c i X k for the k among the numbers g k = dim X k . Let p µ ( ξ ) = N with g k = c i . • Let θ : C × → GL ( U C ) be a one-parameter subgroup, diagonal in a basis B with exponents x ∈ Z δ . Let [ θ ] be the weighted flag that B and x define. The tensor p µ ( ξ ) is determined up to a nonzero scalar, and [ θ ] does not depend on B .

25.9 [paper new] Lemma 25.9. Lemma 25.9 (Properties of the Hilbert–Mumford weight) . Let ξ = ( X k , x k ) k ≤ ℓ be a weighted flag, and z, z ′ nonzero vectors of tensor representations. (a) w ( f ( z ) , ξ ) ≥ w ( z, ξ ) for every equivariant map f with f ( z ) ̸ = 0 , and w ( z ⊗ z ′ , ξ ) = w ( z, ξ ) + w ( z ′ , ξ ) . (b) Let z ∈T µ . Then w ( z, ξ ) ≤⟨ µ, ξ + ⟩ . If the column lengths of µ are among the numbers g k and w ( z, ξ ) = ⟨ µ, ξ + ⟩ , then z is a multiple of p µ ( ξ ) . (c) If a shape µ is q ξ + for a number q > 0 , then w ( p µ ( ξ ) , ρ ) = q ⟨ ξ, ρ ⟩ for every weighted flag ρ . (d) Let θ : C × → GL ( U C ) be a one-parameter subgroup. Then θ ( t ) z → 0 as t → 0 if and only if w ( z, [ θ ]) > 0 .

4.3 [paper new] Construction 4.3. Construction 4.3 (Subgroup state conversion) . Let 0 ≤ i < k , and for j ≤ w let Φ j be a state that hides H Γ i +1 , in a Γ-register with representation ∆ j . The following operations are applied to Φ 1 ⊗· · · ⊗ Φ w . 1. For each j , apply Hadamard gates to r 2 fresh qubits, then the operation | z ⟩| Ξ ⟩ ↦ | z ⟩ ∆ j (2 i z ) | Ξ ⟩ , and again Hadamard gates to the r 2 qubits; let η j denote the contents of these qubits. 2. Compute into w fresh qubits the vector y ̸ = 0 of F w j y j η j = 0 for which the 2 with P j y j 2 j − 1 is least. integer P The group Γ acts on all these qubits by the representation X O ∆( g ) = y | y ⟩⟨ y | ⊗ j : y j =1 ∆ j ( g ) , where the summand with index y acts as the identity on the registers j with y j = 0 and on the qubits that contain the η j . 29

## Units under review · full current arguments, with the parent version of every change

### 25.15 (changed in this step)

title: Proposition 25.15

statement: Proposition 25.15 (Rank-one submodules of a Weyl module). Let U be a lattice of rank δ ≥ 1 over the ring of integers of a number field E, let ν ≠ 0 be a shape, and let Y be a saturated rank-one submodule of L_ν(U). Then deg Y ≤ p_U(ν) + ½ ln d(ν).

uses: 10.5, 15.10, 15.11, 16.2, 20.4, 20.5, 25.5, 25.6, 25.7, 25.8, 25.9, 25.10, 25.11, 25.14

Proof. Let y ≠ 0 be a vector of Y, and ξ = (X_k, x_k)_{k≤ℓ} the weighted flag that is optimal for y (Definition 25.10, Lemma 25.11), so that w(y, ξ) = ∥ξ∥²; put x_{ℓ+1} = 0. Let Y = c y with a fractional ideal c. Let j be as in Proposition 25.14(b), let λ = jξ⁺ and g_k = dim X_k. Step 1: a flag vector. By Proposition 25.14 the shape λ satisfies the hypotheses of Lemma 25.5(b) for x = y^{⊗j} and the weak Weyl filtration of Corollary 25.6. Thus there is an index α with λ(α) = λ and z = π_α(y^{⊗j}) = R_α(y^{⊗j}) ≠ 0. In particular λ ≤ jν, hence ξ⁺ ≤ ν; and z ∈ V_λ(E). By Lemma 25.9(a), w(z, ξ) ≥ j w(y, ξ) = j∥ξ∥² = ⟨λ, ξ⁺⟩; by Lemma 25.9(b), equality holds. The column lengths of λ are the numbers g_k with k < ℓ and, if x_ℓ > 0, the number g_ℓ = δ. Therefore z is a multiple of p_λ(ξ) = ⊗_i w_i, by Lemma 25.9(b). Step 2: field of definition. Let k < ℓ, and let g_k be the length of the i-th column of λ. The contraction of z with functionals f_{i′} on the other factors of T_λ, defined over E, with f_{i′}(w_{i′}) ≠ 0, is a multiple w′ ≠ 0 of w_i that lies in ∧^{g_k} U_E. Hence X_k = {u ∈ U_C : u ∧ w′ = 0} is defined over E. Step 3: the degree of the flag vector. The saturated submodules W_k = U ∩ X_k, of rank g_k, form a chain. Let Z be the saturated rank-one submodule L_λ(U) ∩ Ez. By Lemma 15.11(b), Z = ⊗_i ∧^{c_i} W_{k(i)}, where c_i = g_{k(i)} are the column lengths of λ, and, with λ_{δ+1} = 0, deg Z = Σ_k (λ_{g_k} − λ_{g_k+1}) deg W_k = j Σ_k (x_k − x_{k+1}) deg W_k. As deg W_k ≤ p_U(g_k) and ξ⁺ ≤ ν, it follows that deg Z ≤ j p_U(ξ⁺) ≤ j p_U(ν) (Lemma 16.2). Step 4: comparison of deg Y and deg Z. We have c^j y^{⊗j} ⊆ T_ν(U)^{⊗j}. The map π_α is an elementary natural map (Definition 20.5), so it maps T_ν(U)^{⊗j} into T_λ(U) (Definition 20.4); hence c^j z = π_α(c^j y^{⊗j}) ⊆ T_λ(U) ∩ Ez = Z, as Ez ⊆ V_λ(E) and L_λ(U) = T_λ(U) ∩ V_λ(E) (Definition 15.10). By (Index) of Lemma 10.5, the definition of the degree, and Corollary 25.6, deg Z ≥ deg(c^j z) = j deg Y − mean_v ln(∥z∥_v/∥y∥_v^j) ≥ j deg Y − ½(j − 1) ln d(ν). With Step 3, j deg Y ≤ j p_U(ν) + ½(j − 1) ln d(ν); as d(ν) ≥ 1, division by j gives deg Y ≤ p_U(ν) + ½ ln d(ν).

parent dependencies: 10.5, 15.11, 15.9, 16.2, 25.11, 25.12, 25.14, 25.16, 25.4, 25.5, 25.6, 25.9

parent contract: Proposition 25.15. Proposition 25.15 (Rank-one submodules of a Weyl module) . Let U be a lattice of rank a ν a . Let δ ≥ 1 over the ring of integers of a number field E , let ν ̸ = 0 be a shape, and b = P Y be a saturated rank-one submodule of L ν ( U ) , let y ̸ = 0 be a vector of Y , and ( X k , x k ) k ≤ ℓ the weighted flag that is optimal for y (Lemma 25.11 ) . The spaces X k are defined over E and, with x ℓ +1 = 0 , X deg Y ≤ (25.1) 2 ln d ( ν ) ≤ p U ( ν ) + 1 2 ln d ( ν ) . k ≤ ℓ ( x k − x k +1 ) deg( U ∩ X k ) + 1 If y is SL -semistable (Definition 25.12 ) , then ℓ = 1 , and the first bound is b µ ( U ) + 1 2 ln d ( ν ) .

parent proof:

Proof. Let Y = c y with a fractional ideal c , and ξ = ( X k , x k ) k ≤ ℓ . Let j be as in Proposi- tion 25.14(b) , let λ = j ξ + and g k = dim X k . Step 1: a flag vector. By Proposition 25.14 the shape λ satisfies the hypotheses of Lemma 25.5(b) for x = y ⊗ j and the weak Weyl filtration of Corollary 25.6 . Thus there is an index α with λ ( α ) = λ and z = π α ( y ⊗ j ) = R α ( y ⊗ j ) ̸ = 0 . In particular λ ≤ j ν , hence ξ + ≤ ν ; and z ∈ V λ ( E ). By Lemma 25.9(a) , w ( z, ξ ) ≥ j w ( y, ξ ) = j ∥ ξ ∥ 2 = ⟨ λ, ξ + ⟩ ; by Lemma 25.9(b) , equality holds. The column lengths of λ are the numbers g k with k < ℓ and, if x ℓ > 0, the number g ℓ = δ . Therefore z is a multiple i w i , by Lemma 25.9(b) . of p λ ( ξ ) = N Step 2: field of definition. Let k < ℓ , and let g k be the length of the i -th column of λ . The contraction of z with functionals f i ′ on the other factors of T λ , defined over E , with f i ′ ( w i ′ ) ̸ = 0, is a multiple w ′ ̸ = 0 of w i that lies in ∧ g k U E . Hence X k = { u ∈ U C : u ∧ w ′ = 0 } is defined over E . Step 3: the degree of the flag vector. The saturated submodules W k = U ∩ X k , of rank g k , form a chain. Let Z be the saturated rank-one submodule L λ ( U ) ∩ Ez . By Lemma 15.11(b) , i ∧ c i W k ( i ) , where c i = g k ( i ) are the column lengths of λ , and, with λ δ +1 = 0, Z = N deg Z = X X k ( λ g k − λ g k +1 ) deg W k = j k ( x k − x k +1 ) deg W k , where x ℓ +1 = 0. As deg W k ≤ p U ( g k ) and ξ + ≤ ν , it follows that deg Z ≤ j p U ( ξ + ) ≤ j p U ( ν ) (Lemma 16.2 ). Step 4: comparison of deg Y and deg Z . We have c j y ⊗ j ⊆T ν ( U ) ⊗ j ; so c j z = π α ( c j y ⊗ j ) ⊆ Z . By (Index) of Lemma 10.5 , the definition of the degree, and Corollary 25.6 , ) ≥ j deg Y − 1 deg Z ≥ deg( c j z ) = j deg Y − mean v ln ( ∥ z ∥ v / ∥ y ∥ j v 2 ( j − 1) ln d ( ν ) . Division by j yields ( 25.1 ). Step 5: SL -semistable vectors. Let ℓ> 1; we show that y is not SL -semistable. Let B be compatible with ξ . As ξ + is not constant, δ ∥ ξ ∥ 2 > b 2 , by the Cauchy–Schwarz inequality. Thus all σ ∈ Σ B ( y ) satisfy ⟨ σ, δ x B ( ξ ) − b (1 , . . . , 1) ⟩≥ δ ∥ ξ ∥ 2 − b 2 > 0 . The coordinates of δ x B ( ξ ) − b (1 , . . . , 1) are rational, with sum 0. A suitable positive multiple of this vector is integral and gives the exponents of a one-parameter subgroup θ of the special linear group, and θ ( t ) y → 0 as t → 0 (Lemma 25.9(d) ). For ℓ = 1 we have x 1 = b/δ , and the sum in ( 25.1 ) is x 1 deg U = b µ ( U ). 166 Minkowski’s first theorem, combined with tensor powers, yields bounds for slopes [ Che09 , Section 9]. In the proof of Theorem 25.1 , Fact 25.16 is applied to lattices L λ ( U ) with λ ≤ j ν , and its error term, divided by j , tends to 0 as j →∞ . Fact 25.16 is due to Bost and Künnemann; see [ Che09 , Section 2].

Proof of (b) . The first two inequalities are (a) and Lemma 15.9(a) . There are only finitely many integral forms on L ν ( U ) of bounded operator norm, as their values at the pairs of elements of a Z -basis are elements of O that are bounded at all places; so the minimum is attained. By Propositions 25.4 and 25.15 there is an integral form ϕ on L ν ( U ), of rank r , with ln ∥ ϕ ∥ T ≤ 2 p U ( ν ) + ln d ( ν ) + ln(4 N 3 r 3 ) .

### 25.1 (changed in this step)

title: Theorem 25.1

statement: Theorem 25.1 (Maximal slopes of Weyl modules; integral forms) . Let U be a lattice of g a g ω g ̸ = 0 be a shape, rank δ ≥ 1 over the ring of integers of a number field E , let ν = P and ( W g ) a chain of saturated submodules of U , one of rank g for every g with a g > 0 . g a g deg W g ≤ µ max ( L ν ( U )) ≤ p U ( ν ) + 1 2 ln d ( ν ) . (a) Slopes. P (b) Integral forms. Let E = E N (Definition 15.1 ) , let r = rk L ν ( U ) , and let T be the metric of L ν ( U ) . Then, with the minimum over the totally positive definite integral forms ϕ on L ν ( U ) , X 2 ( 4 N 3 r 3 d ( ν ) ) . g a g deg W g ≤ 2 µ max ( L ν ( U )) ≤ min ϕ ln ∥ ϕ ∥ T ≤ 2 p U ( ν ) + ln 159 g a g deg W g and p U ( ν ) are linear in ν , and, for fixed δ and N , the error terms The bounds P 1 2 ln d ( ν ) and ln (4 N 3 r 3 d ( ν )) are logarithmic in ν 1 . The two bounds agree if the lengths of the columns of ν are ranks of terms of the canonical filtration, and the W g are these terms; for other shapes they need not agree (Example 25.3 ). For the shapes whose column lengths lie in { 1 , δ − 1 , δ } , and for all shapes if δ ≤ 4, a stronger form of the upper bound in (a) follows from results of Gaudron and Rémond [ GR13 ] (for δ = 4 together with [ Cou23 , Corollary 4.3]), and for fixed U the bound µ max ( L m,g ( U )) ≤ m p U ( g ) + o ( m ) follows from a theorem of Zhang [ Zha95 , Corollary (5.7)(2)]; see Remark 25.18 . Related work and open questions are discussed in Section 25.7 . Comparison with Theorem 14.1 . The upper bound in (b) is proved by transference (Proposition 25.4 ) and yields only the existence of an integral form, whereas the forms of Theorem 14.1 are computed. For U as in Theorem 14.1 , at the end of an execution of Approx , with the chain W that is returned, the majorized form on L ν ( U ), for a shape ν ̸ = 0 ) with a δ = 0 and at most D columns, has bound at most exp ( 2 p W ( ν ) + A ∗ f ( ν ) + c ( ν 1 ) (Definition 16.5 , Step 3 of the proof of Theorem 17.16 ), and the operator norm of its integral form is at most rk L ν ( U ) times the bound of the majorized form (Lemma 17.2(a) ). Here p W ≤ p U , and the term A ∗ f ( ν ) is linear in ν , whereas the upper bound in (b) holds for all shapes and contains no term that is linear in ν besides 2 p U ( ν ). The proof of Theorem 25.1 does not use Theorem 14.1 , and Sections 16 to 24 do not use Theorem 25.1 . Informal outline of the proof. Let y ̸ = 0 be a vector of a saturated rank-one submodule Y of L ν ( U ). A suitable power y ⊗ j is mapped to a flag vector by an equivariant map of norm at most d ( ν ) ( j − 1) / 2 that agrees at y ⊗ j with an elementary natural map (Definition 20.4 ), which maps T ν ( U ) ⊗ j into T λ ( U ) for a shape λ . This yields deg Y ≤ p U ( ν ) + 1 2 ln d ( ν ) (Proposition 25.15 ). For a saturated submodule Y one of the maps of the weak Weyl filtration of V ⊗ j (Corollary 25.6 ) maps a subquotient of Y ⊗ j , of slope at least j µ ( Y ), ν injectively into a Weyl module L λ ( U ) with λ ≤ j ν . Minkowski’s first theorem for L λ ( U ) and the bound for rank-one submodules yield a bound for µ ( Y ), as j tends to infinity. The last inequality of Theorem 25.1(b) follows from the bound for rank-one submodules by transference (Proposition 25.4 ). The proof of the bound for rank-one submodules uses invariants that do not vanish at semistable points (Remark 25.19 ) and an analogue of the instability flag of Kempf; the passage from rank-one submodules to slopes combines Minkowski’s first theorem with tensor powers.

uses: 10.5, 14.1, 15.1, 15.11, 16.2, 16.5, 17.16, 17.2, 20.2, 20.4, 25.15, 25.16, 25.4, 25.6, 4.3, 15.9, 20.5

Proof of Theorem 25.1 . Step 1 of (a) : saturated submodules of the tensor powers. The first inequality is Lemma 15.11(b) . Let Y ̸ = 0 be a saturated submodule of L ν ( U ), let j ≥ 1, and let ( λ ( α ) , R α , π α ) be the weak Weyl filtration of Corollary 25.6 . The lattice Y ⊗ j , of slope j µ ( Y ) by (Tensor products) of Lemma 10.5 , is a saturated submodule of B = L ν ( U ) ⊗ j . Here B = T ν ( U ) ⊗ j ∩ V ν ( E ) ⊗ j , as in ( 20.3 ), because L ν ( U ) is a direct summand of T ν ( U ). Let Y α = Y ⊗ j ∩ B ≤ α . By ( 20.3 ) the map R α maps Y α to L λ ( α ) ( U ), with kernel Y ′ By (Additivity) of α = Y ⊗ j ∩ B <α , the preceding module of the chain of the Y α . Lemma 10.5 some quotient Y α /Y ′ α ̸ = 0 has slope at least j µ ( Y ). Step 2 of (a) : the bound. Let λ = λ ( α ) for such an α , and let N = [ E : Q ]. By (Images) and (Index) of Lemma 10.5 and by Corollary 25.6 for the first inequality, and by Fact 25.16 , Proposition 25.15 and rk L λ ≤ d ( λ ) for the second, 1 j µ ( Y ) − 1 2 ( j − 1) ln d ( ν ) ≤ µ max ( L λ ( U )) ≤ p U ( λ ) + ln d ( λ ) + 2 N ln | ∆ E | . As λ ≤ j ν , we have p U ( λ ) ≤ j p U ( ν ) (Lemma 16.2 ) and ln d ( λ ) ≤ δ 2 ln ( jν 1 + δ ), by (Dimension) of Fact 20.2 . Dividing by j and letting j tend to infinity, we obtain µ ( Y ) ≤ p U ( ν ) + 1 2 ln d ( ν ), which proves the second inequality.

Proof of (b). The first two inequalities are (a) and Lemma 15.9(a). There are only finitely many integral forms on L_ν(U) of bounded operator norm, as their values at the pairs of elements of a Z-basis are elements of O that are bounded at all places; so the minimum is attained. By Proposition 25.15, every saturated rank-one submodule of L_ν(U) has degree at most p_U(ν) + ½ ln d(ν); so by Proposition 25.4 there is an integral form ϕ on L_ν(U), of rank r, with ln∥ϕ∥_T ≤ 2p_U(ν) + ln d(ν) + ln(4N³r³).

parent dependencies: 10.5, 14.1, 15.1, 15.11, 16.2, 16.5, 17.16, 17.2, 20.2, 20.4, 25.15, 25.16, 25.4, 25.6, 4.3

parent contract: Theorem 25.1. Theorem 25.1 (Maximal slopes of Weyl modules; integral forms) . Let U be a lattice of g a g ω g ̸ = 0 be a shape, rank δ ≥ 1 over the ring of integers of a number field E , let ν = P and ( W g ) a chain of saturated submodules of U , one of rank g for every g with a g > 0 . g a g deg W g ≤ µ max ( L ν ( U )) ≤ p U ( ν ) + 1 2 ln d ( ν ) . (a) Slopes. P (b) Integral forms. Let E = E N (Definition 15.1 ) , let r = rk L ν ( U ) , and let T be the metric of L ν ( U ) . Then, with the minimum over the totally positive definite integral forms ϕ on L ν ( U ) , X 2 ( 4 N 3 r 3 d ( ν ) ) . g a g deg W g ≤ 2 µ max ( L ν ( U )) ≤ min ϕ ln ∥ ϕ ∥ T ≤ 2 p U ( ν ) + ln 159 g a g deg W g and p U ( ν ) are linear in ν , and, for fixed δ and N , the error terms The bounds P 1 2 ln d ( ν ) and ln (4 N 3 r 3 d ( ν )) are logarithmic in ν 1 . The two bounds agree if the lengths of the columns of ν are ranks of terms of the canonical filtration, and the W g are these terms; for other shapes they need not agree (Example 25.3 ). For the shapes whose column lengths lie in { 1 , δ − 1 , δ } , and for all shapes if δ ≤ 4, a stronger form of the upper bound in (a) follows from results of Gaudron and Rémond [ GR13 ] (for δ = 4 together with [ Cou23 , Corollary 4.3]), and for fixed U the bound µ max ( L m,g ( U )) ≤ m p U ( g ) + o ( m ) follows from a theorem of Zhang [ Zha95 , Corollary (5.7)(2)]; see Remark 25.18 . Related work and open questions are discussed in Section 25.7 . Comparison with Theorem 14.1 . The upper bound in (b) is proved by transference (Proposition 25.4 ) and yields only the existence of an integral form, whereas the forms of Theorem 14.1 are computed. For U as in Theorem 14.1 , at the end of an execution of Approx , with the chain W that is returned, the majorized form on L ν ( U ), for a shape ν ̸ = 0 ) with a δ = 0 and at most D columns, has bound at most exp ( 2 p W ( ν ) + A ∗ f ( ν ) + c ( ν 1 ) (Definition 16.5 , Step 3 of the proof of Theorem 17.16 ), and the operator norm of its integral form is at most rk L ν ( U ) times the bound of the majorized form (Lemma 17.2(a) ). Here p W ≤ p U , and the term A ∗ f ( ν ) is linear in ν , whereas the upper bound in (b) holds for all shapes and contains no term that is linear in ν besides 2 p U ( ν ). The proof of Theorem 25.1 does not use Theorem 14.1 , and Sections 16 to 24 do not use Theorem 25.1 . Informal outline of the proof. Let y ̸ = 0 be a vector of a saturated rank-one submodule Y of L ν ( U ). A suitable power y ⊗ j is mapped to a flag vector by an equivariant map of norm at most d ( ν ) ( j − 1) / 2 that agrees at y ⊗ j with an elementary natural map (Definition 20.4 ), which maps T ν ( U ) ⊗ j into T λ ( U ) for a shape λ . This yields deg Y ≤ p U ( ν ) + 1 2 ln d ( ν ) (Proposition 25.15 ). For a saturated submodule Y one of the maps of the weak Weyl filtration of V ⊗ j (Corollary 25.6 ) maps a subquotient of Y ⊗ j , of slope at least j µ ( Y ), ν injectively into a Weyl module L λ ( U ) with λ ≤ j ν . Minkowski’s first theorem for L λ ( U ) and the bound for rank-one submodules yield a bound for µ ( Y ), as j tends to infinity. The last inequality of Theorem 25.1(b) follows from the bound for rank-one submodules by transference (Proposition 25.4 ). The proof of the bound for rank-one submodules uses invariants that do not vanish at semistable points (Remark 25.19 ) and an analogue of the instability flag of Kempf; the passage from rank-one submodules to slopes combines Minkowski’s first theorem with tensor powers.

parent proof:

Proof of Theorem 25.1 . Step 1 of (a) : saturated submodules of the tensor powers. The first inequality is Lemma 15.11(b) . Let Y ̸ = 0 be a saturated submodule of L ν ( U ), let j ≥ 1, and let ( λ ( α ) , R α , π α ) be the weak Weyl filtration of Corollary 25.6 . The lattice Y ⊗ j , of slope j µ ( Y ) by (Tensor products) of Lemma 10.5 , is a saturated submodule of B = L ν ( U ) ⊗ j . Here B = T ν ( U ) ⊗ j ∩ V ν ( E ) ⊗ j , as in ( 20.3 ), because L ν ( U ) is a direct summand of T ν ( U ). Let Y α = Y ⊗ j ∩ B ≤ α . By ( 20.3 ) the map R α maps Y α to L λ ( α ) ( U ), with kernel Y ′ By (Additivity) of α = Y ⊗ j ∩ B <α , the preceding module of the chain of the Y α . Lemma 10.5 some quotient Y α /Y ′ α ̸ = 0 has slope at least j µ ( Y ). Step 2 of (a) : the bound. Let λ = λ ( α ) for such an α , and let N = [ E : Q ]. By (Images) and (Index) of Lemma 10.5 and by Corollary 25.6 for the first inequality, and by Fact 25.16 , Proposition 25.15 and rk L λ ≤ d ( λ ) for the second, 1 j µ ( Y ) − 1 2 ( j − 1) ln d ( ν ) ≤ µ max ( L λ ( U )) ≤ p U ( λ ) + ln d ( λ ) + 2 N ln | ∆ E | . As λ ≤ j ν , we have p U ( λ ) ≤ j p U ( ν ) (Lemma 16.2 ) and ln d ( λ ) ≤ δ 2 ln ( jν 1 + δ ), by (Dimension) of Fact 20.2 . Dividing by j and letting j tend to infinity, we obtain µ ( Y ) ≤ p U ( ν ) + 1 2 ln d ( ν ), which proves the second inequality.

### Retired 25.12

parent statement: Definition 25.12. Definition 25.12 ( SL -semistable vectors) . A vector of a finite-dimensional rational repre- sentation of GL ( U C ) is SL -semistable if 0 does not lie in the Euclidean closure of its orbit under the special linear group of U C . The optimal weighted flag ξ maximizes w ( y, ρ ) / ∥ ρ ∥ among the weighted flags ρ with ∥ ρ ∥ > 0; if y is not SL -semistable, then ξ is, up to a translation and a dilation of the numbers x k , the instability flag of Kempf (see [ Che09 , Section 6] for products of general linear groups acting on tensor products). Lemma 25.11 and its proof are analogues of [ Che09 , Proposition 6.7], and the passage to a semistable vector in the proof of Proposition 25.14(b) may be compared with [ Che09 , Proposition 6.8]; these arguments go back to Kempf, Rousseau, Ramanan and Ramanathan, and Totaro (see [ Che09 , Section 6]).

(The source gives the argument in surrounding text.)

former consumers: 25.15

## Inherited changes from accepted ancestors (not re-proved here; open to integrity-dependencies)

none

## Mandatory obligation IDs

integrity-dependencies

proof-25_15

proof-25_1

retire-25_12

target-25_1
