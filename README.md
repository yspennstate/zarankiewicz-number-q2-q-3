# The Zarankiewicz number z(q^2+q-3)

Zenodo: [doi:10.5281/zenodo.24512604](https://doi.org/10.5281/zenodo.24512604) (all versions).

Let z(n) be the largest number of edges in a bipartite graph with n vertices in each part and no cycle of length four.
Dybizbański, Dzido and Radziszowski showed that z(q^2+q-3) >= q^3+2q^2-6q+2 for every prime power q and conjectured
that equality holds. The paper proves z(q^2+q-3) <= q^3+2q^2-6q+2 for every integer q >= 2, so equality holds whenever
a projective plane of order q exists. For q = 6 the bound reads z(39) <= 254.

- `main.tex`, [`main.pdf`](main.pdf): the paper.
- `checks/check_displays.py`, `checks/ddr5_arith.py`: exact integer checks of the arithmetic in the proof
  (Python 3, standard library only; run `python checks/check_displays.py` and `python checks/ddr5_arith.py`).
