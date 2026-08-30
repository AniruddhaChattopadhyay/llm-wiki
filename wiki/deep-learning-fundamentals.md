---
# Deep Learning Fundamentals

**Summary**: The core mechanics of neural networks — how they represent data, how backpropagation and optimizers train them, what the loss landscape actually looks like, and the "build it from scratch" ethos for truly understanding them. Draws on a selected spread of 102 assigned bookmarks (2023–2026); courses, books, and project lists are summarized but not exhaustively enumerated.

**Sources**: 2026-02-12-Andrej Karpathy-New art project..md, 2025-12-30-ℏεsam-Harvard's just open-sourced their ML Sys.md, 2026-01-03-Paras Chopra-Learned something very interesting today.md, 2025-11-18-chastronomic-If you're an ML Engineer and you think.md, 2025-10-23-Elana Simon-New blog post The bug that taught me mo.md, 2025-08-18-Fang-Pen Lin-Just published my new article, Marketpl.md, 2026-03-13-Phillip Isola-Sharing "Neural Thickets". We find.md, 2025-10-30-Manoj-Math and ML → Part 1 The Mathematical F.md, 2025-08-27-Tivadar Danka-The single most undervalued fact of line.md, 2026-02-09-Justin Skycak-I wrote this textbook while teaching the.md, 2025-08-23-Rohit Kumar Tiwari-90% of deep learning projects start with.md, 2025-04-02-Romee Panchal-Here are five challenging projects to he.md, 2025-04-23-Raj Dabre-Here's a fun mini project for you imple.md, 2025-06-06-Deep-ML-Great new video explaining how backprop.md, 2025-06-02-pdawg-Tower Research Capital had one of the mo.md, 2025-11-20-Elijah Kurien-Swapped AdamW with Muon and gradients ex.md, 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md, 2025-04-11-wh-If you liked this compression perspectiv.md, 2025-06-19-Percy Liang-Wrapped up Stanford CS336 (Language Mode.md, 2025-07-06-ℏεsam-This is a playlist of 9 AI & ML youtube.md, 2025-03-25-ℏεsam-Top 10 YouTube channels to learn AI from.md, 2025-12-19-Ahmad-step-by-step LLM Engineering Projects.md, 2024-05-25-adammaj-Here's the full repository of my effort,.md, 2025-12-05-Caglar-Video lectures, Toronto UofT ECE 1508 Ap.md, 2026-03-01-Dhairya-BREAKING MIT just mass released their A.md, 2025-11-29-ℏεsam-i still believe this repo is the best ro.md, 2026-06-01-Jimmy Heaters-new grads often ask me what they should.md, 2024-12-19-Gabriele Berton-Libraries and tools that every deep lear.md, 2025-09-29-rayhana-Deep-dived into tokenization while worki.md, 2026-04-10-Brydon Eastman-I know it's self serving to say, but man.md, 2025-03-14-Raj Dabre-If you are new to deep learning and are.md, 2026-07-18-Harsh Bhatt-just implemented a RL library in C and uploaded a video of it..md

**Last updated**: 2026-08-30

---

This page covers the bedrock of deep learning: how a neural network is built, how it learns by backpropagation and gradient descent, what the optimization landscape looks like, and why the "implement it from scratch" approach is the dominant pedagogy in this archive. For the specific architectures these fundamentals power, see [[transformers-architecture]], [[attention-mechanisms]], and [[model-architectures]]. The underlying math lives in [[math-foundations]]; the broader catalog of courses and books is in [[learning-resources]].

## The "build it from scratch" ethos

The single loudest theme across these bookmarks is that you only truly understand deep learning by re-implementing it, not importing it. Andrej Karpathy crystallized this with an "art project": train and inference GPT in 243 lines of pure, dependency-free Python, which he describes as the *full algorithmic content* of what is needed — "everything else is just for efficiency. I cannot simplify this any further" (source: 2026-02-12-Andrej Karpathy-New art project..md). This is the same spirit as his earlier "Neural Networks: Zero to Hero" series, which goes from micro-gradients (micrograd, a scalar autograd engine) up to nanoGPT, code-first all the way (source: 2025-07-06-ℏεsam-This is a playlist of 9 AI & ML youtube.md).

The from-scratch principle scales up institutionally and personally:

