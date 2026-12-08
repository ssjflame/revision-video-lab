# Sample quality record

## Confirmed scope

On x > 0, define delta f = x f'. For real constant c, the power rule gives
delta(x^c)=c x^c. Multiplication by x changes x^c into x^(c+1), so applying delta
to that entire input gives (c+1)x^(c+1). Delta is not the scalar c on arbitrary
functions. The lesson explicitly calls it an instruction rather than a number.

The example and quiz follow by setting c=2 and c=3 respectively.

## Independent sources checked

1. Howard E. Haber, UCSC Physics 116A, *The Euler-Cauchy differential equation*,
   equation showing x d|x|^p/dx = p|x|^p, and Appendix B on operators:
   https://scipp-legacy.pbsci.ucsc.edu/~haber/ph116A/Cauchy-Euler-DEr.pdf
2. Vladimir Dobrushkin, Brown University, *Euler Equations*, section on the
   Euler operator and powers on the positive semi-axis:
   https://www.cfm.brown.edu/people/dobrush/am33/Mathematica/ch4/CEuler.html

The exact explanatory sequence and humour are original. The extra-x rule is
derived directly from the power law and the displayed derivative identity;
it is not asserted solely because two models agree.

## Checks

* Symbolic derivative validation: `python scripts/check_math.py`.
* Render must finish successfully; inspect representative frames of all sections.
* Verify duration is between 60 and 90 seconds, with both audio and video streams.
* Watch for clipping, legibility, accidentally misleading equation transitions,
  and the quiz answer appearing before thinking time.
* Subtitle timing is approximate and needs a final voice-alignment pass later.

## Not yet demonstrated

Natural voice quality, full-course coverage, automatic prerequisite diagnosis,
reliable autonomous source checking, and cheap per-scene rebuilds are future work.
This sample tests the basic Manim production and revision workflow only.
