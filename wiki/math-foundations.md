---
# Mathematical Foundations

**Summary**: The linear algebra, calculus, probability, statistics, and optimization that underpin machine learning — both the recurring "aha" results (matrices as graphs, why regularization works, mode connectivity, random projections) and a curated map of the books, courses, and roadmaps people keep recommending. Drawn from a selection of 71 bookmarks; resource recommendations are sampled rather than exhaustively listed.

**Sources**: 2024-10-12-Saurabh Kumar-Linear Algebra by Prof Gilbert Strang.md, 2025-04-12-ℏεsam-a fresh 100-page book on Matrix Calculus.md, 2025-04-17-Swapna Kumar Panda-Mathematics for Computer Science from.md, 2025-05-07-David Pfau-Read Kevin Murphy, Chris Bishop and Davi.md, 2025-05-09-Swapna Kumar Panda-Mathematics for Machine Learning.md, 2025-05-15-Pramod Goyal-I want to write a blog talking about the.md, 2025-05-30-Tivadar Danka-The wait is over the Mathematics of Mac.md, 2025-07-18-Alfredo Canziani-My @NYUDataScience colleague, Carlos Fer.md, 2025-08-02-Gappy (Giuseppe Paleologo)-I did not know that, for any  random var.md, 2025-08-27-Tivadar Danka-The single most undervalued fact of line.md, 2025-09-06-ℏεsam-if you want to start 2026 mastering the.md, 2025-09-15-Pramod Goyal-Btw, this is the best book ever on Linea.md, 2025-10-04-Peyman Milanfar-How Kernel Regression is related to Atte.md, 2025-10-09-Probability and Statistics-The math behind self-attention powers mo.md, 2025-10-30-Manoj-Math and ML → Part 1 The Mathematical F.md, 2025-11-15-Nilesh Trivedi-This Think in Math. Write in Code. art.md, 2025-11-18-chastronomic-If you're an ML Engineer and you think.md, 2025-11-26-Valeriy M., PhD, MBA, CQF-A math degree is 1000x time more useful.md, 2025-12-18-Neal Parikh-An underrated textbook is Advanced Linea.md, 2026-01-03-Paras Chopra-Learned something very interesting today.md, 2026-06-01-Jimmy Heaters-new grads often ask me what they should.md, 2026-06-01-Rohan Paul-A 178 page survey study for refreshing m.md, 2026-06-06-Arjun Virk-I just spent months handwriting a 200 pa.md, 2026-06-23-Francesco Orabona-Final version of my book (with a new tit.md, 2026-07-06-Alex Kuleshov-Floating point from scratch Hard Mode - httpsessenceia.github.ioprojectsfloating_dragon.md

**Last updated**: 2026-08-30

---

## Why the math matters

The recurring claim across these bookmarks is that mathematical fluency is the durable skill in ML — more durable than any particular framework or model. The strong form of the argument is that "everything leads to mathematics" (source: 2026-05-19-Mrinal-everything leads to mathematics tbh.md) and even, provocatively, that "a math degree is 1000x more useful than a computer science degree" (source: 2025-11-26-Valeriy M., PhD, MBA, CQF-A math degree is 1000x time more useful.md). Treat that last figure as rhetoric, not a measured claim.

A more grounded version comes from career advice to new grads (as of 2026-06-01): to stay relevant in AI, "become intimate with model internals, proof-based linear algebra, [and] non-convex optimization" — fundamentals learnable at the undergraduate level (source: 2026-06-01-Jimmy Heaters-new grads often ask me what they should.md). Note the emphasis on *proof-based* linear algebra and *non-convex* (not merely convex) optimization, which is a higher bar than the typical applied-ML toolkit.

A related discipline is to **think in math, write in code**: formalize an idea mathematically before implementing it, rather than reasoning directly in code (source: 2025-11-15-Nilesh Trivedi-This Think in Math. Write in Code. art.md).

