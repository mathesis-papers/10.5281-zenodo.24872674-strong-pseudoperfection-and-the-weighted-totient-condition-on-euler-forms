# Strong pseudoperfection and the weighted totient condition on Euler forms

Build the note with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice. The bibliography is in `note.tex`. The note is licensed under CC BY 4.0.

The note answers Questions 44 and 45 of McCormack and Zelinsky, arXiv:2312.11661v4, §4, p. 19. The written proof gives bounds of \(5X^{3/4}\) and \(O(X^{3/4}/\log X)\) for both numerators. It also gives the leading constants for the full and odd Euler-form counts and shows that the prime obstruction alone leaves candidates of order \(X^{3/4}/\log X\). The linked Lean declarations give the two limiting relative densities and, separately, the absolute density of the complementary-divisor set.

Run `python3 check.py` to reproduce `checks.txt`. The integer-only calculations enumerate Euler forms through 20,000, count those satisfying the complementary-divisor condition, and check the envelope for the larger set allowed by the prime-power obstruction at every integer cutoff in that range. A direct divisor-subset enumeration checks the orbit calculation through 400. The finite checks do not test the weighted inequality or establish either limit.