- **Stanford CS336 (Language Models from Scratch)**, taught by Percy Liang and team, exists precisely because "researchers are becoming detached from the technical details of how LMs work" — students build every component themselves (source: 2025-06-19-Percy Liang-Wrapped up Stanford CS336 (Language Mode.md).
- An entire advanced high-school curriculum (Eurisko, by Justin Skycak) took students to *reproducing AI research papers*, implementing neural networks, backpropagation, game trees, and evolutionary algorithms from scratch in Python rather than importing off-the-shelf libraries — with outcomes including a Regeneron Science Talent Search winner (source: 2026-02-09-Justin Skycak-I wrote this textbook while teaching the.md).
- Hobbyists push the same idea hard: one builder trained a 12M-parameter LLM on a *custom ML framework* with a Rust backend and hand-written CUDA kernels (Flash Attention, fused LayerNorm, fused GELU) for 3x throughput, plus a BPE tokenizer from scratch (source: 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md). See [[gpu-cuda-and-kernels]] and [[tokenization]].

Harvard's open-sourced **ML Systems textbook** (2025) is praised as the best full-package resource because it has you build "autograd, optimizers, attention, and a mini-PyTorch from scratch to truly learn how an ML framework runs," then covers DL basics (batch sizes, precision, architectures) and performance optimization (source: 2025-12-30-ℏεsam-Harvard's just open-sourced their ML Sys.md). Ahmad's 16-project LLM-engineering curriculum follows the same logic — "each project = one concept learned the hard (i.e. real) way" — starting from hand-wiring dot-product attention and hand-implementing LayerNorm/RMSNorm/SwiGLU/GELU before touching anything pre-built (source: 2025-12-19-Ahmad-step-by-step LLM Engineering Projects.md). The same ethos shows up in **cRL** (github.com/harshbhatt7585/cRL): a reinforcement-learning library written in C with a hand-rolled autograd engine, policy gradient/REINFORCE, matrix multiply, linear layers, softmax/ReLU, replay buffer and trajectory, a Snake environment, and rollouts/training (source: 2026-07-18-Harsh Bhatt-just implemented a RL library in C and uploaded a video of it..md). See [[reinforcement-learning-for-llms]] and [[open-source-projects]].

**Counterpoint / evolving view.** As of 2026-04, there is pushback on raw from-scratch suffering as the *only* path: Brydon Eastman (an OpenAI researcher) notes that following Karpathy blogs and training RNNs on a "crappy Acer" was fun, but resources like Tinker's tutorials and cookbook now let you do bigger things with far less setup (source: 2026-04-10-Brydon Eastman-I know it's self serving to say, but man.md). The synthesis: build the core once to understand it, then use better tooling to go further. RNN-from-scratch work is itself somewhat dated as a *production* skill (transformers dominate), though it remains a live interview filter — Tower Research Capital asked candidates to code an RNN from scratch with no PyTorch, do manual BPTT, and reconstruct gradients for a custom loss (source: 2025-06-02-pdawg-Tower Research Capital had one of the mo.md). See [[career-and-interviews]].

## Neural networks: what they actually do

A neural net is a stack of linear transformations interleaved with non-linearities, trained to fit data. Two recurring insights in the archive explain *why* this works as well as it does, both rooted in high-dimensional geometry.

**Random high-dimensional projection makes data separable.** Paras Chopra describes the classic result that projecting non-linearly-separable data (e.g. XOR) onto a high-dimensional space with *randomly* initialized basis vectors tends to make it linearly separable: each random direction is a weak discriminator (51–52% accuracy), and aggregating 20–50 of them lets a linear classifier separate the classes perfectly. He floats the implication that deep nets train well partly because random projections already make most data separable, "making the job of gradient descent easy" (source: 2026-01-03-Paras Chopra-Learned something very interesting today.md). This is the intuition behind why width and overparameterization help.

**The "compression" view of learning.** A recommended Ilya Sutskever talk frames unsupervised learning as data compression — learning the structure of data is equivalent to compressing it well (source: 2025-04-11-wh-If you liked this compression perspectiv.md). This connects directly to language modeling: predicting the next token well *is* compressing the corpus.

**Linear algebra is the substrate.** Tivadar Danka argues the most undervalued fact in linear algebra is that matrices *are* graphs and graphs are matrices — encoding a matrix as a graph turns complex behavior into something visual and tractable (source: 2025-08-27-Tivadar Danka-The single most undervalued fact of line.md). For new grads, Jimmy Heaters' concrete advice to "not fall behind" is: become intimate with model internals, proof-based linear algebra, and non-convex optimization — all learnable in undergrad (source: 2026-06-01-Jimmy Heaters-new grads often ask me what they should.md). More on the underlying math in [[math-foundations]].

## Backpropagation and the training loop

Backpropagation — the chain rule applied recursively to compute gradients of the loss with respect to every parameter — is the engine of training, and the archive treats it as the must-implement-by-hand primitive. Coding challenges (Deep-ML) and a dedicated explainer video frame backprop as the core thing to reason about (source: 2025-06-06-Deep-ML-Great new video explaining how backprop.md). Interview gauntlets reinforce this: manual BPTT (backpropagation through time for RNNs) and gradient reconstruction for a custom loss function were Tower Research's filter for genuine understanding (source: 2025-06-02-pdawg-Tower Research Capital had one of the mo.md).