## The four pillars

Most roadmaps converge on the same core: **linear algebra, calculus, probability, and statistics**, with **optimization** as the bridge to ML. A widely shared canonical curriculum is Gilbert Strang's Linear Algebra, John Tsitsiklis's Probability Theory, David MacKay's Information Theory, Stanford's Optimization, and Andrew Ng's ML course — pitched as "all you need to master ML" if paired with the assignments and projects (source: 2024-10-12-Saurabh Kumar-Linear Algebra by Prof Gilbert Strang.md). The free UC Berkeley "Mathematics for Machine Learning" book is repeatedly cited as covering all of linear algebra, calculus, and probability in one place (source: 2025-05-09-Swapna Kumar Panda-Mathematics for Machine Learning.md). For someone starting fresh in 2026, a "no-fluff" 4000-word roadmap blog enumerates what to learn and in what order across calculus, linear algebra, and probability (source: 2025-09-06-ℏεsam-if you want to start 2026 mastering the.md).

The mathematics here is the substrate for almost every other page in this wiki — it shows up directly in [[deep-learning-fundamentals]], [[attention-mechanisms]], [[scaling-laws]], and [[reinforcement-learning-for-llms]].

## Linear algebra insights

**Matrices are graphs, and graphs are matrices.** Tivadar Danka calls this "the single most undervalued fact of linear algebra": any matrix can be read as a weighted directed graph (entry A[i,j] = an edge from node j to node i) and vice versa, and switching representations turns otherwise-opaque matrix behavior into intuitive graph structure (source: 2025-08-27-Tivadar Danka-The single most undervalued fact of line.md). This duality is what makes [[embeddings-and-representations]] and graph-based methods feel like the same object viewed two ways.

**Matrix calculus** — derivatives, Jacobians, derivatives in general vector spaces, and derivatives of *random* functions — is the operational core of backpropagation and optimization. A free ~100-page book based on MIT lectures (on arXiv) covers exactly this scope and is recommended specifically for CS/ML readers (source: 2025-04-12-ℏεsam-a fresh 100-page book on Matrix Calculus.md). This is the math that makes gradient-based training in [[pretraining]] and [[fine-tuning]] tractable.

## Why regularization works (the linear-algebra reason)

A clean worked example of "the why behind the algorithm": in ordinary linear regression you solve for parameters θ* via a matrix inverse, but when features are highly correlated (multicollinearity), columns of the feature matrix become nearly linearly dependent, the determinant of XᵀX drives toward zero, and the matrix becomes singular or near-singular — making the inverse unstable and producing extreme, unreliable coefficients (source: 2025-10-30-Manoj-Math and ML → Part 1 The Mathematical F.md). Ridge regularization fixes this purely algebraically: adding αI to the diagonal of XᵀX guarantees that (XᵀX + αI) is invertible for any α > 0, even when XᵀX alone is singular, yielding stable estimation, controlled coefficient magnitudes, and better generalization (source: 2025-10-30-Manoj-Math and ML → Part 1 The Mathematical F.md). This is a concrete instance of the broader generalization story in [[deep-learning-fundamentals]].

## Probability and statistics results

A neat distributional fact: for *any* random variable, the absolute gap between the mean and median is bounded by the standard deviation, |mean(x) − median(x)| ≤ stdev(x), and it has a direct elementary proof (source: 2025-08-02-Gappy (Giuseppe Paleologo)-I did not know that, for any  random var.md). It's a useful sanity check on how far a skewed distribution's center estimates can drift apart.

On the resource side, NYU's Carlos Fernandez-Granda released a free 700-page textbook, "Probability and Statistics for Data Science," distilling ~10 years of teaching and bundling 200 exercises, 102 notebooks, and 115 videos (source: 2025-07-18-Alfredo Canziani-My @NYUDataScience colleague, Carlos Fer.md) — one of the more complete single sources for the probability/statistics pillar.

