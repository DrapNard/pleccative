# Metric calculus on the pleccative tripod

Status: research draft, 2026-12-05. Extends D002 without modifying either arithmetic operation. All statements are about exact real magnitudes. P, N and T denote the three rays; O denotes their common origin. Classical calculus is not assumed to extend via pleccative subtraction or division.

## 1. Curves and limits, in plain language

Imagine three straight corridors meeting at one door (zero). A point is the corridor label and its distance from the door. Time is an ordinary real number. A curve is a moving point `gamma(t)`. To change corridors continuously, it must go through the door. A derivative in ordinary calculus tells how quickly and in which direction a value changes. Here we can first measure speed without attempting to subtract two pleccative numbers.

The intrinsic metric is `d(a_s,b_u)=|a-b|` if s=u, and `a+b` otherwise; `d(O,a_s)=a`. The tripod can be drawn in a plane, but the Euclidean chord between different rays is not the intrinsic distance. The graph of a real-time curve can be drawn in 3D by using time as the third coordinate. This does not make the number space three-dimensional. For exact, distance-preserving coordinates use the three coordinate rays of R^3 with the L1 (sum of absolute coordinate differences) metric, not the Euclidean metric. Every point has at most one nonzero coordinate. This is a representation, not a new arithmetic rule.

A sequence converges to a nonzero `a_s` iff eventually it lies on ray s and its radius tends to a. Proof: a ball of radius less than a cannot intersect the origin or a different ray; on s the distance is the usual absolute difference. A sequence converges to O iff its radii tend to zero, regardless of labels. A continuous curve cannot change rays without hitting O because the complement of O has three disconnected components. Conversely, continuity of the radius plus local constancy of the ray wherever the radius is nonzero suffices for continuity by the distance formula.

## 2. Metric derivative and directional information

For `gamma:I -> X`, define its metric speed at interior t, when the limit exists, by

`v(t) = lim[h -> 0] d(gamma(t+h), gamma(t)) / |h|`.

At a nonzero point of a continuous curve, the ray is locally constant. If its radius r is differentiable, then `v=|r'|`; the sign of r' distinguishes movement toward or away from O. At O the ratio is exactly `r(t+h)/|h|`; the two one-sided radial speeds must agree for the two-sided speed to exist. This does not determine the ray. For example `gamma(t)=P(-t)` for t<0, O at t=0, and T(t) for t>0 has speed 1 everywhere. It is a unit-speed geodesic through the junction even though its 120-degree planar drawing has a corner. In contrast, replacing T(t) with T(2t) gives speeds 1 and 2 on the two sides and no metric derivative at zero. If a continuous curve has a strictly positive one-sided speed at O, it must eventually stay on a fixed ray on that side: the positive limit forces its radius to be nonzero sufficiently close to the junction. If the speed is zero, branch changes can continue arbitrarily close to O.

For a real-valued function F on X, define three outward derivatives at zero as `D_s F = lim[r down to 0] (F(r_s)-F(O))/r` when these exist. These are ordinary one-sided derivatives of the branch restrictions. At a nonzero point, use the ordinary derivative of the radius coordinate. This is deliberately a different concept from the speed of an X-valued curve. A single pleccative-valued derivative and usual symbolic differentiation rules are not specified.

