# Deterministic limits with a joint choice of colors and height

[Physics Commons PC-13170](https://openrsi.foundation/openrsi-physics/#commons/p/PC-13170) asks about one equal-weight reversed pair. [Bo Chen's submission #9443](https://github.com/OpenRSI-Foundation/physics-commons/issues/9443), in particular [CONVEX](https://github.com/bochencs/pc13170-potts-3color-reversed-dobrushin-mixture/blob/d6305efbef0fb8021b9ce9970086d711980ce81f/CONVEX.md), already realizes arbitrary convex combinations of all the ordered pairs and pure colors on **one fixed plane**. Here we permit the location of that plane to depend on the outcome too.

Use the zero-field nearest-neighbor Potts model on $\mathbb Z^3$ with edge factor $\exp(\beta\mathbf1_{\sigma=\sigma'})$. For distinct colors $a,b$ let $P^{ab}_t$ denote the vertical translate of the standard [Dobrushin state](README.md) with $a$ above and $b$ below, the reference assignment changing between heights $t-1,t$. Let $P^a$ be the pure phase selected by monochrome color $a$.

**Theorem.** For $q\ge3$, every finite interval $I$ of integer heights and all sufficiently large finite $\beta$ depending on $q$ and the length of $I$, every probability law of the form
$$
 \sum_{a=1}^q \lambda_a P^a+
 \sum_{t\in I}\sum_{a\ne b}\lambda_{abt}P^{ab}_t
 \qquad(\lambda\ge0,\ \sum\lambda=1)
$$
is a weak limit on an increasing deterministic exhaustion with deterministic boundary conditions. Only free sites and pins in any fixed palette containing the component colors and at least three colors are needed. The joint law of height and colors is unrestricted. In particular adjacent heights can be mixed and the two orientations need not occur in the same proportions at different heights.

The conclusion uses the freedom of the finite-volume shapes in [Coquille, Definition 1.2](https://arxiv.org/pdf/1411.3265#page=2). The central observation window and the entire previous system are eventually contained in an intact ordinary piece of the new system.

## Proof and order of limits

Translate so $I\subseteq\{0,\ldots,m\}$ with $m\ge1$. At fixed $R$ use the two half-spaces and $m+2$ half-planes of [selector §1](selector.md#1-the-outputs). For an interface $(a,b,t)$ give the two half-spaces the respective colors $a,b$. Give sheet $j$ the color $a$ for $j\ge t$, and $b$ for $j<t$. A pure component uses the same color on every piece. These prescriptions give distinct tuples $x$, with desired probabilities $\lambda_x$.

For each tuple let $Z_R(x)>0$ be the mean over the product of its phase laws of the finite partition factor for adding all missing sites in the columns of $Q_R$ with their incident bonds. It is finite and strictly positive since only finitely many sites and edges are added. By [selector §§2–3](selector.md#2-interactions-on-a-finite-set-of-labels) we may select the joint label law proportional to
$$
 \lambda_x/Z_R(x).
$$
All other tuples get weight zero. This uses the finite-label limiting calculation before the opening. Since the opening is a bounded strictly positive local reweighting at this fixed $R$, we may put it in the finite systems from the start. In the chamber limit the opened laws then have exactly the desired mixture weights. The normalization is important even when a pure component and an interface are both selected.

By [heights §§1–5](heights.md) the opened law for each tuple tends to its stated component as $R$ grows. There are finitely many tuples. To get one exhaustion, at step $n$ choose $R$ large enough for error below $1/(2n)$ on the cube of radius $n$ and larger than the horizontal extent of the entire preceding system. Choose finite chamber parameters in the order at the end of [selector §3](selector.md#3-arbitrary-joint-weights) so the finite opened law is within another $1/(2n)$ there in total variation. This is possible by continuity at the fixed finite reweighting, even if its bounds depend strongly on $R$. Take the last chamber size large enough that the intact columns cover every previous site. All pins are deterministic and the interaction strength is unchanged. This proves the theorem.

The present bound on the temperature depends on the number of levels spanned. [The uniform refinement](uniform.md) removes this dependence, including for countably supported height laws. The [two-pin classification](bicolor.md) addresses the restricted palette.

## Checking the extension

The analytic proof uses the earlier files [chambers](chambers.md), [surface](surface.md), [walls](walls.md) and [comparison](comparison.md). Read [selector](selector.md) first for the joint weights, then [heights](heights.md) for the comparison at one chosen height. The supplementary test

~~~sh
python3 -I -B check_heights.py
~~~

uses only the standard library. It enumerates the auxiliary bit encodings, checks the finite product weights on a five-output example and checks mandatory-edge connectivity and seam anchors for small openings. It serves as a finite consistency check. The limiting statements and uniform estimates are analytic.
