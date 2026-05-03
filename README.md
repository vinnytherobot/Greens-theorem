# Green's Theorem Animation

This repository contains an animation developed with [Manim](https://github.com/ManimCommunity/manim) to illustrate and explain Green's Theorem.

## What is Green's Theorem?

Green's Theorem is a fundamental result in vector calculus that establishes a relationship between a **line integral** around a simple closed curve and a **double integral** over the plane region bounded by that curve.

Mathematically, let $C$ be a positively oriented (counterclockwise), piecewise smooth, simple closed curve in a plane, and let $D$ be the region bounded by $C$. If $P(x,y)$ and $Q(x,y)$ are functions with continuous partial derivatives on an open region containing $D$, then the theorem states that:

$$\oint_C (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA$$

Intuitively, the theorem tells us that the macroscopic "circulation" of a vector field along the boundary of a region is equal to the sum of the microscopic "rotations" (the curl) at all points inside that region.

## What is Green's Theorem used for?

Green's Theorem has several practical and theoretical applications, including:

1. **Calculating Areas**: One of the most surprising applications is calculating the area of a complex region knowing only its boundary (using a planimeter, for example). If we choose $P = -y/2$ and $Q = x/2$, the line integral gives us exactly the area of region $D$.
2. **Physics and Engineering**: It is widely used in fluid dynamics to relate the macroscopic flow of a fluid around an obstacle to the vorticity of the fluid in the region. It is also used in electromagnetism.
3. **Simplifying Calculations**: Often, it is much easier to evaluate the double integral over the region than to calculate the line integral along a complicated curve (or vice versa). The theorem allows you to choose the easiest path to solve the problem.
4. **Foundation for Higher-Dimension Theorems**: Green's Theorem is a special case (in 2D) of more general theorems, such as Stokes' Theorem and the Divergence Theorem, which are the pillars of 3D vector calculus.

## How to run the animation

To run the animation on your own computer, first install the dependencies:

```bash
pip install -r requirements.txt
```

*(Note that Manim has system dependencies like FFmpeg and LaTeX that also need to be installed. Check the official Manim documentation for more details).*

Then, run the main script:

```bash
manim -pqh -r 1920,1080 main.py GreensTheoremProof
```
