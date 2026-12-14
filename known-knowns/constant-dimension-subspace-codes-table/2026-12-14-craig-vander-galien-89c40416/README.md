# A_8(7,4;3)

## What

A_8(7,4;3) >= 16817340 via the generators encoded by color8.json, giving 16817340 distinct three-spaces of minimum subspace distance 4, above the earlier 16816150 and the archived 16814136 and below the upper bound 17076801.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package directory using Python 3.10 or later. Expect `PASS` on the last line. A local check took 0.33 seconds. See [matrix and rebuild instructions](RUN_IT_YOURSELF.md) and [the full pair argument](panel/reproduce.md).

## Compared to

The [Bayreuth capture of 2025-09-08](https://web.archive.org/web/20250908082404id_/http://subspacecodes.uni-bayreuth.de/table/8/7/4/3/) gives 16,814,136 to 17,076,801 for A_8(7,4;3). Retrieved 2026-12-14T06:24:10Z after the live server timed out. The gain over that lower bound is 3,204. The earlier [version 1.3 witness](https://doi.org/10.5281/zenodo.25167942) has 16,816,150 planes. The new assignment adds 1,190 to that count.

## Not claimed

The unrestricted maximum remains open in the sources checked. The dual gives the same bound. Some journal tables were accessible only through abstracts or previews. No absolute priority, table adoption or maintainer acceptance is claimed.

## Credits

[Craig Vander Galien](https://github.com/CraigVG). [Heinlein, Kiermaier, Kurz and Wassermann](https://arxiv.org/abs/1601.02864) maintain the tables. [Kurz](https://arxiv.org/abs/2112.11766) surveys the comparison bounds. The core and extension geometry come from [Honold and Kiermaier, §§5–6](https://arxiv.org/abs/1504.06688).

Craig Vander Galien directed the work and takes responsibility. OpenAI Codex generated the constructions and verification code. Google Gemini reconstructed the proofs with its own code. These model checks were internal. The three kit reports are internal Codex checks.

Source code under AGPL-3.0 and original data and text under CC BY 4.0. See the [project licensing terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md).
