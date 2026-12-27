# Classification with two allowed pin colors

This result concerns the restricted problem in [Coquille, §§2–3](https://arxiv.org/pdf/1411.3265), including the Ising case. For any integer $q\ge2$, allow exterior values $0,1,2$ only, where zero is free. For the two-state model we use the same Potts normalization throughout. The finite volumes may be any deterministic exhaustion.

Consider the family of **all mixtures** of the pure phases $P^1,P^2$ and the ordinary rigid Dobrushin states with these two colors, at all integer heights perpendicular to any of the three coordinate axes. Write $P^{ab}_{i,t}$ for the state with reference color $a$ on $x_i\ge t$ and $b$ below, $a\ne b$. The definition uses [the standard state](README.md) with translation and coordinate permutation. The theorem concerns this family and makes no classification claim about other Gibbs states or components using further colors.

**Theorem.** For sufficiently large finite $\beta$ depending only on $q$, such a mixture is attainable by deterministic boundary values $0,1,2$ if and only if all its positive-mass interfaces use **one coordinate axis and one orientation**. Their height law and the two pure masses are arbitrary. This includes a law with only pure phases.

Even at a common height, no amount of pure-phase admixture permits opposite orientations to coexist. With three pin colors and $q\ge3$, [the uniform construction](uniform.md) permits all height and orientation weights on a fixed axis.

## 1. An inequality stable under local reweightings

In a finite model multiply the weight by
$$
 \exp\left(\sum_x\sum_{c\in\{1,2\}} h_{x,c}\mathbf1_{\sigma_x=c}\right),
 \qquad h_{x,c}\ge0,
$$
where $x$ ranges over sites and $c$ over the two colors. Under every such reweighting, indicators of **color 1** at any two sites have nonnegative covariance.

Indeed, use two extra vertices with colors fixed to 1 and 2. Add the field strengths to the couplings to the corresponding vertices, also representing the boundary interactions in this way. Omit zero couplings. The edge expansion is the random-cluster law with these possibly unequal edge probabilities, conditioned on the two added vertices being disconnected. Their two clusters have the prescribed colors, and other clusters are colored independently and uniformly. Given the edges, the conditional mean of a color-1 indicator is
$$
 \frac1q+(1-\tfrac1q)\mathbf1_{x\leftrightarrow 1}
           -\tfrac1q\mathbf1_{x\leftrightarrow 2},
$$
where the numbers in connectivity events denote the added vertices. This is increasing in the first cluster and decreasing in the second. Its covariance with another such mean is nonnegative by [van den Berg, Häggström and Kahn, Theorem 2.1, (11)–(12)](https://arxiv.org/pdf/math/0408176#page=9). The conditional covariance is nonnegative too, since two unfixed sites either receive independent colors or the same color. This gives the claim.

The inequality survives every deterministic weak limit at fixed finite field support, by continuity of the positive reweighting. In particular any two finite averages of color-1 indicators have nonnegative covariance after every such tilt. The same inequality holds after setting any fixed finite list of ordinary bond strengths to zero. This also follows by applying the finite-model argument to the modified graph and then passing to the limit by the finite positive reweighting. The fields and bond changes are tests of a proposed limit and do not enter the construction of its boundary conditions.

## 2. Reading reference profiles on long lines

Here are the low-temperature facts used in the test. They follow from [the covering and comparison estimates](comparison.md#3-covering-the-deviations-from-the-two-reference-colors) for standard boxes, with the same proofs for $q=2$. Those estimates use the cluster weight $q$ and the two separated colors. The use of a third color in the original construction was in the selection of opposite phases.

Fix $\epsilon=1/20$. Within every listed component the probability that a spin differs from its reference color is at most $\epsilon$, uniformly in the site, for sufficiently large $\beta$. Moreover two one-site indicators within a component have covariance tending to zero uniformly as the sites separate. To see the first assertion, sum the covering boxes meeting the site, at most $C^s$ possibilities of size parameter $s$ with joint-record exponent as large as desired. Absolute wall heights impose a further restriction on the relative records. For the second assertion take independent copies of the spin law and swap the disagreement component of the first site unless it reaches the second site or the boundary of a cube around the first of radius half their distance. On the good event the swap preserves the product weight and leaves the second site untouched. The usual disagreement-chain bound therefore bounds the covariance by a quantity tending to zero with distance. Apply this first to finite boxes and let their sizes tend to infinity for each pair of sites. The bounds in the limit depend only on the distance. For a pure box the same proofs use only droplets. A site disconnected from the prescribed color boundary in the edge configuration has a separating closed cut, and a minimal such cut is square-connected and covers the site by its coordinate box, with the same exponential counting bound.

The states are invariant under translations tangent to the reference plane, by the same comparison of two standard boxes translated horizontally by a fixed vector. In either direction normal to the plane the one-site laws converge to the corresponding pure law. For the latter compare in a cube about the site of radius half its distance from the plane with a box of the matching pure color. The reference assignments coincide there and the same chain estimate applies.

For a coordinate direction $d$, site $x$ and color $c=1,2$ take
$$
 A^c_M(x)= M^{-1}\sum_{l=1}^M\mathbf1_{\sigma_{x+l e_d}=c}.
$$
Within any component these averages converge in mean square to deterministic numbers $A^c(x)$ by the preceding covariance bound and convergence of the means. Along a tangent line they give the actual one-site means. Along the positive normal they give the upper pure means. For the pure states they give the corresponding constant means. For a mixture the limiting vector of any finite list of averages thus has the law of the corresponding vector indexed by a random component. This holds also after tilting by the exponential of any fixed nonnegative linear combination of the averages. Indeed the averages are bounded, so expectations of continuous functions of the finite vector converge under each component and then under the countable mixture. By §1, under every such tilt of the limiting vector the covariance of any two of its color-1 coordinates is nonnegative.

## 3. Exposing an incompatible pair

Suppose two positive-mass interfaces $\alpha,\gamma$ use different axes, or the same axis with opposite orientations and distinct heights. Choose $d$ different from both normals. For $\alpha=(i,t,a,b)$ define the score
$$
 F_\alpha=A^a(t e_i)+A^b((t-1)e_i)
$$
and similarly for $\gamma$. A score is at least $2-2\epsilon$ on its own component and at most $1+\epsilon$ on every other component. Indeed the two reference colors can both match only at the specified oriented step on that axis. For a component normal to $d$ the two effective colors in these tests are constant, by §2. On the **other member of the pair** each score is also at least $1-\epsilon$, since that member has the same reference color at the two probes.

Choose $c>0$ making $cF_\alpha+F_\gamma$ equal on the two selected components. Explicitly
$$
 c=\frac{F_\gamma(\gamma)-F_\gamma(\alpha)}
          {F_\alpha(\alpha)-F_\alpha(\gamma)}.
$$
Both differences lie in $[1-3\epsilon,1+\epsilon]$. The common value exceeds that on any other component by at least $c(1-3\epsilon)-2\epsilon>0$. Tilting by $\exp(K(cF_\alpha+F_\gamma))$ and sending $K$ to infinity therefore leaves just the selected pair, each with strictly positive conditional probability. The nonnegative covariance conclusion still holds.

Now choose a site where $\alpha$ prescribes 1 and $\gamma$ prescribes 2, and a second site where these prescriptions are reversed. For distinct axes both choices are possible by assigning the two coordinates separately. For opposite orientations on the same axis take one site above both steps and one below both. The corresponding limiting color-1 averages are each at least $1-\epsilon$ when prescribed 1 and at most $\epsilon$ when prescribed 2. Their covariance under the selected pair is strictly negative. This contradiction rules out every incompatible pair.

Thus all interfaces share a single axis. If both orientations occur, every height in one orientation must coincide with every height in the other, leaving just one height.

## 4. Opposite orientations even at a common height

Write $p_{12},p_{21}>0$ for the two orientation masses and $p_{11},p_{22}$ for the pure masses of colors 1 and 2. Use a finite square of $n$ bonds across the common reference plane. Delete these bonds by multiplying the law by
$$
 D_n=\exp\left(-\beta\sum_{xy\ \mathrm{in\ the\ square}}\mathbf1_{\sigma_x=\sigma_y}\right)
$$
and renormalizing. For this fixed square average color-1 indicators along lines parallel to the plane above and below it. Under each individual tilted component the limits of these averages are unchanged, since the density is bounded for fixed $n$. Sending the heights of the test lines to the two respective infinities then gives two values $u=P^1(\sigma_0=1)>v=P^2(\sigma_0=1)$ according to the ordered pair of colors.

Let $d_{ab}=\mathbb E_{P^{ab}}D_n$, where $P^{aa}=P^a$. The updated masses are proportional to $p_{ab}d_{ab}$. The covariance of the two limiting coordinates is $(u-v)^2$ times the determinant of their normalized two-by-two mass table. Hence §1 requires
$$
             p_{11}p_{22} d_{11}d_{22}\ge
             p_{12}p_{21} d_{12}d_{21}.                 \tag{B1}
$$

In a pure phase $d_{aa}\le \xi^n$ with $\xi=q/(e^\beta-1+q)$. Indeed in the edge expansion this expectation is exactly the probability that all the chosen bonds are closed. Conditional on the spins, a bond with equal colors is closed with probability $e^{-\beta}$ and an unequal one is always closed, independently. The uniform closed-edge estimate of [chambers §1](chambers.md#1-free-chambers-with-separated-observation-windows) applies with monochrome boundary and passes to the limit for each square.

In either interface state the expected number of equal spin pairs on the chosen bonds is at most $2\epsilon n$ by the reference-color estimate of §2. Jensen's inequality gives $d_{12},d_{21}\ge\exp(-2\epsilon\beta n)$. For sufficiently large $\beta$ we have $\xi\exp(2\epsilon\beta)<1$. Dividing (B1) by $d_{12}d_{21}$ and growing the square contradicts $p_{12}p_{21}>0$. The finite bond test is important here. Nonnegative covariance without it would only give the weaker necessary inequality $p_{11}p_{22}\ge p_{12}p_{21}$.

## 5. Sufficiency with two pin colors

Use [selector §§1–2](selector.md#1-the-outputs) with binary labels in place of its general tuple construction. For $q>2$ the labels of each row are restricted to colors 1 and 2 by many pins of both colors. The copy constraints transmit this restriction. Unary scores still use only pins of these colors. The equality rewards may be taken to be arbitrarily large integer multiples of $J$ as in selector §2. No general color tests are needed.

For a single orientation first take finitely many heights and permute the colors so 1 is the upper color. Order the output labels from bottom half-space through the successive sheets to the upper half-space. Code color 1 by 1, color 2 by 0. Enforce a nondecreasing binary string by the scores on consecutive bits
$$
 -H x(1-y)=\tfrac H2\mathbf1_{x=y}-\tfrac H2 x+\tfrac H2 y-\tfrac H2,
 \qquad H\to\infty.
$$
These are nonnegative equality rewards and unary scores modulo constants. On the remaining strings, consisting of a suffix of ones, arbitrary positive relative weights can be obtained by unary scores. Namely the log ratio on extending the suffix one place to the left is precisely the score of the new bit. Approximate zero weights by positive ones to remove any unwanted steps.

For each finite height interval and fixed opening, apply this construction to the probabilities proportional to $\lambda_x/Z_R(x)$ in [the mixture proof](mixtures.md), with zero mass on unused suffixes. The opening reweights these to the desired law. The analytic comparison in [the uniform proof](uniform.md) uses only the two prescribed phase colors and the fact that $\beta$ is sufficiently large at fixed $q$. Its square decomposition, rank argument and bounds also hold at $q=2$. The same truncation and exhaustion as there now give any height distribution on the chosen axis with that orientation, including arbitrary masses of the two pure phases. This proves sufficiency.
