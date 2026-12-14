context: fresh native Codex subagent, internal criterion review

confirmed_scope: A_7(7,4;3) >= 5786115 via the generators encoded by color7.json, giving 5786115 distinct three-spaces of minimum subspace distance 4, above the earlier 5785333 and the archived 5784051 and below the upper bound 5902051.

# Criterion review for A_7(7,4;3)

**Full success for this cell.** The field order 7 is an allowed prime power, the ambient dimension is 7, and 4 < 2 × 3. Neither binary exclusion applies. This is outside the four p1 cells and supplies no p2 upper-bound certificate. Duality gives the same comparison at dimension 4. No statistical null test applies to an explicit packing.

## Witness and coverage

I ran the supplied check and wrote a separate calculation using residues modulo 7. I checked the quartic field, the trace kernel, each determinant identity and all 400 right-point choices. The [Honold–Kiermaier construction](https://arxiv.org/pdf/1504.06688#page=17) here keeps 4,941,601 graphs after deleting q³(q⁴ − 1). At every right point it uses 350 fixed rows and one selected row with all q − 1 nonzero scales. This gives 842,400 further planes. The 2,114 final triples bring the total to 5,786,115.

Each index specifies a 3 × 7 matrix. Graphs have identity left block. For a row with right point r, subtract multiples of (0,r) to clear its pivot in the two lifted rows of the reduced left basis. The final triples use a normalized left point and a reduced right line. These reduced forms have rank three. Their left projection ranks are respectively 3, 2 and 1.

A forbidden intersection contains a two-space. Its left projection has one of three ranks.

* **Rank 2.** Each restriction to a left line determines a unique binomial because its determinant is nonzero. A complement to r in a rank-two plane gives right values proportional to (x + t, y + s). It comes from replacing u with u + sa − tb in the defining determinant, so the extended binomial has a kernel point outside the trace space. Hence the corresponding graph was deleted. My calculation found 19,551 distinct keys consisting of the reduced left line and the slope (y + s)/(x + t), across every row, option and translation. The first right value then determines the common scale, hence the normalized r and the scalar. No complement repeats.
* **Rank 1.** A shared two-space must contain a right point r. Divide by r and work modulo the base field. At each left point I compared the resulting projective image directions for all core rows and the single applicable option. Distinct nonzero scales give distinct cosets. For the final triples I checked all 16,912 left-point/right-point flags, with no repetition and no collision of their quotient directions with the selected rows. The zero coset cannot occur in those rows.
* **Rank 0.** Only a final triple can contain a right line. All those lines are distinct.

Thus every distinct pair has stacked rank 5 or 6. The zero graph and a final triple meet in a point, so distance 4 occurs. The check covers all 16,739,560,503,555 pairs by rank cases and point incidences. It does not run a separate elimination on every expanded pair. No sampling is involved.

## Comparison on 2026-12-14

After the reported live timeout I checked the hash and bounds in the [Bayreuth capture of 2025-07-18](https://web.archive.org/web/20250718035424id_/http://subspacecodes.uni-bayreuth.de/table/7/7/4/3/). [Kurz, equation (7.2)](https://arxiv.org/pdf/2112.11766#page=82) gives q⁸ + q⁵ + q⁴ + q² − q = 5,784,051. [Vander Galien’s earlier witness](https://github.com/elder-plinius/V3R1T4S/pull/1452) raises the comparator to 5,785,333. The gain is 782.

I checked the lower-bound summaries in [Li and Fu, Table I](https://arxiv.org/pdf/2502.12518#page=35) and [Table 1](https://arxiv.org/pdf/2507.07842#page=21), [Wang et al., Table 11](https://arxiv.org/pdf/2508.01258#page=22) and [Table 1](https://arxiv.org/pdf/2508.03196#page=19), [Xu and Li](https://arxiv.org/pdf/2510.27071#page=1), and [Fu et al., Table 1](https://arxiv.org/pdf/2609.24239#page=46). Their improvements concern larger ambient dimensions. I found no matching or stronger lower bound for this cell or its dual in the papers checked. An earlier construction attaining the same size would defeat strict improvement. This review makes no priority claim beyond those comparisons.

pass: true
