---
id: "1990797897860846072"
author: "chastronomic"
username: "@chastronomic"
scraped_date: 2026-06-06
url: "https://x.com/chastronomic/status/1990797897860846072"
tags: [twitter, bookmark]
---

# Tweet by chastronomic (@chastronomic)

If you're an "ML Engineer" and you think different trained models sit in isolated minima, you're missing one of the most surprising geometric facts about deep learning.

Concept 11: Mode Connectivity and the Low-Loss Manifold

Take two networks with the same architecture, trained from different initializations.

You'd expect them to converge to completely different minima.
But in high dimensions, something else happens.

1. The surprising observation

Let θ₁ and θ₂ be two independently trained solutions with low training loss:

L(θ₁) ≈ 0
L(θ₂) ≈ 0

Now consider the linear interpolation:

θ(α) = (1 − α) θ₁ + α θ₂

Naively, you'd expect high loss in the middle.

Empirically, deep networks often satisfy:

L(θ(α)) ≈ low for all α ∈ [0, 1]

This means the minima are connected through continuous low-loss paths.

2. The manifold explanation

Instead of isolated points, the set of solutions:

S = { θ : L(θ) = 0 }

forms a high-dimensional manifold, not discrete minima.

Dimensionality is approximately:

dim(S) ≈ P − rank(J)

where J is the Jacobian of model outputs wrt parameters, and P is parameter count.

Because P ≫ N, this manifold is huge.

Two random minima lie on the same manifold and can often be joined by simple curves or piecewise-linear paths without leaving low loss.

3. Curved mode connectivity

If linear interpolation fails, simple curves succeed.
E.g. a quadratic curve:

θ(α) = aα² + bα + c

can almost always be optimized so that:

max_α L(θ(α)) stays low

Meaning: the low-loss region is folded but connected. (Essentially I guess)

This reveals the true shape of the landscape: wide, connected basins, not isolated pits. NOT ISOLATED PITS. 

4. Why this happens (landed here after being curious 1.5 years ago)

Several factors contribute:

a) Overparameterization:
When P ≫ N, the solution space has many redundant directions.

b) Flat minima structure:
As shown in Concept 3, optimal solutions lie in broad basins, not sharp points.

c) Implicit bias:
From Concept 10, gradient descent favors low-norm, low-curvature solutions, which concentrate on the same manifold.

d) Feature stability:
From Concept 8, late-phase training only adjusts the classifier, so internal representations remain compatible across solutions.

5. Practical consequences

• Ensembling: interpolating parameters between models preserves good accuracy.
• Model soups: averaging multiple checkpoints often improves performance.
• Checkpoint averaging: Polyak/Ruppert averaging works because minima are connected.
• Fine-tuning stability: different fine-tunes usually lie in the same connected basin.
• Multi-task interpolation: blending weights between tasks can yield hybrid solutions.

This is why weight-space interpolation works far better than it should.

tldr;

Modern networks don’t converge to isolated minima.
They land on a connected manifold of low-loss solutions, and different models are simply different coordinates on the same surface.

Deep learning works in high dimensions because the solution geometry is fundamentally connected.

[View on X](https://x.com/chastronomic/status/1990797897860846072) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fchastronomic%2Fstatus%2F1990797897860846072)
