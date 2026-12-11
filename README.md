# Conjecture 199 (Written on the Wall II) for split graphs with κ = 12, 13, 14

Computer-assisted proof that every split graph G with tree(G) ≤ κ(G) + 2 and κ(G) ∈ {12, 13, 14} has a Hamiltonian path.
Here tree(G) is the order of a largest induced tree and κ(G) is the vertex connectivity.
This settles three new cases of Open Problem 2 of D. Torcivia's *Conjecture 199* (split graphs with κ ≥ 12; κ ≤ 11 was done there).

- `paper/w199split.pdf` / `.tex`: the full proof (20 pages).
- `scripts/`: the computations (Python 3, numpy, scipy ≥ 1.9 with HiGHS).

## Reproducing

```
cd scripts
python3 region.py          # the (k,m) region: 69 / 82 / 99 pairs for κ = 12 / 13 / 14
python3 ep2.py 12 zend     # Step-1 LP family (also 13, 14); prints the feasible survivors
python3 ep2.py 12 A        # sub-case A LP family
python3 zr.py 12           # sub-case B LP family
python3 cert.py 12 zend    # exact rational Farkas certificate for every infeasible instance (modes zend, A, B)
python3 allkill.py 12      # matches every feasible survivor to the theorem in the paper that eliminates it
```

Expected certificate counts (all certified, none failed):

| κ | zend | LP-A | zr (B) |
|---|---|---|---|
| 12 | 3073 | 2476 | 3661 |
| 13 | 4381 | 3602 | 5143 |
| 14 | 6509 | 5459 | 7507 |

`allkill.py` prints `UNKILLED: []` for κ = 12, 13, 14.

## Status

Not yet peer reviewed. Comments and independent checks are welcome, especially of Theorems 27, 32 and 33 and of the q = 2 case of Corollary 30.1, where the numerical margins are smallest.

## Credits

Pin-Chen Ye (National Taiwan University). Developed with the assistance of Claude (Anthropic). The structural argument relies on the framework of D. Torcivia, github.com/davidtorcivia/conjecture-199.