**Is backprop fundamental or replaceable?** As of 2025-08, at least one experimenter (Fang-Pen Lin) published "Marketplace," a two-week attempt at *efficient GPU training without backprop*, claiming it worked (source: 2025-08-18-Fang-Pen Lin-Just published my new article, Marketpl.md). This is firmly experimental and does not displace backprop as the standard — but it is worth flagging that "backprop is the only way to train" is an assumption some are actively probing. Treat backprop-free training as a research curiosity, not established practice, as of 2026-06.

A standard training loop is: forward pass → compute loss → backward pass (backprop) → optimizer step → repeat. The unglamorous reality is that most of the hard-won understanding comes from debugging this loop, which the next sections cover.

## Optimization, optimizers, and regularization

Once gradients exist, an **optimizer** updates the weights. The archive's optimizer references center on the modern defaults and their failure modes:

- **AdamW** is the workhorse adaptive optimizer; **Muon** is a newer optimizer that builders are migrating to. Switching from AdamW to Muon is not drop-in: Elijah Kurien reports gradients *exploding* on the swap until a specific blog post fixed the training run, a cautionary note that optimizer changes interact subtly with learning rate and gradient scaling (source: 2025-11-20-Elijah Kurien-Swapped AdamW with Muon and gradients ex.md). The from-scratch 12M-LLM project also implemented AdamW as a custom CUDA kernel (source: 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md).
- **Regularization** has a clean mathematical justification beyond "it prevents overfitting": adding αI to XᵀX (ridge regression / L2) mathematically guarantees the matrix is invertible even under multicollinearity, where columns become linearly dependent and the inverse blows up — yielding stable parameter estimates and controlled coefficient magnitudes (source: 2025-10-30-Manoj-Math and ML → Part 1 The Mathematical F.md). Overfitting is framed as the model memorizing training data instead of learning underlying patterns (source: 2025-10-30-Manoj-Math and ML → Part 1 The Mathematical F.md).

For the next-token-prediction objectives these optimizers minimize, and how scale changes the picture, see [[pretraining]] and [[scaling-laws]].

## What the loss landscape looks like

A theme that recurs in the more advanced bookmarks: the geometry of the loss surface is far friendlier than the "isolated sharp minima" mental model suggests.

**Mode connectivity and the low-loss manifold.** Two networks of the same architecture trained from different initializations are *not* stranded in separate minima. Empirically, the linear interpolation θ(α) = (1−α)θ₁ + αθ₂ often stays at low loss for all α — and where linear interpolation fails, a simple curve almost always succeeds. The set of low-loss solutions forms a high-dimensional *connected manifold* (roughly dimension P − rank(J), and since parameters P ≫ data points N, this manifold is huge), not discrete pits (source: 2025-11-18-chastronomic-If you're an ML Engineer and you think.md). This is attributed to overparameterization, flat/wide basins, the implicit bias of gradient descent toward low-norm/low-curvature solutions, and feature stability. The practical payoffs are real: it is *why* model soups, checkpoint averaging (Polyak/Ruppert), ensembling by weight-interpolation, and stable fine-tuning all work (source: 2025-11-18-chastronomic-If you're an ML Engineer and you think.md). This connects to [[fine-tuning]] and [[parameter-efficient-tuning]].

**Neural Thickets — solutions are dense near pretrained weights.** Extending this, the Neural Thickets paper (Phillip Isola et al., 2026-03) finds that in *large* models the neighborhood around pretrained weights becomes dense with task-improving solutions, so post-training can be easy — "even random guessing works" (source: 2026-03-13-Phillip Isola-Sharing "Neural Thickets". We find.md). Together with mode connectivity, the emerging 2026 picture is that scale flattens and fills the landscape, making downstream adaptation far easier than small-model intuitions predict. See [[scaling-laws]] and [[fine-tuning]].

## PyTorch, tensors, and the tooling layer

PyTorch is the assumed framework: "90% of deep learning projects start with PyTorch," and the recommended foundation is tensors — initialization, dtype/type conversion, NumPy interop, math and matrix-multiply ops, broadcasting, indexing, and reshaping (source: 2025-08-23-Rohit Kumar Tiwari-90% of deep learning projects start with.md). Mastery comes from debugging the framework, not just calling it: Elana Simon's blog post recounts how a single training-loss plateau bug forced her through optimizer states, memory layouts, and kernel dispatch, teaching her "more about PyTorch than years of using it" (source: 2025-10-23-Elana Simon-New blog post The bug that taught me mo.md).

