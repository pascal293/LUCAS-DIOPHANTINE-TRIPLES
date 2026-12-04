# Diophantine triples with values in generalized Lucas sequences

Companion code for the manuscript **"Diophantine Triples with Values in Generalized Lucas Sequences"** by Prudence Djagba (Michigan State University), Pascal Kande Pandi (AIMS Ghana) and Aklilu Zeleke (Michigan State University). The manuscript is in preparation, and a reference will be added here when it is available. It studies Diophantine triples `{a,b,c}`, `1 <= a < b < c`, with

    ab+1 = L_x(s),  ac+1 = L_y(s),  bc+1 = L_z(s),   2 <= x < y < z,

where `L_0 = 2`, `L_1 = 1`, `L_{n+2} = L_{n+1} + s L_n`.

All programs are in the repository root. They need Python 3 (`mpmath` for `small_a.py`, `sympy` for `symbolic_small_z.py`). Everything except `small_a.py` uses exact integer arithmetic; `small_a.py` uses interval arithmetic (`mpmath.iv`, 60 digits).

| Script | What it does | Example |
|---|---|---|
| `lucas_triples_search.py` | `brute`: exhaustive search of triples for `1<=s<=S_MAX`, indices `z<=N`. `prim`: search restricted to the indices `z` at which `L_z-1` has no primitive prime divisor (necessary for the largest index of a triple), `3<=s<=S_MAX`. | `python3 lucas_triples_search.py brute 150 200` and `python3 lucas_triples_search.py prim 300 3 200` |
| `gcd_pairs.py` | Pairs `(y,z)`, `3<=y<z<=Z`, with `gcd(L_y-1, L_z-1)^2 > L_z-1` (necessary since `c` divides the gcd and `c^2 > L_z-1`). | `python3 gcd_pairs.py 5 150` |
| `symbolic_small_z.py` | Exclusion of triples with small largest index `z` for all `s>=3` at once, by resultants in `s`. | `python3 symbolic_small_z.py 9` |
| `small_a.py` | Fixed smallest element: no triple with `A0<=a<=A1` for a given `s` (interval arithmetic). | `python3 small_a.py 5 2 100000` |

`results/fixed_a_s{3,4,5}.txt` are the outputs of `small_a.py` for `a` in `[2,100000]`.

## Which program supports which statement

| Statement of the manuscript | Program | Range checked |
|---|---|---|
| No triple other than those listed, for `1<=s<=200` | `lucas_triples_search.py brute` | indices `z<=150` |
| Same, using the primitive-divisor criterion | `lucas_triples_search.py prim` | `3<=s<=200`, indices up to 300 or more |
| Admissible index pairs `(y,z)` | `gcd_pairs.py` | `z<=150` |
| No triple with largest index `z<=9`, for all `s>=3` | `symbolic_small_z.py` | `z<=9` |
| No triple with `2<=a<=100000` | `small_a.py` | `s` in `{3,4,5}` |

Each row is a finite computation. The repository does not contain the tables of the manuscript, only the programs that produce them.

## Quick checks

    python3 lucas_triples_search.py brute 40 10   # s=1: (1,2,3); s=2: 615 triples, all powers of two; s=5: (1,10,15)
    python3 gcd_pairs.py 5 40                     # (3,5), (4,7), (7,13), (13,19)

These were run before publishing the repository and gave the outputs above.

## Scope

The computations are finite checks and support, but do not prove, statements beyond their stated range. Each program has a single implementation; no second, independent implementation has been written.

## License

The code is released under the MIT License; see the `LICENSE` file.
