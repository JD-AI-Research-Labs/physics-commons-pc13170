# Reversing a rigid Potts interface with deterministic boundary conditions

Proposed solution of [Physics Commons PC-13170](https://openrsi.foundation/openrsi-physics/#commons/p/PC-13170) for the standard Dobrushin states.

**Answer.** Yes. At sufficiently low positive temperature, three prescribed colors and free boundary sites suffice. A deterministic exhaustion can produce exactly the equally weighted mixture of the two opposite interface states.

## Joint law of colors and height

[Bo Chen, issue 9443](https://github.com/OpenRSI-Foundation/physics-commons/issues/9443) also answers the original question and gives arbitrary mixtures on a fixed plane. Our [extension](mixtures.md) allows a different location for that plane in each component. For every $q\ge3$ and all sufficiently large finite $\beta$ depending only on $q$, any joint mixture of the pure phases and the horizontally oriented Dobrushin states at **all integer heights** is attainable. The heights need no tail bound. This uses increasing deterministic volumes of unrestricted shape, free sites and pins from a palette containing the component colors and at least three colors.

Read [the joint construction](mixtures.md), [the selection of colors](selector.md) and [the comparison at a chosen height](heights.md) for a finite height interval. The [uniform estimate](uniform.md) then gives one temperature threshold for every interval and removes finite support by approximation. The original single-plane proof below supplies the local estimates used throughout.

**Choosing the coordinate axis too.** For $q\ge3$ at one sufficiently low positive temperature depending only on $q$, any joint mixture of pure phases and interfaces with arbitrary ordered colors, **all three coordinate axes** and arbitrary integer heights is attainable. No tail or support condition is needed. The [finite construction](axes.md) describes the geometry and the [uniform estimate for three axes](joint.md) proves the stated temperature threshold and the passage to general probability laws.

**Two pin colors.** [The classification](bicolor.md) applies also to $q=2$. Restrict the boundary palette to colors 1 and 2 and free sites. Among mixtures of their pure phases and the Dobrushin states in these colors on the three coordinate axes, a mixture is attainable at sufficiently low temperature exactly when all positive-weight interfaces have the same normal axis and orientation. Their heights and the pure weights are arbitrary. This statement concerns this specified family of states.

## Statement and scope of the original result

Use the zero-field nearest-neighbor $q$-state Potts model on $\mathbb Z^3$ with edge weight $\exp(\beta\mathbf1_{\{\sigma_i=\sigma_j\}})$. A free exterior site contributes no interaction. For the standard Dobrushin condition use color 1 on $z\ge0$ and color 2 on $z<0$. Let $P^{12}$ be a local limit along centered cubes with this condition, and $P^{21}$ its image under the exchange of colors 1 and 2.

**Theorem.** For every integer $q\ge3$ and all sufficiently large finite $\beta$ the law
$$
 \tfrac12 P^{12}+\tfrac12 P^{21}
$$
is a local weak limit of finite-volume laws on increasing finite sets exhausting $\mathbb Z^3$, with deterministic exterior values in $\{0,1,2,3\}$, where 0 is free. The argument also proves that the choice of subsequence for the standard Dobrushin state is immaterial. It gives the same state when height tends to infinity before width as in [Gielis and Grimmett, §3](https://arxiv.org/pdf/math/0109103#page=7). The proof compares cubes, and more generally centered boxes with square horizontal section of radius $L$ and both vertical extents at least $L-2$ and within two of one another. We make no universality claim for arbitrarily flat or off-center target boxes.

[Coquille, §3](https://arxiv.org/pdf/1411.3265#page=10) excludes the mixture with boundary values restricted to the two interface colors and free sites. The construction below uses the third color to select opposite phases before an interface is introduced. All finite-volume bonds have their original strength. The auxiliary regions and contacts are genuine subsets of the simple cubic lattice.

## Proof

1. [Six chambers](chambers.md) prepare two half-spaces, $z\ge1$ and $z\le-2$. In the local limit the colors at infinity of these two systems are either $(1,2)$ or $(2,1)$, with equal probability. Given that pair, the systems have independent pure half-space laws with the facing walls free. The mechanism is an even cycle of six chambers with preferred color pairs. Only two assignments maximize the number of matching neighbors, and opposite chambers then have opposite colors.
2. [The opening and closed edges](surface.md) join the two half-spaces over the square $Q_R=[-R,R]^2$ by adding both missing levels $z=0,-1$ there, and an alternating single level along the outer rim. On expanding the edge weights, one connected set of closed edges contains the reference seam outside the square. All other closed components can be summed out with a convergent expansion.
3. [Walls](walls.md) encode the deviations of this separating component from a flat interface, relative to their surrounding heights. A positive expansion allows entire walls to be erased with exponential control, even when other walls are nested inside them.
4. [Finite caps and local comparison](comparison.md) transfer that bound from cylinders to cubes. Two independent spin samples in the two geometries are then unlikely to have a connected path of disagreements from a fixed window to the boundary of a large common cube. Swapping interior disagreement components proves equality of the limiting local laws.

To conclude, first hold $R$ fixed. The opening is a finite addition to the chamber construction. After summing its new spins, the two phase assignments are reweighted by equal factors, by the global color permutation. The limiting law is therefore the equal mixture of the two modified half-space products. For each orientation separately, that modified product is the large-box limit with the prescribed distant colors and the opening fixed, by the first part of [the closed-edge description](surface.md).

Now increase $R$. Inside $Q_R$ there are no missing sites. The common cube for the comparison with an ordinary Dobrushin box can have radius $\lfloor R/2\rfloor$. The estimates in [the comparison](comparison.md) are uniform in sufficiently large outer boxes. Thus for each fixed window the modified product with orientation $(1,2)$ tends to $P^{12}$, and the other one tends to $P^{21}$. The same comparison between ordinary boxes shows that every standard subsequential limit is identical, without assuming uniqueness in advance.

For an explicit order of choices, at step $j$ require total variation error below $1/j$ in the cube of radius $j$. First choose $R$ large enough for the final comparison and larger than the horizontal extent of the entire preceding finite system. Then choose the bridge count, the pin count, and finally the chamber size sufficiently large, in that order, using [the iterated limits](chambers.md#3-the-resulting-color-weights). Use error budgets adding to less than $1/j$. The new central chambers contain the preceding finite system outside the gap, and the enlarged opening contains all its old gap sites. This gives nested volumes and convergence on every finite set. Every boundary is deterministic. The randomness of the two orientations comes from the spin law.

See the [research notes](log.md) for attribution and checks. This is an analytic proof for expert review. Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the derivation, writing and checks. Original text and results are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python program is under [Apache 2.0](LICENSES/Apache-2.0.txt). Linked works retain their own licenses.