## Geometry of high-dimensional learning

Two of the more surprising results here are about *why deep learning works at all*, and both are fundamentally geometric.

**Random projections make data separable.** Project non-linearly-separable data (the classic example: XOR) into a high-dimensional space using *randomly* initialized basis vectors, and each random direction becomes a weak discriminator that separates the classes slightly better than chance (~51–52%); aggregate 20–50 such random features and a plain linear classifier can separate them perfectly by learning per-feature weights (source: 2026-01-03-Paras Chopra-Learned something very interesting today.md). The intriguing implication: deep nets may train easily because random projections already make most data separable, leaving gradient descent an easy job (source: 2026-01-03-Paras Chopra-Learned something very interesting today.md). This connects to the role of width and random initialization in [[deep-learning-fundamentals]].

**Mode connectivity and the low-loss manifold.** A common intuition — that two networks trained from different initializations land in isolated minima — is wrong in high dimensions (source: 2025-11-18-chastronomic-If you're an ML Engineer and you think.md). Empirically, the linear interpolation θ(α) = (1−α)θ₁ + αθ₂ between two low-loss solutions often stays low-loss for all α, meaning the minima are *connected*; the solution set forms a high-dimensional manifold rather than discrete points, with dimensionality roughly P − rank(J) (P = parameter count, J = Jacobian of outputs w.r.t. parameters) (source: 2025-11-18-chastronomic-If you're an ML Engineer and you think.md). When linear paths fail, simple curves (e.g. a quadratic) almost always connect them at low loss — the landscape is folded but connected, "wide basins, not isolated pits" (source: 2025-11-18-chastronomic-If you're an ML Engineer and you think.md). The cited causes are overparameterization (P ≫ N gives redundant directions), flat/broad minima, gradient descent's implicit bias toward low-norm low-curvature solutions, and feature stability in late training (source: 2025-11-18-chastronomic-If you're an ML Engineer and you think.md). The practical payoff is that **weight-space interpolation works far better than it should**: model soups, checkpoint/Polyak averaging, ensembling by parameter interpolation, and the observation that different fine-tunes usually share the same basin (source: 2025-11-18-chastronomic-If you're an ML Engineer and you think.md). This underwrites averaging tricks used in [[fine-tuning]] and [[model-architectures]].

## Math behind attention

The attention mechanism is, at heart, linear algebra plus a softmax. For each input the model builds Query (Q), Key (K), and Value (V) vectors; the dot product QKᵀ scores how much each element should attend to others, and those scores weight the values — letting transformers model context (source: 2025-10-09-Probability and Statistics-The math behind self-attention powers mo.md). More deeply, attention is closely related to **kernel regression**: the softmax-weighted average over values is a Nadaraya–Watson-style kernel estimator, a connection summarized in a 10-slide explainer (source: 2025-10-04-Peyman Milanfar-How Kernel Regression is related to Atte.md). See [[attention-mechanisms]] and [[transformers-architecture]] for the architectural side of this same math.

## Recommended resources (a curated map)

These are sampled from many overlapping recommendations; expect duplication and some marketing.

- **Textbooks (deep theory):** Read Kevin Murphy, Chris Bishop, and David MacKay's ML textbooks and "you'll know more than 99% of people in AI" (source: 2025-05-07-David Pfau-Read Kevin Murphy, Chris Bishop and Davi.md). For linear algebra specifically, "Advanced Linear Algebra" by Roman (a Graduate Texts in Mathematics volume) is praised as very clear and usable even as a supplement for beginners (source: 2025-12-18-Neal Parikh-An underrated textbook is Advanced Linea.md).
- **Interactive / visual:** Pramod Goyal calls an interactive, heavily visual linear algebra book "the best book ever on Linear Algebra" (source: 2025-09-15-Pramod Goyal-Btw, this is the best book ever on Linea.md).
- **ML-targeted math books:** Tivadar Danka's "The Mathematics of Machine Learning," released around 2025-05-30 (source: 2025-05-30-Tivadar Danka-The wait is over the Mathematics of Mac.md), and the free UC Berkeley "Mathematics for Machine Learning" (source: 2025-05-09-Swapna Kumar Panda-Mathematics for Machine Learning.md).
- **Discrete / CS math:** MIT's "Mathematics for Computer Science" (the full ~1048-page book) is available free — the standard reference for the discrete math (logic, proofs, counting, probability) underpinning CS, complementing the continuous-math books above (source: 2025-04-17-Swapna Kumar Panda-Mathematics for Computer Science from.md).
- **Probability/statistics:** NYU's 700-page "Probability and Statistics for Data Science" with notebooks and videos (source: 2025-07-18-Alfredo Canziani-My @NYUDataScience colleague, Carlos Fer.md).
- **GenAI-flavored refresher:** "The Little Book of Generative AI Foundations," a 178-page survey from the University of Huddersfield covering math + generative-AI foundations (source: 2026-06-01-Rohan Paul-A 178 page survey study for refreshing m.md).
- **Equation-first approach:** there is appetite for a single resource pairing the most important ML equations with practical code implementations — covering an estimated "95% of ML math" in one place (source: 2025-05-15-Pramod Goyal-I want to write a blog talking about the.md).
- **Optimization / online learning:** Francesco Orabona released the final version of his book, retitled "Online Learning: A Modern Introduction Using Convex Optimization" (to be printed by Cambridge University Press, foreword by Nicolò Cesa-Bianchi) — the culmination of 7 years of updates (source: 2026-06-23-Francesco Orabona-Final version of my book (with a new tit.md).
- **From-scratch foundations guide:** Arjun Virk (@virkvarjun) handwrote a ~200-page guide on "the entirety of ML foundations and math from scratch," spanning neural nets (backprop, Adam, SGD, batch norm), classical ML algorithms (SVM, gradient boosting, K-means, PCA), and the hardware layer (tensor cores, systolic arrays, CUDA) (source: 2026-06-06-Arjun Virk-I just spent months handwriting a 200 pa.md). Its breadth bridges this page with [[deep-learning-fundamentals]] and [[gpu-cuda-and-kernels]].
- **Floating point from scratch:** Alex Kuleshov pointed to "Floating point from scratch: Hard Mode" at https://essenceia.github.io/projects/floating_dragon (source: 2026-07-06-Alex Kuleshov-Floating point from scratch Hard Mode - httpsessenceia.github.ioprojectsfloating_dragon.md).

For the broader, non-math reading list and course recommendations, see [[learning-resources]]; for paper-reading habits, [[research-reading]]; and for the interview angle on these fundamentals, [[career-and-interviews]].

## Notes on freshness

- The "95% of ML math in one place" item (source: 2025-05-15-Pramod Goyal-I want to write a blog talking about the.md) was a *plan* to write a blog, not a finished resource — by 2025-08 the same author references a completed version pairing equations with code, so the earlier post is best treated as superseded by the later state. (Both are sampled here; the finished artifact is the one to chase.)
- These bookmarks are heavy on *resource recommendations* and light on *contradictions* — the substantive technical claims (regularization, mode connectivity, random projections, the mean/median bound, attention-as-kernel-regression) are mutually consistent and stable as of 2026-06-06. The main thing to discount is the rhetorical "1000x" valuation of a math degree (source: 2025-11-26-Valeriy M., PhD, MBA, CQF-A math degree is 1000x time more useful.md), which is opinion, not measurement.

## Related pages

- [[deep-learning-fundamentals]]
- [[attention-mechanisms]]
- [[transformers-architecture]]
- [[embeddings-and-representations]]
- [[learning-resources]]
- [[research-reading]]
- [[career-and-interviews]]
- [[scaling-laws]]
- [[fine-tuning]]
