# Research notes for PC-13170

## Sources and scope

The [catalogue](https://openrsi.foundation/openrsi-physics/#commons/p/PC-13170) specifies expert review without a checking program. Searches by task number and by reversed Dobrushin mixture found no prior submission under this task number. The question concerns the equally weighted mixture of the two reflected color assignments in the low-temperature three-dimensional ferromagnetic Potts model. [Coquille, §3 and in particular the discussion following the two-color obstruction](https://arxiv.org/pdf/1411.3265#page=13), motivates the use of a third boundary color.

We checked the standard geometry against [Gielis and Grimmett, introduction and §3](https://arxiv.org/pdf/math/0109103) and consulted [Chen and Lubetzky, §2](https://arxiv.org/pdf/2306.12560#page=8) for the interface methods. These sources motivate the use of a connected closed-edge surface, relative wall heights, and estimates on groups of walls. The argument here includes its own derivation for the modified geometry. In particular it does not assume in advance that the mixed-boundary finite systems have a unique local limit.

The target law is the standard centered-cube Dobrushin state, also obtained in the high-cylinder limit of the original rigidity paper. The approximating volumes for the mixture can have other shapes as allowed in the question. The estimates on the target boxes and the lack of a claim for arbitrary aspect ratios are stated in the [theorem](README.md). Only sufficiently low positive temperature at each fixed $q\ge3$ is covered.

## Development on 26 December 2026

1. The main obstacle to using the third color is enforcing opposite phases without imposing a fixed orientation. An even cycle of preferred pairs gives two alternating optima. The chambers realize the preference and comparison weights by ordinary spins and three-edge contacts. A collaborating agent developed the chamber geometry and its finite-window convergence proof.
2. Coupling to a central box by noisy pins all along its boundary poses a stability problem. Instead prepare two disjoint half-space phases, then restore a finite square of sites in the gap before taking the opening size to infinity. Alternating the last omitted level at the outer rim pins the height without distinguishing the two orientations.
3. For the contact comparison, decompose all closed edges by square adjacency. Additivity of the number of free components follows by restricting binary gradients. Use the connected-list expansion for finite closed droplets to obtain a local correction. A positive marking of this correction lets relative wall records be erased with all surrounding shifts tracked.
4. The finite cap estimate needs more than a bound on the chance of reaching it under an uncapped law. A change of measure might increase the weight of the rare surfaces. The height-variation bound controls the number of columns near the cap in terms of large records, and the product expansion sums over the remaining small records there. This is the reason for the aspect-ratio qualification.
5. The final comparison uses disagreement components under two independent spin samples, avoiding any ordering assumption on the colors. The deterministic order of choices then gives genuinely nested finite volumes even though the distant chambers and bridges move.

## Review

The checks covered the two perfect matchings, the separated-window coupling, the free half-space interpretation of the gap, the parity of the rim, the rank decomposition, the cluster expansion, the collar construction, injective wall erasure, the cap comparison and the last spin swap. In particular the outside height of each record must be restored in the inverse map, and absolute heights enter the three-dimensional chain count. A second reading checked the main surface, wall and cap estimates. The chamber argument was read separately. After clarifying the convention for clusters meeting several tested sites and the fixed index set for the compensation terms, a final pass covered the question, all four proof files and the order of limits. No unresolved issue was found within the stated geometry. This is internal verification, with independent expert review still needed.

## Additional checks, 26 December 2026

We also enumerated all 64 choices on the six chambers from the preferred pairs. In order of zero through three matching bridges between neighboring chambers, the counts were 2, 30, 30, 2. The two maximizers were exactly the color lists in the construction. To reproduce, choose one of the two allowed colors independently at each vertex of the cycle and count equal nearest colors, including across its closing edge. Directly summing the three edge factors over both internal colors reproduced the bridge formula for every endpoint pair at integer q from 3 to 7 and v from 1 to 4. The matrix identity in the proof covers all permitted parameters.

A final reading checked the source question, both halves of the free versus wired comparison, the projected boundary and mandatory closures, the rank and translation invariance used in wall erasure, the cap tilt and the last disagreement involution. This confirmed the stated scope for the target Dobrushin states and the use of nonrectangular deterministic approximating volumes. No further finding.
