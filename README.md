Platform: make.fun
Competition: 0/1 Knapsack Blitz: Fastest Solver Wins
Link: https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

Exact solver picking per case: all-fit sum, meet-in-the-middle (n<=30), capacity DP or value DP (cheaper dimension), per-weight top-k compression. Reads /input/<id>.in writes /output/<id>.out (stdin fallback). Brute-force verified on 60 random small cases; perf local: 20x(n100,W650) 0.21s, n20000/W60 0.10s, n150/W8000 0.25s, MITM30 0.10s.