A practical default project toolkit (as of 2024-12): **loguru** (logging), **tqdm** (progress bars), **torchmetrics** (metrics), **einops** (tensor rearrangement), **black** (formatting), **prettytable**, and **lovely_tensors** for debugging tensors, on Python 3.11 (source: 2024-12-19-Gabriele Berton-Libraries and tools that every deep lear.md). Note the Python 3.11 recommendation is dated; by 2026 newer 3.x versions are standard, so treat the version pin as outdated while the libraries themselves remain useful.

For the broader systems layer beneath PyTorch — kernels, distributed training, serving — see [[gpu-cuda-and-kernels]], [[distributed-training-and-systems]], and [[inference-optimization]].

## Sequence models: RNNs, LSTMs, and the road to transformers

Before transformers, recurrent architectures (RNNs, LSTMs) were the language-modeling default, and they remain a teaching and interview staple. Romee Panchal's LSTM project list — character-level language modeling, time-series anomaly detection via LSTM autoencoders (reconstruction loss), and several fraud/spoofing sequence-detection tasks — is a good practice ladder, exercising sequence modeling, temperature-based sampling, and the vanishing-gradient problem (source: 2025-04-02-Romee Panchal-Here are five challenging projects to he.md). The historical on-ramp is also recommended via statistical methods: implement an **n-gram language model** from scratch (compute n-gram statistics, perplexity, smoothing for unseen n-grams, parallel/map-reduce for large corpora, fast querying) to "(re)learn how we did language modeling back in the day" (source: 2025-04-23-Raj Dabre-Here's a fun mini project for you imple.md). A complementary entry point is **word2vec** — read the paper, understand CBOW/Skip-gram and negative sampling, implement and train it, then evaluate word similarities (source: 2025-03-14-Raj Dabre-If you are new to deep learning and are.md); this leads into [[embeddings-and-representations]].

Tokenization sits underneath all sequence models and is "one of the biggest make-or-break design choices in LLMs" — models see numbers, not words, and bad tokenization inflates sequence length and (because attention is quadratic) compute cost; BPE is the common method but breaks on emoji and non-English/code text (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). Full treatment in [[tokenization]].

## Courses, books, and roadmaps (curated, not exhaustive)

The archive is dense with learning resources; the canonical pointers for *fundamentals* specifically:

- **Foundational courses to build from scratch**: Karpathy's "Neural Networks: Zero to Hero," Stanford CS336 (LMs from scratch), MIT 6.S191 (Intro to Deep Learning), and "Let's Build GPT from Scratch" (source: 2025-07-06-ℏεsam-This is a playlist of 9 AI & ML youtube.md). University of Toronto ECE 1508 Applied Deep Learning (Fall 2025, Ali Bereyhi) provides full video lectures, slides, and notes (source: 2025-12-05-Caglar-Video lectures, Toronto UofT ECE 1508 Ap.md).
- **YouTube channels for fundamentals**: Karpathy, 3Blue1Brown (visual math intuition), StatQuest, Serrano Academy, and Jeremy Howard top the recommendation list (source: 2025-03-25-ℏεsam-Top 10 YouTube channels to learn AI from.md).
- **Books**: MIT released a free AI library including *Understanding Deep Learning*, *Deep Learning* (Goodfellow et al.), *Foundations of Machine Learning*, *Machine Learning Systems*, and *Probabilistic ML* (source: 2026-03-01-Dhairya-BREAKING MIT just mass released their A.md). Note: one reaction flags these books as "extremely dense," questioning whether there is a gentler path to ML foundations — a contradiction between "best free resource" and "actually learnable" worth registering.
- **Roadmaps**: Maxime Labonne's LLM-course GitHub repo (68K stars) is repeatedly cited as the most reliable end-to-end roadmap, with fundamentals / scientist / engineer tracks (source: 2025-11-29-ℏεsam-i still believe this repo is the best ro.md).
- **History framing**: adammaj's repo reframes the entire history of deep learning progress in terms of 7 constraints, pairing paper intuitions with implementations (source: 2024-05-25-adammaj-Here's the full repository of my effort,.md).

A fuller catalog of courses, textbooks, and YouTube channels lives in [[learning-resources]]; interview-prep angles are in [[career-and-interviews]].

## Related pages

- [[transformers-architecture]]
- [[attention-mechanisms]]
- [[model-architectures]]
- [[math-foundations]]
- [[learning-resources]]
- [[pretraining]]
- [[scaling-laws]]
- [[fine-tuning]]
- [[parameter-efficient-tuning]]
- [[embeddings-and-representations]]
- [[tokenization]]
- [[gpu-cuda-and-kernels]]
- [[distributed-training-and-systems]]
- [[inference-optimization]]
- [[career-and-interviews]]
- [[reinforcement-learning-for-llms]]
- [[open-source-projects]]
---