Known background: [Euclidean, metric, and Wasserstein gradient flows: an overview](https://link.springer.com/article/10.1007/s13373-017-0101-1). The latter describes metric derivatives and geodesics. Metric speed exists almost everywhere for absolutely continuous curves (standard theorem, not a new result of this project). We use the intrinsic distance rather than the project's nonunique subtraction.

## 3. Stability of the proposed arithmetic

**Theorem (addition is separately nonexpansive).** For fixed z, `d(x⊕z,y⊕z) <= d(x,y)`. For z=O this is equality. If z=a_s, the translation maps each ray isometrically onto a geodesic starting at z: on s it moves outward by r; on either other ray it moves inward until zero at r=a and then outward on that ray. If x,y share a ray, distances are preserved. If they have distinct rays, use the triangle inequality via z, yielding at most `|x|+|y|=d(x,y)`. By commutativity and triangle inequality,

`d(x⊕y,x'⊕y') <= d(x,x')+d(y,y')`.

**Theorem (multiplication is separately Lipschitz).** For a fixed nonzero z=a_s, multiplication scales radii by a and applies one of the three sign maps from D002. For inputs on the same ray, distances scale exactly by a; for different rays, output distance is either a(r+b) or a|r-b|, both at most a times input distance. Zero is handled directly. For s=N or T the map is a scaled isometry; P merges two rays and is generally not injective. Thus

`d(x*y,x'*y') <= |y| d(x,x') + |x'| d(y,y')`.

Proof: insert `x'*y` and apply the two separate Lipschitz bounds. It follows that multiplication is continuous, and is jointly Lipschitz on each set of pairs with both radii bounded by R, using the sum metric and constant R. This is a stability result for a fixed expression tree, not permission to reassociate expressions. On the whole unbounded space there is no finite joint Lipschitz constant (already false for real products).

For continuous curves x(t),y(t) whose metric speeds exist at t, the same inequalities imply upper bounds on the limsup of the output distance quotients: `v_x+v_y` for addition, `|y|v_x+|x|v_y` for multiplication. If output speed exists, the bound applies to it. This is an inequality, not a classical derivative sum or product formula. Fixed N or T multiplier scales any existing speed exactly; positive multiplier cannot increase speed beyond the scale. Even if input speeds exist, output speeds need not exist at every point; e.g. take x(t)=P(1+t), y(t)=N(1-t) for t<=0 and y(t)=N(1+t) for t>=0, on a small interval about 0. Both input speeds equal 1 at zero; x⊕y has left speed 2 and right speed 0. Both branches agree on the value O at zero.

**Square map.** Define S(x)=x*x with the user's multiplication table. It maps P(r),N(r) to P(r²) and T(r) to N(r²); O maps to O. It is continuous and on radius<=R it is 2R-Lipschitz by the product bound. At zero along a unit-speed ray its metric speed is zero (r²/r -> 0). A positive target has two square roots, a negative target one (pleccative), a nonzero pleccative target none; zero has only zero. Higher powers need explicit parenthesization as previously established.

## 4. An explicit optimization problem

For weighted observations on the three rays, minimize `F(z)=sum_i w_i d(z,x_i)^2`, with nonnegative weights and W=sum_i w_i>0. Let M_s be the weighted radii on each ray and M their sum. From the earlier calculation,

`F(r_s)=C+W r²-2r(2M_s-M)`; `D_s F=2(M-2M_s)`.

Hence a branch has a strictly downhill direction at zero exactly when its weighted radius mass exceeds half of the total. At most one branch can do so. If no branch does, zero is the unique optimum. Otherwise the unique optimum is on that branch at radius `(2M_s-M)/W`. This is an exact, constant-size summary of the data (W and three masses); the value of F additionally needs C if required. E.g. masses (6,3,2) and W=3 give derivatives (-2,10,14) and optimum P(1/3); equal masses (1,1,1) give derivatives (2,2,2) and optimum O. No iterative optimizer is necessary for this objective. Parallel accumulation merges the four real statistics, not the nonassociative numbers. This is the known tripod Fréchet mean, not a novel algorithmic discovery.

Generalization: if a continuous real function has convex restrictions to every ray and finite outward derivatives at zero, it is geodesically convex exactly when `D_s F + D_u F >= 0` for every distinct pair. Indeed a geodesic crossing the junction concatenates two convex functions along a signed real coordinate. Convexity across the junction is equivalent to the left slope `-D_s F` not exceeding the right slope `D_u F`; this follows from the monotonicity of secant slopes on a convex interval. A geodesic on one ray is already covered. In this case at most one outward derivative can be strictly negative; if none is negative, zero minimizes F (not necessarily uniquely for general convex functions). This supplies a precise downhill-direction rule, not a universal optimization method.

## 5. Experiment and implementation implications

Run `python3 experiments/check_calculus.py`. Exact integer and rational regressions check the metric, the stability inequalities, square roots, branch-crossing geodesics, derivative examples and the quadratic objective. A finite test is not a proof for arbitrary real magnitudes; the proofs above establish the stated general results independently. The Python reference is still experimental, not a released library. Rust, packed floating-point representation, formal proof checking with Lean, arbitrary integration, and benchmarks are deferred. No novel mathematical result or real-world performance advantage is claimed. Potential application: branch-based consensus with known geometry and a separate finite-state multiplication; compare against standard tripods, finite-state machines and ordinary data structures before making novelty or efficiency claims.
