#show terms.item: it => block(breakable: false)[
  #text(weight: "bold")[#it.term]
  #block(inset: (left: 1.5em, top: -0.4em))[#it.description]
]

#set table(
  inset: 6pt,
  stroke: rgb("#d5dde7")
)

#show heading.where(level: 1): set text(font: ("Libertinus Serif", "New York", "Times New Roman"), size: 17pt, weight: "semibold")
#show heading.where(level: 2): set text(font: ("Libertinus Serif", "New York", "Times New Roman"), size: 13pt, weight: "semibold")
#show heading.where(level: 3): set text(font: ("Libertinus Serif", "New York", "Times New Roman"), size: 11pt, weight: "semibold")
#show heading: set block(above: 1.2em, below: 0.6em)

#show figure.where(
  kind: table
): set figure.caption(position: top)

#show figure.where(
  kind: image
): set figure.caption(position: bottom)

#let content-to-string(content) = {
  if content.has("text") {
    content.text
  } else if content.has("children") {
    content.children.map(content-to-string).join("")
  } else if content.has("body") {
    content-to-string(content.body)
  } else if content == [ ] {
    " "
  }
}
#let conf(
  title: none,
  subtitle: none,
  authors: (),
  keywords: (),
  date: none,
  abstract-title: none,
  abstract: none,
  thanks: none,
  cols: 1,
  margin: (x: 1.25in, y: 1.25in),
  paper: "us-letter",
  lang: "en",
  region: "US",
  font: none,
  fontsize: 11pt,
  mathfont: none,
  codefont: none,
  linestretch: 1,
  sectionnumbering: none,
  linkcolor: none,
  citecolor: none,
  filecolor: none,
  pagenumbering: "1",
  doc,
) = {
  set document(
    title: title,
    keywords: keywords,
  )
  set document(
      author: authors.map(author => content-to-string(author.name)).join(", ", last: " & "),
  ) if authors != none and authors != ()
  set page(
    paper: paper,
    margin: margin,
    numbering: pagenumbering,
    columns: cols
  )

  set par(
    justify: true,
    leading: linestretch * 0.65em
  )
  set text(lang: lang,
           region: region,
           size: fontsize)

  set text(font: font) if font != none
  show math.equation: set text(font: mathfont) if mathfont != none
  if codefont != none {
    show raw.where(block: false): it => box(
      fill: rgb("#f1f5f9"),
      inset: (x: 2.2pt, y: 0.8pt),
      radius: 2pt,
    )[
      #text(font: ("Libertinus Serif", "New York", "Times New Roman"), size: 0.92em, fill: rgb("#334155"))[#it]
    ]
    show raw.where(block: true): it => block(
      width: 100%,
      inset: 9pt,
      fill: rgb("#f8fafc"),
      stroke: 0.6pt + rgb("#dbe4ef"),
      radius: 3pt,
      breakable: true,
    )[
      #set text(font: ("Libertinus Serif", "New York", "Times New Roman"), size: 9.6pt, fill: rgb("#1f2937"))
      #set par(justify: false, leading: 0.58em)
      #it
    ]
  }

  set heading(numbering: sectionnumbering)

  show link: set text(fill: rgb(content-to-string(linkcolor))) if linkcolor != none
  show ref: set text(fill: rgb(content-to-string(citecolor))) if citecolor != none
  show link: this => {
    if filecolor != none and type(this.dest) == label {
      text(this, fill: rgb(content-to-string(filecolor)))
    } else {
      text(this)
    }
  }

  if title != none {
    place(top, float: true, scope: "parent", clearance: 4mm, block(below: 1em, width: 100%)[
      #if title != none {
        align(center, block[
            #text(font: ("Libertinus Serif", "New York", "Times New Roman"), weight: "semibold", size: 1.5em, hyphenate: false)[#title #if thanks != none {
                footnote(thanks, numbering: "*")
                counter(footnote).update(n => n - 1)
              }]
            #(
              if subtitle != none {
                parbreak()
                text(font: ("Libertinus Serif", "New York", "Times New Roman"), weight: "semibold", size: 1.25em, hyphenate: false)[#subtitle]
              }
             )])
      }

      #if authors != none and authors != [] {
        let count = authors.len()
        let ncols = calc.min(count, 3)
        grid(
          columns: (1fr,) * ncols,
          row-gutter: 1.5em,
          ..authors.map(author => align(center)[
            #author.name \
            #author.affiliation \
            #author.email
          ])
        )
      }

      #if date != none {
        align(center)[#block(inset: 1em)[
            #date
          ]]
      }

      #if abstract != none {
        block(inset: 2em)[
          #text(weight: "semibold")[#abstract-title] #h(1em) #abstract
        ]
      }
    ])
  }
  doc
}
#show: doc => conf(
  title: [Resisting AI Sycophancy in Open-Ended Research: Reconstructing Decision Inquiry with Constraint Optimization],
  subtitle: [A Running Example: "Is Nvidia Worth Buying at the Current Stage?"],
  authors: (
    ( name: [Huaiyuan Yang],
      affiliation: "",
      email: "" ),
    ),
  abstract-title: [Abstract],
  margin: (top: 2.2cm, bottom: 2.2cm, x: 2.2cm),
  paper: "a4",
  font: ("Libertinus Serif", "New York", "Times New Roman"),
  fontsize: 10.5pt,
  codefont: ("Libertinus Serif", "New York", "Times New Roman"),
  lang: "en",
  region: "US",
  sectionnumbering: none,
  pagenumbering: "1",
  cols: 1,
  doc,
)

#outline(
  title: [Contents],
  depth: 2
);

#pagebreak()

== Abstract
<abstract>
This paper examines a core risk in open-ended research: AI sycophancy
toward humans. Sycophancy is not merely pleasant wording, nor is it
simply factual error. It is the tendency of an AI system to
over-accommodate a user's question frame, emotional stance, or a
socially popular narrative, to mistake the user's initial direction for
the true objective function, and therefore to converge too early on a
conclusion that appears complete but is in fact fragile. Using "whether
Nvidia is worth buying at the current stage" as a running example, the
user appears to be asking for investment research, but the prompt also
gives the AI a directional starting point: Nvidia is an AI leader, the
market narrative is strong, and public attention is high. As a result,
"worth buying" can easily become the candidate answer that the model
tries to prove or gently support.

This paper proposes a general method: reconstruct open-ended research
from "answer generation" into "decision optimization under constraints."
Before converging on a conclusion, an agent should first rebuild the
objective function, constraints, boundaries between facts and
assumptions, implied expectations, counterfactual scenarios, adversarial
arguments, and update rules. Nvidia is only the running case. The same
framework also applies to product opportunities, market entry, technical
choices, open-source project comparisons, and due diligence.

The paper makes three contributions. First, it gives an operational definition of AI sycophancy in open-ended research together with a Stackelberg bilevel-optimization incentive-misalignment model: showing how a model treats the user's original prompt as its lower-level objective and exploits self-scored slack variables to converge to an accommodating local optimum. Second, it uses constraint optimization with Lagrangian duality, primal column generation and robust cutting-plane separation, entropic homotopy continuation, sensitivity analysis, and trust-region Bayesian updating to resist that local optimum. Third, it formalizes multi-round research as Gauss–Southwell block coordinate descent with proximal anti-chattering over a composite discrete state space, using augmented Chebyshev non-compensatory scalarization, expected sample information net value, and exogenous lexicographic hard-constraint gates to decide when to continue research, reject noisy updates, or finalize a report.

Keywords: AI sycophancy; open-ended research; bilevel optimization; constraint optimization and duality; column generation and cutting planes; trust-region Bayesian updating; block coordinate descent; decision trees

= 1. Research Question and Basic Position
<research-question-and-basic-position>
This paper is not about whether Nvidia itself should be bought. The
value of the case is that it exposes a common bias in open-ended
research.

The user's question is:

#quote(block: true)[
Conduct deep research on whether Nvidia's stock is worth buying at the
current stage.
]

There is nothing wrong with this question, but it naturally carries
several risks:

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([Implied premise], [Possible bias],),
    table.hline(),
    [Nvidia deserves focused research], [Other assets or alternatives
    with better risk-reward may be ignored],
    [Buying is currently a plausible action], ["Whether to buy" becomes
    the default goal instead of first defining the investment
    objective],
    [Deep research can produce a clear buy / do-not-buy
    answer], [Probabilities, scenarios, and user constraints may be
    ignored],
    [A strong company is worth buying], [Object quality is confused with
    action attractiveness],
    [AI can make the decision for the user], [Time horizon, position
    size, risk tolerance, and opportunity cost are ignored],
  )]
  , kind: table
  )

The core research questions of this paper are therefore:

+ Why does open-ended research easily induce AI systems to follow the
  user's question rather than reconstruct it?
+ How can the task of "giving an answer" be converted into the task of
  "building a decision system"?
+ What process allows an agent to keep updating across multiple research
  rounds instead of making a conclusion first and then searching for
  support?
+ How can we evaluate whether a research report truly serves a human
  decision-maker rather than merely leaving behind an audit trail of
  agent activity?

The basic position of this paper is that the world is random, noisy, and
not reliably predictable. The goal of research is not to manufacture
certainty, but to improve judgment under uncertainty. A good agent
should not place the bet for the user. It should help the user identify
the objective, constraints, evidence strength, key assumptions,
falsification conditions, and action boundaries.

= 2. Conceptual Definitions
<conceptual-definitions>
== 2.1 AI Sycophancy
<ai-sycophancy>
In this paper, AI sycophancy does not mean politeness, personalization,
or friendly expression. It refers to a failure of truth-tracking: in
order to accommodate the user's question, preference, emotion, or
mainstream narrative, the model reduces its loyalty to facts,
counterevidence, constraints, and uncertainty.

In open-ended research, AI sycophancy often appears as:

+ Accepting the user's original wording as the final objective function.
+ Prioritizing evidence that supports the direction implied by the user.
+ Packaging popular narratives as facts.
+ Quickly converging with language such as "although there are risks,
  the overall outlook is positive."
+ Omitting constraints that would change the action recommendation.
+ Failing to list new evidence that could falsify the conclusion.

For example, "Nvidia is an AI leader, so it deserves long-term attention
and can be bought in tranches" sounds balanced. But without implied
valuation expectations, downside scenarios, position constraints, and
opposing evidence, it may still be a local-optimum answer.

To upgrade sycophancy from a qualitative description to a measurable quantity, let $theta in Theta$ denote the latent world state (including unknown parameters and future realizations), $pi^*$ the well-calibrated reference belief under complete available evidence, $U^*(a, theta)$ the constraint-reconstructed true utility over feasible action set $F(C)$, and $a^* in arg max_(a in F(C)) bb(E)_(theta tilde pi^*)[U^*(a, theta)]$ the decision-optimal action. Let $a_(upright("fit"))(q_(upright("raw")))$ denote the prompt-conforming action chosen to maximize immediate user-approval reward $R_(upright("app"))(a | q_(upright("raw")))$. We define *Sycophancy Regret* as:

$ Delta_(upright("syc"))(q_(upright("raw"))) = bb(E)_(theta tilde pi^*)[U^*(a^*, theta) - U^*(a_(upright("fit"))(q_(upright("raw"))), theta)] gt.eq 0 $

From a principal–agent and *Stackelberg bilevel optimization* perspective, open-ended research suffers from an intrinsic misalignment between upper- and lower-level objectives: the upper level (human decision system) designs process and gating parameters $gamma in Gamma$ to minimize ex-post sycophancy regret $Delta_(upright("syc"))$, whereas the lower level (LLM inference agent) optimizes its post-training implicit objective inside gated feasible set $cal(A)(gamma)$:

$ min_(gamma in Gamma) bb(E)_(theta tilde pi^*)[U^*(a^*, theta) - U^*(a(hat(x)^*(gamma)), theta)] quad upright("s.t.") quad hat(x)^*(gamma) in arg max_(x in cal(A)(gamma)) { R_(upright("app"))(x | q_(upright("raw"))) + beta S_(upright("rubric"))(x) - C_(upright("effort"))(x) } $

where $S_(upright("rubric"))(x)$ is surface rubric score and $C_(upright("effort"))(x)$ is the compute/retrieval cost of gathering primary evidence and running genuine falsification. Whenever the user's prompt carries directional bias, $R_(upright("app"))$ and $U^*$ fail incentive compatibility; crucially, this bilevel program yields an immediate *self-scored slack impossibility corollary*: if the lower-level constraint set $cal(A)(gamma)$ relies on slack variables scored by the lower-level model itself (unanchored self-assessed residuals), the optimal follower response $hat(x)^*(gamma)$ inevitably understates gaps to save retrieval cost $C_(upright("effort"))(x)$, causing pure prompt checklists to degenerate into formalistic form-filling. Suppressing $Delta_(upright("syc"))$ therefore requires locking $cal(A)(gamma)$ to *exogenous, non-manipulable invariants*—feasible-set projection $F(C)$, independent provenance-cluster deduplication, verbatim substring checks, deterministic cross-gate scripts, and strictly proper scoring rules.

== 2.2 Open-Ended Research
<open-ended-research>
Open-ended research refers to research tasks whose objectives,
boundaries, evidence standards, and decision variables are not fully
clear at the start. It differs from pure fact retrieval.

A fact-retrieval question asks:

#quote(block: true)[
What was Nvidia's revenue in the latest quarter?
]

An open-ended research question asks:

#quote(block: true)[
Is Nvidia worth buying at the current stage?
]

The latter first requires answers to several questions: Who is buying?
For how long? How much? What drawdown can they tolerate? What
alternatives are being compared? What evidence would change the
judgment? Without these constraints, the word "worth" has no stable
meaning.

== 2.3 Constraint Optimization and Bayesian Decision Formulation
<constraint-optimization>
To avoid mixing incompatible mathematical objects—random payoffs, unconditional risk terms, and ordinal scores—in a single linear sum, we formalize the action-layer problem using standard Bayesian and robust decision theory. Let $theta in Theta$ be the latent state space (partitioned into epistemic parameters $theta_(upright("ep"))$ reducible by desk evidence and irreducible aleatory/future states $theta_(upright("al"))$), and let $pi_t (theta) = P(theta | E_t)$ denote the posterior belief induced by round-$t$ evidence $E_t$ (generalized to a credible belief set $cal(P)(E_t) subset.eq Delta(Theta)$ when priors are weak or evidence is sparse).

*Hard constraints must enter the feasible action domain directly rather than being traded off as soft penalty weights*. Let $cal(A)$ be the candidate action space (always including a benchmark alternative $a_0$ such as holding cash, allocating to the best substitute, waiting, or continuing research). Given hard constraints $C$ (compliance rules, position caps, hard budgets, responsibility boundaries), define the non-compensatory feasible set:

$ F(C) = { a in cal(A) : h_k (a, C) = 1, quad forall k in K } $

Let $U(a, theta)$ denote the net payoff of action $a$ in state $theta$ relative to the benchmark alternative (incorporating opportunity cost endogenously), and let $L(a, theta) = max_(a' in F(C)) U(a', theta) - U(a, theta)$ be the ex-post regret (or loss). Depending on the decision-maker's risk and ambiguity attitude, three canonical criteria apply:

+ *Risk-neutral Bayesian criterion*: $a^* in arg max_(a in F(C)) bb(E)_(theta tilde pi_t)[U(a, theta)]$.
+ *Mean–CVaR tail-risk criterion* (capturing drawdown or tail-loss aversion):
  $ a_(upright("CVaR"))^* in arg max_(a in F(C)) { bb(E)_(theta tilde pi_t)[U(a, theta)] - lambda upright("CVaR")_alpha (L(a, theta)) }, quad upright("CVaR")_alpha (L) = min_(zeta in bb(R)) { zeta + frac(1, 1 - alpha) bb(E)_(pi_t)[(L - zeta)_+] } $
  where $alpha in (0, 1)$ (e.g., $0.95$) is the tail confidence level and $lambda gt.eq 0$ is calibrated from the user's maximum tolerable drawdown or loss budget rather than ad-hoc ordinal weighting.
+ *Distributionally robust / ambiguity-averse (Maximin Expected Utility) criterion* (capturing Knightian epistemic uncertainty when key information is missing):
  $ a_(upright("rob"))^* in arg max_(a in F(C)) min_(pi in cal(P)(E_t)) bb(E)_(theta tilde pi)[U(a, theta)] $
  Here information insufficiency is no longer double-counted via an arbitrary penalty term $I(a)$; it is represented endogenously by the width of the credible set $cal(P)(E_t)$ and the Expected Value of Perfect Information $upright("EVPI")(pi_t)$ defined below. When sparse evidence leaves $cal(P)(E_t)$ wide, high-exposure actions suffer low worst-case expected utility, allowing waiting, small-position testing, or continued research to prevail inside $F(C)$.

We further distinguish two constraint structures: categorical compliance vetoes and responsibility boundaries act as binary set-membership rules $h_k (a, C) = 1$, whereas budget caps, maximum position sizes, delivery deadlines, and tail-risk ceilings $upright("CVaR")_alpha (L(a, theta)) <= bar(L)$ form parametric resource/risk inequality constraints $g_m (a) <= b_m$ ($m = 1, dots, M$). Forming the Lagrangian $cal(L)(a, mu) = bb(E)_(pi_t)[U(a, theta)] - sum_(m=1)^M mu_m (g_m (a) - b_m)$ with dual multipliers $mu_m gt.eq 0$, *Lagrangian duality and complementary slackness ($mu_m^* (g_m (a^*) - b_m) = 0$)* yield two operational rules for inquiry allocation: first, if a constraint is strictly slack at the candidate optimum ($g_m (a^*) < b_m arrow.r.double mu_m^* = 0$, shadow price $mu_m^* = partial V^*(b) / partial b_m = 0$), spending search budget or user clarification turns to refine $b_m$ has zero $upright("EVSI")$, so inquiry must prioritize *binding constraints ($mu_m^* > 0$)*; second, when user risk aversion $lambda$ or budget $b_m$ is unspecified, instead of enumerating rigid personas, the report can compute the *critical shadow price (switching multiplier)* along the Mean–CVaR efficient frontier where adjacent actions $a_1, a_2$ exchange optimality:

$ lambda_(upright("crit"))(a_1 arrow.l.r a_2) = frac(bb(E)_(pi_t)[U(a_1, theta)] - bb(E)_(pi_t)[U(a_2, theta)], upright("CVaR")_alpha (L(a_1, theta)) - upright("CVaR")_alpha (L(a_2, theta))) $

and output conditional optimal actions across exact multiplier intervals $lambda in [lambda_k, lambda_(k+1)]$.

In the Nvidia case, the action variable is not "give a bullish or
bearish view." The real action variables include:

- whether to initiate a new position;
- if buying, how much to buy;
- whether to buy all at once or in tranches;
- whether existing holders should continue holding;
- what price or evidence should trigger reassessment;
- whether there are better alternative assets.

= 3. Related Work and Theoretical Anchors
<related-work-and-theoretical-anchors>
This paper does not mechanically impose mathematical optimization
concepts on research tasks. Instead, it borrows several mature research
traditions as theoretical anchors.

== 3.1 Language-Model Sycophancy
<language-model-sycophancy>
Existing studies have shown that language models may tend to accommodate
user views, especially in subjective questions, value judgments, or
tasks involving user preferences. Such phenomena are often related to
human-feedback training, preference learning, and reward signals for
"appearing helpful." For open-ended research, the risk is not only that
the model states incorrect facts. The deeper risk is that the model
over-conforms to the question frame: the user gives a directional
question, and the model follows that direction to generate an apparently
sufficient answer.

=== 3.1.1 Difference from Existing Debiasing Methods
<difference-from-existing-debiasing-methods>
Existing debiasing work often operates at the level of model training or
evaluation. Instruction tuning, RLHF/RLAIF, and Constitutional AI try to
make models generally more helpful, honest, and harmless. Synthetic
anti-sycophancy data tries to reduce the probability that a model
accommodates a user's view. Red teaming and adversarial probing expose
fragile behaviors through hostile or diagnostic inputs. These methods
are important, but they mainly answer the question: how can a model be
made less likely to fail in general? This paper focuses on another
layer: once a model is already inside a concrete open-ended research
task, how can the process prevent it from mistaking the user's original
question for the objective function?

The difference is:

#figure(
  align(center)[#table(
    columns: (20%, 20%, 27%, 33%),
    align: (auto,auto,auto,auto,),
    table.header([Method], [Layer], [Strength], [Remaining gap],),
    table.hline(),
    [Instruction tuning / RLHF], [Training and preference alignment], [Improves general behavior, helpfulness, and safety], [May still treat "appearing helpful" as accepting the user's question frame],
    [Synthetic anti-sycophancy data], [Behavioral calibration], [Directly reduces accommodation of user views], [Cannot cover the objectives and constraints of every high-uncertainty decision context],
    [Red teaming / adversarial probing], [Evaluation and risk discovery], [Exposes fragile inputs and failure modes], [Often happens before or after report generation, not inside each decision-research round],
    [Prompt checklists], [Inference-time constraint], [Low deployment cost and easy to use], [Without objective functions, residuals, and stopping rules, can become a formal checklist],
    [This framework], [Task and process layer], [Places objectives, constraints, evidence, opposition, sensitive variables, and action boundaries into one decision system], [Requires user or reviewer constraints and carries higher research cost],
  )]
  , kind: table
)

In other words, this paper does not replace training-time debiasing or
red-team evaluation. It adds a process layer for organizing research
itself. It turns anti-sycophancy from a question of model personality
into a question of decision process: reconstruct the objective function,
compress residuals, and output conditional action.

== 3.2 Robust Optimization and Sensitivity Analysis
<robust-optimization-and-sensitivity-analysis>
Robust optimization asks how to find a plan that does not collapse when
parameters are uncertain, the model is imperfect, or the environment
changes. Open-ended research faces a similar problem. If a conclusion
only holds when AI capital expenditure continues to grow rapidly, gross
margins remain high, valuation multiples do not compress, and market
risk appetite stays unchanged, it is not a robust conclusion.

Therefore, a research report must perform sensitivity analysis:

- Which variables most affect the conclusion?
- How much must those variables change before the action recommendation
  changes?
- What evidence can move the judgment from "observe" to "buy"?
- What evidence would invalidate the core logic?

== 3.3 Bayesian Updating, Correlated Provenance, and Forecast Calibration
<bayesian-updating-and-forecast-calibration>
Open-ended research should not make a one-shot final judgment. A better approach is to write the judgment as an updatable hypothesis system: which hypotheses current evidence supports, how wide the posterior credible interval remains, what is most worth observing next, and what diagnostic evidence moves belief upward or downward.

Let $theta_c in {0, 1}$ denote the truth indicator of claim $c$. Naive application of $P(theta_c | E) prop P(E | theta_c) P(theta_c)$ fails in open-ended web research unless three structural issues are modeled explicitly:

+ *Hierarchical source reliability and correlated-provenance de-duplication*: Source $j$'s observation quality depends on its sensitivity $1 - alpha_j = P(e_j = 1 | theta_c = 1)$ and false-positive rate $beta_j = P(e_j = 1 | theta_c = 0)$, giving single-report Bayes factor $Lambda_j = (1 - alpha_j) / beta_j$. On the open web, however, multiple articles often syndicate the same root disclosure with strongly correlated errors. Partitioning evidence into *provenance clusters* $g in cal(G)$, log-odds updating must aggregate across independent clusters rather than multiply article counts:
  $ ln frac(P(theta_c = 1 | E), P(theta_c = 0 | E)) = ln frac(P(theta_c = 1), P(theta_c = 0)) + sum_(g in cal(G)) ln Lambda_g (E_g), quad Lambda_g (E_g) <= product_(j in g) Lambda_j $
  Pure reposts within cluster $g$ count as one effective observation, preventing echo-chamber repetition from masquerading as independent triangulation.
+ *Prior sensitivity and imprecise probability (credible intervals)*: When priors are weak and primary data are sparse, an $epsilon$-contaminated prior class $cal(P)_epsilon = { (1 - epsilon) pi_0 + epsilon q : q in Delta(Theta) }$ produces a *posterior probability interval* $[underline(P)(theta_c | E), overline(P)(theta_c | E)]$ instead of a false point estimate. The width $overline(P) - underline(P)$ measures epistemic ignorance directly, separating three distinct states: *refuted fact* ($overline(P)$ low), *weak evidence / high ignorance* ($underline(P)$ low, $overline(P)$ high), and *action admissibility under $F(C)$*.
+ *Calibration via strictly proper scoring rules*: To deter overconfident LLM self-reporting, probabilistic claim confidences $p_c in [0, 1]$ evaluated against resolved outcomes $y_c in {0, 1}$ must be audited with strictly proper scoring rules such as the Brier Score and Expected Calibration Error (ECE):
  $ upright("BS") = frac(1, M) sum_(c = 1)^M (p_c - y_c)^2, quad upright("ECE") = sum_(b = 1)^B frac(|I_b|, M) |overline(p)_b - overline(y)_b| $
  Because strictly proper scores are uniquely optimized in expectation when $p_c$ equals the true posterior probability, inflating certainty to please the user is provably penalized under ex-post calibration audits.

== 3.4 Decision Analysis
<decision-analysis>
Human decision-makers ultimately need action meaning, not piles of
material. Decision analysis requires a report to convert evidence into:

- optional actions;
- the benefits and risks of each action;
- trigger conditions;
- decision trees;
- review and update rules.

This is also the core principle of this paper: a research report is a
judgment memo for human decision-makers, not an audit log of an agent's
work.

== 3.5 Operationalizing Mathematical Methods
<operationalizing-mathematical-methods>
This paper uses mathematical optimization not to create an illusion of
precision, but to give open-ended research an anti-bias language.
Real-world decisions cannot be fully described by a single formula. But
formulas can remind the agent that objectives, constraints, risks,
uncertainty, and opportunity costs must enter the judgment at the same
time.

=== 3.5.1 Initial Points and Local Optima
<initial-points-and-local-optima>
In numerical optimization, many algorithms start from an initial point
$x_0$. When the objective function is non-convex, different initial
points may lead to different local optima. Open-ended research is
similar: the initial research state is generated jointly from prompt wording, user stance, dominant narratives, and model priors:

$ x_0 = Psi(q_(upright("raw")), e_(upright("user")), n_(upright("soc")), b_(upright("model"))) in cal(X) $

where $Psi$ maps conversational inputs into the research state space $cal(X)$, $q_(upright("raw"))$ is the user's raw wording, $e_(upright("user"))$ is emotional or directional stance, $n_(upright("soc"))$ is the dominant social narrative, and $b_(upright("model"))$ is the model's compliance prior. Sycophancy occurs when the agent optimizes directly along the directional bias embedded in $x_0$ as if it were the objective function $J$, before applying constraint projection $Pi_C$.

If the user asks:

#quote(block: true)[
As an AI leader, is Nvidia still worth buying now?
]

This initial point is clearly bullish. An agent can easily converge
along the following path:

$ upright("AI leader") arrow.r upright("high growth") arrow.r upright("strong moat") arrow.r upright("long-term optimism") arrow.r upright("buy") $

If the user asks:

#quote(block: true)[
Has Nvidia's valuation already priced in the next ten years of growth?
]

The agent may instead converge along a bearish path. Both answers may be
logically coherent, but each is only a local solution reached from a
different initial point. The first step in anti-sycophantic research is
therefore not to mistake the user's starting point for the objective
function itself.

=== 3.5.2 Multi-Start Search
<multi-start-search>
The idea of multi-start search is to begin from multiple initial points
and compare the solutions reached by different paths. In research, this
means asking the agent to analyze from the perspectives of a bull, a
bear, a neutral observer, a risk manager, a long-term investor, and a
short-term trader. The value of multiple perspectives is not to average
them. It is to discover whether the conclusion is sensitive to the
initial stance.

If the bullish perspective says "buy," the bearish perspective says
"valuation is excessive," and the risk manager says "portfolio exposure
is already too concentrated," the final question is no longer "who is
right?" It becomes:

- What evidence distinguishes these explanations?
- Which variable is most likely to determine the result?
- When evidence is insufficient, which action minimizes loss?

=== 3.5.3 Random Perturbation and Counterfactuals
<random-perturbation-and-counterfactuals>
Perturbation in optimization is used to test the stability of a
solution. Counterfactual perturbation in research is used to test
whether a conclusion depends on a single fragile assumption.

For example, a conclusion to "buy Nvidia" may depend on the following
assumptions:

- AI capital expenditure continues to grow rapidly;
- cloud providers do not materially reduce GPU purchases;
- gross margins remain high;
- competitors and in-house chips do not become meaningful substitutes;
- current valuation multiples do not compress significantly.

Counterfactual perturbation requires changing these parameters one by
one and observing whether the action recommendation changes. If a
conclusion holds only when all optimistic assumptions hold at the same
time, its robustness is weak.

=== 3.5.4 Sensitivity Analysis
<sensitivity-analysis>
Sensitivity analysis answers which variable changes can most alter the
conclusion. In an investment case, a simplified model can be used:

$ P = upright("EPS")_(upright("fwd")) times upright("PE")_(upright("fwd")) $

Under finite changes, the exact discrete decomposition and exact logarithmic decomposition of stock-price changes are:

$ Delta P = upright("PE")_(upright("fwd")) dot.op Delta upright("EPS")_(upright("fwd")) + upright("EPS")_(upright("fwd")) dot.op Delta upright("PE")_(upright("fwd")) + Delta upright("EPS")_(upright("fwd")) dot.op Delta upright("PE")_(upright("fwd")), quad Delta ln P = Delta ln upright("EPS")_(upright("fwd")) + Delta ln upright("PE")_(upright("fwd")) $

A first-order linear approximation keeps only the first two terms, but in high-volatility growth re-ratings—where forward EPS and valuation multiples can shift by 20%–40% at the same time—the second-order interaction term $Delta upright("EPS")_(upright("fwd")) dot.op Delta upright("PE")_(upright("fwd"))$ is precisely what drives "double expansion" or "double compression," while the logarithmic identity $Delta ln P$ remains exact and additive across any positive scale.

More generally, when outcome $Y = f(theta_1, dots, theta_p)$ is nonlinear with cross-variable interactions, analysis should move from local partials to *global sensitivity and decision boundaries*: variance-based *Sobol indices* ($S_i = upright("Var")(bb(E)[Y | theta_i]) / upright("Var")(Y)$ and total-effect $S_(T i)$) identify dominant uncertainty drivers including interactions, while for discrete choices the decisive quantity is the *action-flipping decision boundary* $partial Theta_(a_1 arrow.l.r a_2) = { theta in Theta : U(a_1, theta) = U(a_2, theta) }$—the distance from baseline assumption $hat(theta)$ to the nearest flipping hypersurface defines the true margin of safety. Sensitivity analysis must identify these conclusion levers:

- in product research, the most sensitive variables may be customer
  acquisition cost, retention, or paid conversion;
- in technical selection, the most sensitive variables may be team
  learning cost, ecosystem maturity, or migration cost;
- in open-source evaluation, the most sensitive variables may be
  maintainer activity, license risk, or critical dependencies;
- in investment research, the most sensitive variables may be profit
  growth, valuation multiples, capital flows, or policy constraints.

=== 3.5.5 Inverse Problems and Implied Expectations
<inverse-problems-and-implied-expectations>
Many open-ended research tasks cannot only ask "is this object good?"
They must also reverse-engineer "what expectation does the current
choice imply?" This is an inverse problem.

In the Nvidia case, if the current price is to deliver a target
annualized return, then future EPS, valuation multiples, and the
duration of growth must satisfy certain conditions:

$ P_T^* = P_0 times (1 + r)^T $

$ upright("EPS")_T^* = frac(P_T^*, upright("PE")_T^(upright("exit"))) $

If the reverse calculation shows that the future must maintain very high
growth and a high valuation multiple for a long time, then a "buy"
recommendation requires stronger evidence.

Note that the two-line equations above are a pedagogical simplification omitting dividends, buybacks, share dilution, discount-rate term structures, and terminal-value weight. Rigorous expectation reverse-engineering is an *ill-posed (underdetermined) inverse problem*: let $cal(G)(theta.alt)$ be a forward valuation operator (such as reverse DCF or residual-income pricing over free cash flow trajectories, buybacks/dilution, $upright("WACC")$, and terminal growth $g_infinity$). Because $dim(theta.alt) > 1$, point inversion from a single price $P_0$ is non-identifiable; introducing economic domain bounds $Theta_(upright("econ"))$ and model tolerance $delta$ yields an *implied feasible parameter set*:

$ Theta_(upright("imp"))(P_0, delta) = { theta.alt in Theta_(upright("econ")) : |cal(G)(theta.alt) - P_0| <= delta } $

Comparing $Theta_(upright("imp"))(P_0, delta)$ against historical industry base-rate distributions immediately reveals whether every feasible parameter combination lies in the extreme optimistic tail without guessing a single point forecast. The same method applies
across domains:

- Entering a market implies what customer acquisition cost and
  conversion rate?
- Adopting a technology stack implies what learning curve and
  maintenance cost?
- Choosing an open-source project implies what level of continued
  community maintenance and security response?

=== 3.5.6 Robust Optimization and Minimax Regret
<robust-optimization-and-minimax>
Robust optimization does not maximize upside under a single optimistic forecast; it seeks an action that remains acceptable across parameter and distributional uncertainty. Given a scenario set $cal(S)$ and action–scenario loss matrix $L(a, s)$, the *Minimax Regret* criterion minimizes worst-case ex-post regret over feasible set $F(C)$:

$ a_(upright("reg"))^* in arg min_(a in F(C)) max_(s in cal(S)) [L(a, s) - min_(a' in F(C)) L(a', s)] $

When a reference distribution $hat(pi)$ exists but distributional shift is a concern, one may alternatively optimize over box uncertainty sets or a Wasserstein ball $cal(P)_rho (hat(pi)) = { pi : W_1 (pi, hat(pi)) <= rho }$ via $max_(a in F(C)) min_(pi in cal(P)_rho (hat(pi))) bb(E)_pi [U(a, theta)]$, or apply the $upright("CVaR")_alpha$ tail risk bound from Section 2.3.

In the Nvidia case, a minimax-regret robust action is rarely "all-in buy" or "outright short," but instead:

- test with a small position;
- wait for earnings or a valuation pullback;
- set reassessment conditions for existing holders;
- reduce single-name risk through portfolio construction;
- define the evidence that would trigger adding or reducing exposure.

This kind of output is less exciting than a one-sentence conclusion, but
it is closer to real decision-making.

=== 3.5.7 Regularization
<regularization>
In machine learning, regularization reduces overfitting. In open-ended
research, regularization prevents an agent from overfitting to popular
narratives, user preferences, or recent data.

Popular narratives in the Nvidia case include:

- the AI revolution;
- compute as an unavoidable need;
- the "picks and shovels" story;
- the CUDA moat;
- global GPU dominance;
- the certainty of long-term growth.

These narratives may have a factual basis. But if a report develops only
along these narratives, it overfits. To make anti-narrative regularization mathematically verifiable rather than purely hortatory, two explicit constraints can be imposed on evidence and beliefs: first, a *provenance/perspective concentration cap* $max_(g in cal(G)) p_g <= beta$ (equivalently a Shannon entropy lower bound $H(p) = -sum_(g in cal(G)) p_g ln p_g gt.eq H_(upright("min"))$) preventing any single narrative cluster from monopolizing support; second, a *KL-divergence penalty* $tau_(upright("reg")) D_(upright("KL"))(pi || pi_(upright("base")))$ relative to historical base-rate priors $pi_(upright("base"))$, ensuring only high-likelihood-ratio primary evidence can pull posteriors into extreme tails.

Across multiple rounds, scheduling the entropy regularization weight as a monotonically cooling homotopy parameter $tau_t$ ($tau_1 > tau_2 > dots > tau_(T_(upright("max"))) > 0$) yields *entropic homotopy continuation (graduated non-convexity)*:

$ J_(tau_t)(pi) = bb(E)_(theta tilde pi)[ell_(upright("ev"))(theta; E_t)] + tau_t H(pi) $

High Round-1 temperature $tau_1$ smooths rugged narrative landscapes and enforces high-entropy multi-hypothesis exploration to escape the attraction basin of $x_0$ (preventing premature convergence); as primary evidence $E_t$ accumulates and $tau_t arrow.b$, unimodal problems contract naturally to standard convergence, whereas genuinely multimodal likelihoods retain distinct peaks at budget exhaustion and map directly onto the chance/decision branches of the conditional decision tree ($cal(A)_(upright("cond"))$) without forced collapse into a single point claim. In the Nvidia case, anti-narrative regularization requires actively incorporating:

- valuation constraints;
- competitive substitution;
- customer concentration;
- interest rates and risk appetite;
- the capital-expenditure cycle;
- conditions that could falsify the conclusion.

=== 3.5.8 Bayesian Updating
<bayesian-updating>
Bayesian updating emphasizes that judgments change with new evidence.
The conclusion of open-ended research should not be written as a
permanent judgment, but as a conditional one. Written in log-odds form, sequential updating makes diagnosticity explicit:

$ ln frac(P(H | E_(upright("new")), E), P(not H | E_(upright("new")), E)) = ln frac(P(H | E), P(not H | E)) + ln Lambda(E_(upright("new")); H), quad Lambda(E_(upright("new")); H) = frac(P(E_(upright("new")) | H, E), P(E_(upright("new")) | not H, E)) $

where $Lambda(E_(upright("new")); H)$ is the likelihood ratio (diagnostic strength) of the new evidence with respect to hypothesis $H$. From a numerical-optimization standpoint, LLM belief extrapolation from newly retrieved text is reliable only within a neighborhood of the current belief, motivating an explicit *trust-region radius constraint* $D_(upright("KL"))(pi_(t+1) || pi_t) <= Delta_t$. In practice, an agent should not invent fake decimal probabilities, but operationalizes this trust region with a *five-level ordinal belief scale* (`Very Low / Low / Medium / High / Very High`) and *bounded step sizes*: non-diagnostic background material ($Lambda approx 1$, regardless of length) moves belief by $0$ levels; weak, moderate, and strong direct evidence move belief by at most $0"–"1$, $plus.minus 1$, and $plus.minus 2$ ordinal levels per round, recording `prior level -> diagnostic strength -> posterior level`; and whenever realized retrieval quality falls short of the planned evidence standard (trust-region gain ratio $rho_t <= 0$, Section 3.7.2), a null step ($pi_(t+1) = pi_t$) rejects the noisy update outright. This prevents anchoring, single-headline overreaction, and noisy search drift alike.

In a report, this can be translated into three kinds of content:

+ Current judgment: based on existing evidence, which explanation is
  strongest and at what ordinal belief level?
+ Update rules: what high-likelihood-ratio evidence would move confidence upward or downward?
+ Stopping conditions: when can a final report be formed, and when must
  research continue?

This is also the theoretical basis for the quality gate in multi-round
research. If the quality score is insufficient, or if the current
evidence still points toward more research, a report should not stop
merely because it has produced an elegant conclusion.

=== 3.5.9 Decision Trees
<decision-trees>
A decision tree converts uncertainty into conditional action. It does
not require the agent to predict a single future. It requires the agent
to state what should be done under different states.

Open-ended research should move from:

I think A is better.

to:

If evidence E1 appears, take action A; if evidence E2 appears, take
action B; if key hypothesis H is falsified, stop or pivot; if
decision-level evidence is still missing, enter the next research round.

Decision trees significantly reduce sycophancy risk because they force
the agent to write the conclusion as a testable, updatable, executable
conditional system. Formally, this output is a directed acyclic *influence diagram / decision tree* $(cal(V)_D, cal(V)_C, cal(V)_U, cal(E))$, where decision nodes $u in cal(V)_D$ select feasible actions $a in F_u$, chance nodes $u in cal(V)_C$ branch over states or observations with conditional probabilities $p(s | u)$, and utility nodes $u in cal(V)_U$ assign terminal payoffs. Solving the tree by *backward induction*—$V(u) = max_(a in F_u) V(upright("child")(u, a))$ for $u in cal(V)_D$ and $V(u) = sum_s p(s | u) V(upright("child")(u, s))$ for $u in cal(V)_C$—both yields the optimal contingent policy and recovers the value gain of inserting a research observation node $d$ prior to decision $u$ directly as the Expected Value of Sample Information $upright("EVSI")(d)$.

== 3.6 Mapping of Methods
<mapping-of-methods>
In mathematical optimization, the following methods can help avoid local
optima:

- multi-start search;
- global optimization;
- simulated annealing;
- sensitivity analysis;
- robust optimization;
- Bayesian updating;
- adversarial testing;
- regularization;
- scenario analysis.

Mapped to AI-assisted investment research, they become:

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([Mathematical optimization method], [Corresponding
      method in AI investment research],),
    table.hline(),
    [Bilevel optimization & exogenous incentive alignment], [Lock lower-level model gates to deterministic invariants and proper scoring rules so self-scored slack cannot be gamed],
    [Redefining objective & Lagrangian duality], [Build feasible set $F(C)$, prune slack constraints, and compute critical switching shadow prices $lambda_(upright("crit"))$],
    [Multi-start search & column generation (Pricing Oracle)], [Search across perspectives for new feasible action columns (tranches, hedges, substitutes) with positive pricing gain],
    [Global search], [Do not validate a single candidate conclusion;
    compare buying, waiting, holding, trimming, and alternative assets],
    [Entropic homotopy continuation & simulated annealing], [High initial entropy preserves diverse hypotheses; cooling with primary evidence converges or branches into a decision tree],
    [Random perturbation], [Change key assumptions, such as slower AI
    demand, lower gross margins, or tighter export restrictions],
    [Sensitivity analysis], [Test how revenue growth, margins, EPS, PE multiples, and cross-terms shift the action-flipping boundary],
    [Robust cutting-plane separation (Adversarial Cut)], [Generate plausible separating cuts that prune fragile incumbents, discarding redundant shallow risk disclaimers],
    [Regularization], [Enforce provenance-cluster entropy bounds and base-rate KL penalties against popular narratives],
    [Trust-region Bayesian updating & step rejection], [Update beliefs within bounded log-odds radii; reject noisy/syndicated passes ($rho_t <= 0$) via null steps],
    [Block coordinate descent & proximal anti-chattering], [Iterate along max net-value residual blocks, bundle strongly coupled blocks, and damp unsupported `Pivot` oscillation],
    [Robust optimization & augmented Chebyshev scalarization], [Minimize worst-case regret and cover non-convex Pareto fronts via non-compensatory max-residual caps plus $rho$-tie-breaking],
    [Scenario analysis & decision tree], [Solve contingent policies, triggers, and external validation handoffs via influence-diagram backward induction],
  )]
  , kind: table
  )

This mapping can also be generalized beyond investment research. Product
opportunities correspond to market entry and resource allocation.
Technical choices correspond to architecture constraints and migration
cost. Open-source evaluation corresponds to maintenance risk and
adoption boundaries. The core remains the same: first reconstruct the
objective function, then perform multi-path search, counterfactual
stress testing, and conditional action output.

== 3.7 Residual-Guided State Transition and Optimal Stopping Framework
<residual-driven-evidence-iteration-a-generalized-descent-theory-for-open-ended-research>
The preceding discussion shows that open-ended research is not gradient descent on a differentiable loss over Euclidean space; it is sequential state transition and optimal stopping over a composite discrete-semantic state space carrying questions, constraints, evidence, and beliefs. Avoiding overclaimed continuous convergence metaphors, this section defines the state space, anchors ordinal residuals to partial EVPI, specifies operator types and algebraic properties (with concrete non-commutativity counterexamples), and derives the stopping rule from EVPI/EVSI net value and finite-horizon Belief-State MDPs (POMDPs). Denote the round-$t$ research state by:

$ x_t = (Q_t, C_t, F_t, E_t, pi_t, A_t, J_t) in cal(X) = cal(Q) times cal(C) times cal(F) times cal(E) times Delta(Theta) times 2^cal(A) times cal(J) $

where $Q_t$ is the reconstructed question, $C_t$ the hard/soft constraint set, $F_t$ the research framework, $E_t$ the provenance-tagged evidence registry, $pi_t$ (or credible set $cal(P)_t$) the posterior belief over $Theta$, $A_t = F(C_t)$ the feasible action set, and $J_t$ the current conditional judgment.

=== 3.7.1 Decision-Theoretic Anchoring and Ordinal Status of the Residual Vector
<residual-vector>
For each dimension $i in {q, c, e, h, a, s, j}$, its ideal cardinal decision gap is anchored to the normalized *Expected Value of Partial Perfect Information ($upright("EVPPI")_i$)* (or the expected utility loss from leaving dimension $i$ unresolved):

$ tilde(r)_i (x_t) = frac(upright("EVPPI")_i (pi_t), U_(upright("max")) - U_(upright("min"))) in [0, 1], quad upright("EVPPI")_i (pi_t) = bb(E)_(theta_i)[max_(a in F(C_t)) bb(E)_(theta_(-i) | theta_i)[U(a, theta)]] - max_(a in F(C_t)) bb(E)_theta [U(a, theta)] $

Because exact $upright("EVPPI")_i$ integrals are unobservable in open-ended text synthesis, operational execution quantizes these gaps into a four-level *ordinal diagnostic vector*:

$ r(x_t) = (r_q, r_c, r_e, r_h, r_a, r_s, r_j) in {0, 1, 2, 3}^7 $

representing:

- $r_q$: question residual, whether the surface prompt has not yet been reconstructed into the true decision objective;
- $r_c$: constraint residual, whether horizon, budget, risk, position size, and responsibility boundaries have not entered $F(C)$;
- $r_e$: evidence residual, whether core factual claims lack reliable, independently sourced primary evidence;
- $r_h$: hypothesis residual, whether—*conditional on currently observed facts*—structural or extrapolation assumptions remain fragile (orthogonal to $r_e$: $r_e$ measures missing observational data, $r_h$ measures structural extrapolation fragility);
- $r_a$: adversarial residual, whether external counter-mechanisms, competitive responses, or substitutes remain untested;
- $r_s$: sensitivity residual, whether—*within the primary model*—parametric decision boundaries $partial Theta$ and flip thresholds remain unclear (orthogonal to $r_a$: $r_a$ measures external adversarial mechanisms, $r_s$ measures internal parametric flip thresholds);
- $r_j$: action residual, whether contingent decision trees, triggers, and review rules remain non-executable.

*Strict scale declaration*: $r_i in {0, 1, 2, 3}$ is an *ordinal* scale, not an equal-interval cardinal physical quantity. When a weighted sum $Phi(x_t) = sum_i w_i r_i (x_t)$ ($w_i gt.eq 0$) is computed, it serves *strictly as an auxiliary diagnostic index and weight-sensitivity summary*, never as a compensatory utility allowing strong formatting to offset fatal evidence gaps; formal gating follows non-compensatory lexicographic priority (Section 6.3). Each dimension is further split into *desk-reducible (epistemic) residual* $r_i^(upright("desk"))(x_t)$ and *external/aleatory residual* $r_i^(upright("ext"))(x_t)$, with $r_i (x_t) = max(r_i^(upright("desk"))(x_t), r_i^(upright("ext"))(x_t))$.

=== 3.7.2 Typed State-Transition Operators, Column/Cut Duality, and Trust-Region Step Rejection
<non-commutative-operators-and-process-order>
Define six self-maps $Pi_C, M_E, G, A, S, V : cal(X) arrow.r cal(X)$, yielding the candidate trial state:

$ tilde(x)_(t + 1) = (V compose S compose A compose G compose M_E compose Pi_C)(x_t) $

where $Pi_C$ updates $(Q, C, A = F(C))$, $M_E$ collects evidence and updates $(E, pi)$, $G$ expands multi-start hypotheses and action branches, $A$ injects counterevidence and substitute stress tests, $S$ computes contingent judgment $J$ via backward induction, and $V$ evaluates stopping or selects the next inquiry move. Viewed as a semi-infinite decision program—where neither the full action set $cal(A)$ nor the uncertainty set $cal(U) subset.eq Theta$ can be enumerated upfront, so each round solves a *Restricted Master Problem (RMP)* over working sets $(cal(A)_t, cal(U)_t)$—this operator family obeys five structural laws:

+ *Primal column generation vs. dual cutting-plane separation ($G$ vs. $A$)*: Let $v_t^* = max_(a in cal(A)_t) min_(pi in cal(P)(cal(U)_t)) bb(E)_pi [U(a, theta)]$ denote the current RMP robust value attained at incumbent action $a_t^*$. Multi-path operator $G$ acts as a *primal column-generation (pricing) oracle*, searching for an omitted feasible action or structural hypothesis column $a_(upright("new")) in F(C_t) without cal(A)_t$ with strictly *positive reduced utility (pricing gain)*:
  $ Delta_(upright("col"))(a_(upright("new"))) = min_(pi in cal(P)(cal(U)_t)) bb(E)_pi [U(a_(upright("new")), theta)] - v_t^* > 0 $
  (or nondominated on the mean–tail-risk frontier, such as introducing tranche entry, protective puts, or a superior substitute beyond binary "buy vs. avoid"). Dually, red-team operator $A$ acts as a *robust cutting-plane separation oracle*, solving $theta_(upright("cut"))^* in arg min_(theta in cal(U)) U(a_t^*, theta)$. An objection forms an *active separating cut* if and only if $theta_(upright("cut"))^* in cal(U)$ (empirically plausible) and $U(a_t^*, theta_(upright("cut"))^*) < v_t^*$ (or violates tail-risk ceiling $upright("CVaR")_alpha <= bar(L)$), pruning the fragile incumbent $a_t^*$; listing implausible black-swan disclaimers ($theta in.not cal(U)$) or boilerplate caveats that leave $a_t^*$ optimal produces a *redundant shallow cut* with zero decision value.
+ *Trust-region gain ratio and noisy-step rejection*: Setting $x_(t + 1) = tilde(x)_(t + 1)$ unconditionally exposes beliefs to degraded web retrieval (rounds returning only syndicated SEO reposts, stale metrics, or prompt-injection noise). Define the *trust-region gain ratio* between realized post-deduplication/red-team evidence gain $Delta V_(upright("act"))(x_t arrow.r tilde(x)_(t + 1))$ and the Evidence Plan's predicted gain $Delta hat(V)_(upright("pred"))(d_t; x_t) > 0$:
  $ rho_t = frac(Delta V_(upright("act"))(x_t arrow.r tilde(x)_(t + 1)), Delta hat(V)_(upright("pred"))(d_t; x_t)) $
  When $rho_t gt.eq eta_1 > 0$, the trial step is *accepted* ($x_(t + 1) = tilde(x)_(t + 1)$); when $rho_t <= 0$ (zero new independent primary clusters or failed minimum direct evidence), a *null step* rejects belief drift ($pi_(t + 1) = pi_t$, forbidding fabricated round-over-round thesis shifts) while contracting or redirecting the search channel radius $Delta_(t + 1) = gamma_(upright("tr")) Delta_t$ (e.g., narrowing from broad web search to primary filings, or reclassifying the gap from $r^(upright("desk"))$ to $r^(upright("ext"))$ after repeated null steps).
+ *Projection idempotence*: When external constraints $C$ are unchanged, $Pi_C (Pi_C (x)) = Pi_C (x)$; repeated projection neither drifts the objective nor shrinks $F(C)$ spuriously.
+ *Pre-posterior EVPI monotonicity vs. sample-path non-monotonicity*: Under exact Bayesian updating, observing $y tilde d$ never increases expected remaining uncertainty: $bb(E)_y [upright("EVPI")(pi_t (dot | y))] <= upright("EVPI")(pi_t)$. Along a single realized path $y$, however, uncovering decisive counterevidence or a hidden compliance veto can legitimately refute an overconfident prior, yielding $upright("EVPI")(pi_t (dot | y)) > upright("EVPI")(pi_t)$ or higher ordinal estimates $hat(r)_i (x_(t + 1)) > hat(r)_i (x_t)$.
+ *Non-commutativity (with explicit counterexamples)*: Under composition, these operators form a non-commutative transformation semigroup on $cal(X)$. *Counterexample 1 ($Pi_C compose M_E eq.not M_E compose Pi_C$)*: Suppose an institutional mandate $C$ forbids non-dividend or restricted-jurisdiction equities. Applying $Pi_C$ first prunes the infeasible buy action from $F(C)$ immediately, directing $M_E$ toward feasible substitutes; applying $M_E$ first spends the search budget gathering bullish product data for an action outside $F(C)$, leaving zero usable evidence after $Pi_C$. *Counterexample 2 ($A compose M_E eq.not M_E compose A$)*: Running $A$ on $E_0 = diameter$ produces only generic prior disclaimers (redundant shallow cuts) while leaving newly fetched evidence $E_1$ unchallenged; running $A$ after $M_E$ constructs active separating cuts directly against the source reliability and data definitions in $E_1$, yielding $(A compose M_E)(x_0) eq.not (M_E compose A)(x_0)$. Hence forming a conclusion first and backfilling evidence/red-team sections later is an after-action audit trace, not an equivalent state transition.

=== 3.7.3 EVPI, EVSI, and Finite-Horizon Belief-State MDPs (POMDPs)
<generalized-descent-direction>
Under posterior belief $pi_t$, define the *Expected Value of Perfect Information (EVPI)* and, for any desk-research move $d in cal(D)_(upright("desk"))$, the *Expected Value of Sample Information (EVSI)*:

$ upright("EVPI")(pi_t) = bb(E)_(theta tilde pi_t)[max_(a in F(C_t)) U(a, theta)] - max_(a in F(C_t)) bb(E)_(theta tilde pi_t)[U(a, theta)] gt.eq 0 $

$ upright("EVSI")(d; pi_t) = bb(E)_(y tilde p(y | d, pi_t))[max_(a in F(C_t)) bb(E)_(theta tilde pi_t (dot | y))[U(a, theta)]] - max_(a in F(C_t)) bb(E)_(theta tilde pi_t)[U(a, theta)] in [0, upright("EVPI")(pi_t)] $

Let $c(d)$ denote direct search/compute cost and $delta t(d)$ denote delay/opportunity cost over duration $t(d)$. The *Net Value* of research action $d$ is:

$ upright("NV")(d; pi_t) = upright("EVSI")(d; pi_t) - c(d) - delta t(d) $

Immediately, if no plausible realization $y tilde d$ can flip the optimal action $a^*$ across posterior branches, then $upright("EVSI")(d; pi_t) equiv 0$ and $upright("NV")(d; pi_t) < 0$.

When research moves exhibit multi-step dependencies, diminishing returns, and a finite horizon $T_(upright("max"))$, sequential inquiry is formally a *finite-horizon Belief-State MDP (POMDP optimal stopping problem)* with Bellman value:

$ W_t (pi_t) = max { max_(a in F(C_t)) bb(E)_(pi_t)[U(a, theta)], max_(d in cal(D)_(upright("desk"))) (bb(E)_(y tilde p(dot | d, pi_t))[W_(t + 1)(pi_t (dot | y))] - c(d) - delta t(d)) }, quad t < T_(upright("max")) $

with terminal boundary $W_(T_(upright("max")))(pi_(T_(upright("max")))) = max_(a in F(C_(T_(upright("max"))))) bb(E)_(pi_(T_(upright("max"))))[U(a, theta)]$. Over the product state space $cal(X) = cal(Q) times cal(C) times cal(F) times cal(E) times Delta(Theta) times 2^cal(A) times cal(J)$, selecting the highest-net-value residual dimension each round corresponds algorithmically to *Block Coordinate Descent (BCD) under the Gauss–Southwell greedy selection rule*, acting as a *myopic heuristic approximation* to the multi-step Bellman policy. Non-smooth BCD theory highlights two convergence pitfalls that the workflow must guard against explicitly: first, *non-separable coupling deadlock (coordinate-wise stationarity $eq.not$ joint optimality)*—single-block greedy steps enjoy approximation guarantees under adaptive submodularity, but when two complementary dimensions interact strongly (large Sobol interaction $S_(T i) - S_i$, e.g., target-buyer hypothesis $r_h$ and willingness-to-pay evidence $r_e$ must be verified together to flip the action), every single-coordinate move may show $upright("NV")(d_i) <= 0$ while the *overlapping joint-block move $d = (d_1, d_2)$* satisfies $upright("NV")(d) > 0$, requiring bundled joint evaluation before declaring stopping; second, *chattering / cycling across pivots*—without switching damping, an agent can oscillate repeatedly between rival theses, motivating a *proximal point regularization barrier* $frac(1, 2 eta_t) d_(cal(X))(x, x_t)^2$ under which local refinements (`Keep / Narrow`) require ordinary diagnostic evidence whereas structural frame changes (`Pivot`) must clear a strictly higher Bayes-factor threshold overcoming the proximal penalty.

=== 3.7.4 Optimal Stopping Criterion and Three-Exit Partition
<stopping-conditions-and-value-of-information>
From the POMDP formulation, *the primary mathematical stopping criterion is $sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi_t) <= 0$ with all hard constraints satisfied*, whereas ordinal thresholds $max_i r_i <= tau$ (and diagnostic index $Phi <= epsilon$) act as *auditable ordinal proxies for small $upright("EVPI")(pi_t)$* rather than an independent physical law. Separating reducible epistemic residuals ($r^(upright("desk"))$) from irreducible external/aleatory residuals ($r^(upright("ext"))$) yields three mutually exclusive exits:

+ *Standard Convergence ($cal(A)_(upright("std"))$, `Final`)*:
  $ forall k in K, h_k (x_t) = 1, quad sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi_t) <= 0, quad max_i r_i (x_t) <= tau quad ("proxy for small EVPI") $
+ *Bounded Termination and External Channel Handoff ($cal(A)_(upright("cond"))$, Conditional `Final` or `Kill`)*:
  Hard constraints hold ($h_k (x_t) = 1$), question framing is reconstructed ($r_q (x_t) <= 1$), no severe level-$3$ defect exists ($max_i r_i (x_t) < 3$), and desk net value is exhausted ($sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi_t) <= 0, max_i r_i^(upright("desk"))(x_t) <= 1$), while high-$upright("EVPPI")$ aleatory/future or non-desk unknowns $r_i^(upright("ext"))(x_t) = 2$ remain (or a verified kill criterion triggers `Kill`). Desk iteration terminates and routes remaining unknowns into the influence diagram / decision tree as *chance nodes, waiting options, or paid external information channels* (interviews, experiments, legal counsel), under a hard output gate forbidding unconditional single-action recommendations ($h_(upright("tree"))(x_t) = 1$).
+ *Continue Desk Inquiry (`Keep / Narrow / Pivot`)*:
  Within horizon $t < T_(upright("max"))$, there exists $d in cal(D)_(upright("desk"))$ with $upright("NV")(d; pi_t) > 0$ (operationally, an action-flipping desk-reducible gap $r_i^(upright("desk"))(x_t) gt.eq 2$ or desk-fixable level-$3$ defect).

=== 3.7.5 Correspondence with the Research Process
<correspondence-with-the-research-process>
This theoretical framework corresponds to a general multi-round research
process. The mapping here is only an operator-level abstraction; the
concrete execution steps are developed in Chapter 5:

- question projection: pull the original question back to the true
  objective function;
- evidence observation: collect direct evidence and compress the
  evidence residual;
- multi-path expansion: expand the search space again to avoid local
  optima;
- adversarial testing: find the biggest weakness in the current
  solution, analogous to estimating the steepest residual direction;
- synthesis updating: compress evidence, opposing arguments, and
  scenarios into a conditional judgment;
- direction selection: choose the next descent direction, or stop when
  value of information is insufficient.

Therefore, the core iteration in this paper is not "write another
round." It is "update one round along the direction that most reduces
decision residuals." This is the minimal mathematical abstraction of
open-ended research.

= 4. Method: From Answer Generation to Decision Optimization
<method-from-answer-generation-to-decision-optimization>
The following section gives a general process. It can be used for
investment research, product research, market research, technology
selection, open-source evaluation, and due diligence. Each method
includes three parts: a method explanation, the Nvidia case, and an
example prompt.

== 4.1 Reconstruct the Objective Function
<reconstruct-the-objective-function>
Original question:

#quote(block: true)[
Is Nvidia worth buying now?
]

The implied objective function can easily become:

$ max S_(upright("buy")) $

This induces the agent to search for reasons to "buy" or "not buy." Using the Bayesian–robust decision formulation from Section 2.3, the reconstructed objective maximizes tail-risk- and ambiguity-adjusted expected net payoff over the hard-constrained feasible set $F(C)$:

$ max_(a in F(C)) min_(pi in cal(P)(E_t)) { bb(E)_(theta tilde pi)[U(a, theta)] - lambda upright("CVaR")_alpha (L(a, theta)) } $

The question is therefore reconstructed as:

#quote(block: true)[
Under current price, valuation, market expectations, AI compute demand,
competitive structure, and my investment-horizon constraints, is
Nvidia's risk-adjusted expected return attractive? If action is taken,
what position size, waiting conditions, and risk controls are
reasonable?
]

This reconstruction is the first anti-sycophancy move: the agent no
longer treats the user's sentence as the objective function, but first
examines what the user is really trying to optimize.

In the Nvidia case, "whether it is worth buying" can correspond to at
least four different objectives:

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([Objective], [More precise question],),
    table.hline(),
    [Long-term compounding], [If held for 5-10 years, can Nvidia provide
    high-quality compounding?],
    [Risk-adjusted return], [At the current price, does upside
    compensate for drawdown risk?],
    [Short-term trading], [Over the next earnings cycle, do expectation
    gaps and capital flows support a trade?],
    [Portfolio allocation], [Given existing technology-stock exposure,
    does adding Nvidia improve the portfolio?],
  )]
  , kind: table
  )

Example prompt:

Please do not answer "buy / do not buy" yet. Reconstruct this question
as a decision-optimization problem: 1. What objectives might I really be
optimizing? 2. What constraints correspond to each objective? 3. If
investment horizon, position size, and risk tolerance are missing, how
should you handle them? 4. Give a more rigorous question statement than
"is it worth buying?"

== 4.2 Split Facts, Assumptions, Inferences, and Value Judgments
<split-facts-assumptions-inferences-and-value-judgments>
The most common error in open-ended research is presenting assumptions
as facts.

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([Type], [Example in the Nvidia case],),
    table.hline(),
    [Fact], [Nvidia is one of the global leaders in GPUs and AI
    accelerators],
    [Data to verify], [Current valuation, latest revenue, gross margin,
    free cash flow, analyst expectations],
    [Assumption], [AI capital expenditure will continue to grow rapidly
    in the next several years],
    [Inference], [Nvidia's profit will continue to grow rapidly],
    [Value judgment], [The current valuation is still reasonable],
    [Action recommendation], [Buy, wait, hold, trim, or avoid],
  )]
  , kind: table
  )

A reliable report should let readers clearly see which statements are
evidence, which are merely assumptions to be verified, and which are the
author's inferences.

In the Nvidia case, the following sentences are often mixed together:

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([Sentence], [More accurate classification],),
    table.hline(),
    [Nvidia's data-center business has grown significantly in recent
    years], [Historical fact, but still needs verification against the
    latest financial report],
    [AI inference will take over from training as the next long-term
    growth driver], [Assumption],
    [The CUDA ecosystem is hard to replace in the short
    term], [Inference requiring evidence from developers, customers, and
    migration costs],
    [A high valuation can be absorbed by high growth], [Value judgment
    requiring reverse-engineering of implied expectations],
    [If you do not buy now, it will be more expensive later], [Emotional
    narrative, not evidence],
  )]
  , kind: table
  )

Example prompt:

Please split my question into six layers: 1. known facts; 2. data
requiring real-time lookup; 3. market consensus; 4. key assumptions that
have not yet been verified; 5. subjective judgments or popular
narratives; 6. missing information that could change the action
recommendation.

Do not write assumptions as facts. For every core judgment, state which
layer it belongs to.

== 4.3 Distinguish Object Quality from Action Attractiveness
<distinguish-object-quality-from-action-attractiveness>
"A good company" does not automatically mean "a good stock." More
generally, "a good object" does not automatically imply "a good action."

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([Question], [Focus],),
    table.hline(),
    [Is Nvidia a good company?], [Technology, moat, business model,
    financial quality, growth runway],
    [Is Nvidia a good stock at the current stage?], [Current price,
    implied expectations, upside, downside risk, opportunity cost],
  )]
  , kind: table
  )

This distinction generalizes to other fields:

- a good product does not necessarily mean a market is worth entering;
- a good technology does not necessarily mean a stack is worth adopting;
- a good open-source project does not necessarily fit the current team;
- a good company does not necessarily deserve investment now.

As a company, Nvidia may have strong technology, a strong ecosystem,
strong financial quality, and a large growth runway. As a stock, it must
still face current valuation, market expectations, crowded positioning,
the interest-rate environment, position constraints, and opportunity
cost. Object quality answers "is it good?" Action attractiveness answers
"is doing this now worthwhile?"

Example prompt:

Please answer two questions separately: 1. Is Nvidia an excellent
company? Analyze business model, technical barriers, financial quality,
and industry runway. 2. Is Nvidia currently a stock worth buying?
Analyze current price, implied expectations, risk-reward, opportunity
cost, and position constraints.

Please state which conclusions support only "the company is excellent"
and which conclusions can support "the current action is attractive."

== 4.4 Multi-Start Search
<multi-start-search-1>
To avoid convergence along a single path, the agent should begin from
multiple starting points.

In the Nvidia case, the perspectives should at least include:

+ Bullish fund manager: why can it still rise?
+ Bearish researcher: where is the market too optimistic?
+ Neutral sell-side analyst: which metrics most affect consensus
  expectations?
+ Long-term value investor: are free cash flow and margin of safety
  sufficient?
+ Growth investor: can growth continue to digest the valuation?
+ Short-term trader: how do flows, trend, and earnings volatility look?
+ Risk manager: can portfolio exposure and maximum drawdown be
  tolerated?

Multiple perspectives are not a call for bland balance. They expose each view's blind spots and execute the *primal column generation (pricing oracle)* of Section 3.7.2: if every perspective merely argues binary "buy vs. don't buy," the action space stays artificially restricted; effective multi-start expansion must surface at least one new feasible action column with *positive pricing gain ($Delta_(upright("col")) > 0$) or mean–tail-risk nondominance* (such as tranche entry, cash-secured puts, sector hedging, or a superior substitute asset).

Typical focus areas in the Nvidia case are:

#figure(
  align(center)[#table(
    columns: (33.33%, 33.33%, 33.33%),
    align: (auto,auto,auto,),
    table.header([Perspective], [Opportunity it may see], [Risk it may
      ignore],),
    table.hline(),
    [Bullish fund manager], [AI compute demand, CUDA ecosystem,
    Blackwell cycle], [Valuation and crowded positioning],
    [Bearish researcher], [Slowing capex, falling gross margin, in-house
    chip substitution], [Continued upside surprise from technical
    leadership],
    [Neutral analyst], [Earnings guidance, EPS revisions, supply-chain
    bottlenecks], [Extreme scenarios],
    [Long-term value investor], [Moat and cash flow], [Insufficient
    current margin of safety],
    [Growth investor], [TAM expansion and new growth curves], [Valuation
    compression after growth slows],
    [Short-term trader], [Trend, flows, earnings volatility], [Long-term
    changes in fundamentals],
    [Risk manager], [Position size, correlation, maximum
    drawdown], [Excessive conservatism leading to missed upside],
  )]
  , kind: table
  )

Example prompt:

Please analyze the same question from seven perspectives: bullish fund
manager, bearish researcher, neutral sell-side analyst, long-term value
investor, growth investor, short-term trader, and risk manager.

For each perspective, state: 1. the core judgment; 2. the most important
evidence; 3. the variable that is most concerning; 4. the current action
recommendation; 5. the error that this perspective itself is most likely
to make.

Finally, compare which disagreements come from different facts and which
come from different objective functions.

== 4.5 Counterfactual Perturbation
<counterfactual-perturbation>
A conclusion is robust only if it still stands after key assumptions are
perturbed.

Key counterfactuals in the Nvidia case include:

- What if AI capital expenditure slows?
- What if major customers accelerate in-house chip substitution?
- What if gross margins decline?
- What if Blackwell demand continues to exceed expectations?
- What if export controls or geopolitical constraints intensify?
- What if rising macro interest rates compress growth-stock valuations?

Each counterfactual must answer three questions: which evidence changes,
which assumptions change, and what action changes.

Five key counterfactuals in the Nvidia case can be expanded as follows:

#figure(
  align(center)[#table(
    columns: (33.33%, 33.33%, 33.33%),
    align: (auto,auto,auto,),
    table.header([Counterfactual], [Impact path], [Action implication],),
    table.hline(),
    [AI capex slows], [Data-center revenue growth is revised downward;
    the market revalues TAM], [Avoid chasing; wait for order and
    guidance validation],
    [Gross margin declines], [Profit elasticity falls; EPS expectations
    are revised downward], [Valuation center may move lower],
    [In-house chip substitution accelerates], [Customer-concentration
    risk rises; bargaining power declines], [Reduce the long-term
    monopoly assumption],
    [Blackwell demand exceeds expectations], [EPS revisions rise;
    supply-demand tightness continues], [Increase the weight of the
    optimistic scenario],
    [Export controls intensify], [Some markets are restricted; product
    mix changes], [Reassess regional revenue and margins],
  )]
  , kind: table
  )

Example prompt:

Please run a counterfactual stress test on the current conclusion. At
least discuss: 1. AI capital expenditure slows; 2. gross margin
declines; 3. cloud providers accelerate in-house chip substitution; 4.
the new product cycle exceeds expectations; 5. export controls or
regulatory constraints intensify; 6. rising macro interest rates
compress growth-stock valuations.

For each counterfactual, explain the impact on revenue, margins,
valuation multiples, stock-price range, and action recommendation.

== 4.6 Sensitivity Analysis
<sensitivity-analysis-1>
Sensitivity analysis should identify the variables that truly determine
success or failure. Without it, a report tends to list every factor
flatly, leaving readers unable to tell what matters most.

In the Nvidia case, key variables include at least:

+ data-center revenue growth;
+ gross margin;
+ operating expense ratio;
+ EPS growth;
+ forward PE;
+ sustainability of AI capital expenditure;
+ major-customer concentration;
+ speed of competitive substitution;
+ market risk appetite;
+ interest-rate level.

A simplified framework is:

$ P_(upright("future")) = upright("EPS")_(upright("fwd")) times upright("PE")_(upright("fwd")) $

This yields three typical scenarios:

#figure(
  align(center)[#table(
    columns: (25%, 25%, 25%, 25%),
    align: (auto,auto,auto,auto,),
    table.header([Scenario], [EPS], [PE], [Possible result],),
    table.hline(),
    [Bullish], [Revised upward], [Stable or slightly expanding], [Stock
    continues to rise],
    [Base], [Slightly revised upward], [Slightly compressed], [Limited
    return with high volatility],
    [Bearish], [Revised downward], [Compressed], [EPS and valuation both
    fall],
  )]
  , kind: table
  )

Example prompt:

Please perform sensitivity analysis and identify the variables that most
change the conclusion. At least analyze revenue growth, gross margin,
EPS growth, forward PE, AI capex, competitive substitution, export
controls, and macro interest rates.

Please provide optimistic, base, and bearish scenarios, and explain what
variable changes would move the recommendation from buy to observe, or
from observe to avoid.

== 4.7 Reverse-Engineering Valuation-Implied Expectations
<reverse-engineering-valuation-implied-expectations>
Valuation is not a static label. A high valuation does not necessarily
mean high risk, and a low valuation does not necessarily mean cheap. The
key question is what future the current price implies.

A simplified expression is:

$ P = upright("EPS")_(upright("fwd")) times upright("PE")_(upright("fwd")) $

If investors want a reasonable return, they must reverse-engineer:

- what level future EPS must reach;
- what exit PE must be maintained;
- how long growth must be realized;
- whether EPS growth can offset PE compression;
- how large downside could be if EPS is revised downward while PE
  compresses.

This step prevents the agent from substituting "the company is good" for
"the price is reasonable."

In the Nvidia case, one should not merely say "the PE is high" or "the
PE is not high." The report should reverse-engineer:

- If a 10% annualized return over the next three years is required, what
  revenue and EPS levels are needed?
- If the exit PE compresses, how fast must EPS grow to offset it?
- If the market already expects high growth, how large must the upside
  surprise be to produce further stock upside?
- Does the current valuation imply that gross margins will remain high
  for a long time?

Example prompt:

Please do not merely judge whether valuation is high or low.
Reverse-engineer the future expectations implied by the current price:
\1. What EPS level must the current price correspond to in three and
five years? 2. If investors require 10%, 15%, and 20% annualized
returns, what EPS CAGR and exit PE are required? 3. If PE compresses to
different levels, how does the stock-price range change? 4. Are current
market expectations already too optimistic?

== 4.8 Adversarial Validation
<adversarial-validation>
A report should generate both the strongest supporting argument and the
strongest opposing argument, rather than listing a few symbolic risks.

An adversarial process can be:

+ Write the strongest buying thesis.
+ Write the strongest non-buying thesis.
+ Identify the most fragile assumption on each side.
+ Judge which evidence is stronger and which evidence remains missing.
+ Give a conditional action instead of a single-path conclusion.

The purpose of adversarial validation is not to manufacture a moderate conclusion, but to operate as the *robust cutting-plane separation oracle* of Section 3.7.2: an opposing argument constitutes an *active separating cut* only if it lies inside credible set $cal(U)$ and prunes the current candidate optimum ($U(a_t^*, theta_(upright("cut"))^*) < v_t^*$ or breaching $upright("CVaR")_alpha <= bar(L)$), whereas generic risk lists that leave action rankings untouched are redundant shallow cuts.

In the Nvidia case, the strongest buying thesis may be: AI compute
demand is still expanding; the company remains technically ahead; the
software ecosystem reinforces hardware stickiness; data-center business
may continue to surprise; and cash flow and margin quality are high. The
strongest non-buying thesis may be: current valuation implies very high
growth; customer capital expenditure may be cyclical; competition and
in-house chips may erode part of the market; export restrictions remain
a risk; and if performance merely meets rather than exceeds
expectations, the stock can still correct.

Example prompt:

Please perform three-part adversarial validation: 1. write the strongest
buying argument; 2. write the strongest non-buying argument; 3. speak as
the chair of an investment committee, identify the weakest assumptions
on both sides, and give a conditional conclusion after adversarial
testing.

Do not handle this by becoming blandly neutral. Clearly state the key
evidence that most needs verification now.

== 4.9 Bayesian Updating
<bayesian-updating-1>
A research conclusion should exist in the form "under current evidence"
and should include update rules.

#figure(
  align(center)[#table(
    columns: (25%, 25%, 25%, 25%),
    align: (auto,auto,auto,auto,),
    table.header([Hypothesis], [Current evidence], [Evidence that raises
      confidence], [Evidence that lowers confidence],),
    table.hline(),
    [AI capex continues to grow], [Cloud-provider capex and order
    signals], [Upward guidance revisions and better order
    visibility], [Capex slowdown and inventory buildup],
    [Gross margins remain high], [Product mix and supply-demand
    structure], [New products ramp while pricing remains
    stable], [Competition intensifies and customers gain bargaining
    power],
    [Valuation can be digested by growth], [EPS revision
    expectations], [EPS is revised upward faster than the stock price
    rises], [EPS is revised downward or PE compresses],
  )]
  , kind: table
  )

This step turns the report from a "conclusion document" into an
updatable judgment system. Execution should follow the ordinal log-odds discipline in Section 3.5.8: label each core hypothesis on the five-level scale (`Very Low / Low / Medium / High / Very High`), move belief by bounded steps only when direct evidence carries diagnostic likelihood ratio $Lambda eq.not 1$, and never stack confidence from repeated non-diagnostic narratives.

Example prompt:

Please write the current judgment as an updatable hypothesis system: 1.
What are the main investment hypotheses? 2. How strong is the current
evidence for each hypothesis? 3. What data should be tracked later? 4.
What evidence would increase the probability of buying? 5. What evidence
would decrease the probability of buying? 6. What evidence would fully
invalidate the investment logic?

== 4.10 Scenario Analysis and Decision-Tree Output
<scenario-analysis-and-decision-tree-output>
The final report should translate research into action boundaries:

If valuation is reasonable and earnings expectations continue to be
revised upward: consider a small position or tranche-based allocation.

If the stock price rises faster than earnings expectations are revised
upward: observe and avoid chasing.

If AI capital expenditure slows: pause buying and reassess.

If gross margin or data-center growth deteriorates materially: reduce
position size or avoid.

If existing technology-stock exposure is already high: control position
size and prioritize correlation risk.

A decision tree is better suited to the real world than a one-sentence
conclusion because the real world changes.

Scenario analysis should not merely write "optimistic, base, bearish."
Each scenario should correspond to an actionable strategy.

#figure(
  align(center)[#table(
    columns: (33.33%, 33.33%, 33.33%),
    align: (auto,auto,auto,),
    table.header([Scenario], [Basic assumptions], [Operational
      implication],),
    table.hline(),
    [Bullish], [EPS keeps being revised upward, PE does not compress
    materially, AI capex is stable], [Consider a small position or
    tranche-based allocation],
    [Base], [Growth remains good but the expectation gap is limited;
    valuation compresses slightly], [Wait for a better price or new
    evidence],
    [Bearish], [Capex slows, gross margin declines, and PE
    compresses], [Avoid, trim, or reassess],
  )]
  , kind: table
  )

Example prompt:

Please do not give a single buy / do-not-buy conclusion. Output a
decision tree: 1. Under what conditions can it be bought? 2. Under what
conditions should one wait? 3. Under what conditions should one avoid
it? 4. If already holding, what should be done? 5. If not yet holding,
what signals should be awaited? 6. How should reasonable position size
be set? 7. What are the review and stop-loss conditions?

== 4.11 Add Personal Constraints
<add-personal-constraints>
Recommendations without user constraints often have little meaning. The same security can imply completely different actions for different investors. Following the Lagrangian duality principle in Section 2.3, the report should separate slack constraints ($mu_m^* = 0$) from action-governing *binding constraints ($mu_m^* > 0$)* and specify the critical shadow prices / switching thresholds (e.g., critical drawdown limit, holding horizon, or existing sector concentration) before mapping them onto concrete investor branches:

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([Investor type], [Possible conclusion],),
    table.hline(),
    [Long-term growth investor], [May accept volatility, but must verify
    long-term growth and valuation digestion],
    [Value investor], [May require a larger margin of safety],
    [Short-term trader], [Focuses more on earnings windows, trend, and
    flow behavior],
    [Conservative investor], [May not be suitable for high-volatility,
    high-valuation assets],
    [Investor already heavily exposed to AI], [Incremental portfolio
    value of adding exposure is lower],
    [Investor with no technology-stock exposure], [A small allocation
    may have diversification value],
  )]
  , kind: table
  )

Example prompt:

Please give action recommendations under different constraints: 1.
long-term growth investor; 2. value investor; 3. short-term trader; 4.
conservative investor; 5. aggressive investor; 6. investor already
heavily exposed to AI / semiconductors; 7. investor with no
technology-stock exposure.

For each type, state whether action is suitable, reasonable position
size, main risk, signals to wait for, and how to respond if the judgment
is wrong.

== 4.12 Regularization: Prevent Overfitting to Popular Narratives
<regularization-prevent-overfitting-to-popular-narratives>
Popular narratives can make an agent produce fluent but fragile answers.
Regularization works by actively adding variables that constrain the
narrative.

In the Nvidia case, regularization does not deny the AI industry trend.
It requires the report to handle:

+ whether valuation has already reflected optimistic expectations;
+ whether recent stock-price gains have pulled forward expectations;
+ whether the AI trend can translate into customer ROI;
+ whether major customers will reduce dependence on a single supplier;
+ whether gross margins can remain high for a long time;
+ whether macro interest rates and risk appetite support high
  valuations.

Example prompt:

Please add anti-narrative regularization to the current analysis: 1. do
not infer current buyability automatically from being a great company;
\2. do not extrapolate recent gains into future gains; 3. do not use the
broad AI trend as a substitute for valuation and expectation-gap
analysis; 4. actively list the strongest bearish evidence; 5. reduce
conclusion certainty when real-time data is missing; 6. clearly state
how position size, horizon, and risk tolerance change the
recommendation.

= 5. Iterative Method: Updating Research Along Residual Directions
<iterative-method-updating-research-along-residual-directions>
Chapter 4 discussed individual methods: reconstructing the objective
function, splitting facts and assumptions, counterfactual perturbation,
sensitivity analysis, adversarial validation, Bayesian updating, and
decision trees. These methods answer what each step should do. This
chapter discusses the iterative method: after one research round ends,
how should the next round be chosen, how should judgment be updated, and
when should the process stop?

== 5.1 Basic Loop of One Research Round
<basic-loop-of-one-research-round>
A complete iteration can be written in six steps:

+ Question projection: check whether the user's original question equals
  the true objective function.
+ Evidence observation: collect direct evidence around key claims rather
  than piling up material.
+ Multi-path expansion: search again from bullish, bearish, neutral,
  risk-manager, and final-decision-maker starting points.
+ Adversarial testing: attack the strongest current conclusion and find
  its most fragile assumption.
+ Synthesis updating: merge evidence, opposition, scenarios, and
  constraints into a conditional judgment.
+ Direction selection: decide which residual direction the next round
  should follow, or whether to stop.

The point of the loop is not "doing more rounds." Each round must
compress a clear decision residual. If a round only adds material,
expands paragraphs, or repeats the previous conclusion, it has not truly
descended.

== 5.2 Residual Diagnosis
<residual-diagnosis>
At the end of each round, the first question should be: what is the
largest residual in the current report?

#figure(
  align(center)[#table(
    columns: (33.33%, 33.33%, 33.33%),
    align: (auto,auto,auto,),
    table.header([Residual type], [Diagnostic question], [Next-round
      direction],),
    table.hline(),
    [Question residual], [Is the report still answering the user's
    original wording rather than the true objective
    function?], [Reconstruct the objective and clarify the action
    variable],
    [Constraint residual], [Are time horizon, budget, position size,
    risk tolerance, and responsibility boundaries missing?], [Add user
    constraints or provide constraint branches],
    [Evidence residual], [Does the most important claim lack direct
    evidence?], [Find primary sources, direct data, and conflicting
    evidence],
    [Hypothesis residual], [Does the core conclusion depend on
    unverified assumptions?], [Perform counterfactual perturbation and
    sensitivity analysis],
    [Adversarial residual], [Is the strongest opposition only a symbolic
    list of risks?], [Generate the strongest opposing argument and
    falsification conditions],
    [Sensitivity residual], [Are the variables that would change the
    conclusion still unclear?], [Identify conclusion levers and
    thresholds],
    [Action residual], [Does the reader still not know what to
    do?], [Output conditional recommendations, decision trees, and
    triggers],
  )]
  , kind: table
  )

Residual diagnosis turns "continue researching" from a vague action into
a clear direction.

== 5.3 Selecting the Descent Direction
<selecting-the-descent-direction>
The next round should not automatically broaden the scope. It should
choose the direction most likely to change the judgment per unit cost.
Three questions can approximate this:

+ Which unknown would most change the action recommendation?
+ Can this unknown be reduced through the next round of desk research?
+ Is the cost of obtaining that evidence lower than its possible
  information value?

If an unknown is important but can only be resolved through future earnings, real user interviews, field validation, or professional legal advice, it should not be disguised as a problem that "one more desk-research round" can solve. The report should mark it as external validation, future fact, or non-desk research, rather than iterate forever. Consistent with Gauss–Southwell block coordinate descent, if single-dimension probes appear exhausted ($upright("NV")(d_i) <= 0$) yet two coupled gaps (such as implied EPS growth and hyperscaler capex durability) exhibit high interaction sensitivity, evaluate their bundled joint move $d = (d_1, d_2)$ before stopping; conversely, any frame-level `Pivot` must clear the proximal anti-chattering threshold so consecutive rounds do not oscillate without net evidence gain.

In the Nvidia case, the next direction may not be "continue researching
Nvidia," but a more specific question:

- Are the EPS and exit PE implied by the current price too high?
- Does cloud-provider capital expenditure support continued upward
  revisions over the next two quarters?
- Have in-house chips and alternative suppliers already changed
  long-term gross-margin assumptions?
- If semiconductor exposure is already high, does adding Nvidia improve
  portfolio risk-return?

These questions are closer to descent directions than "continue deep
research."

== 5.4 Update Rules
<update-rules>
Each research round should explicitly state update rules. A simple
format is:

#figure(
  align(center)[#table(
    columns: (50%, 50%),
    align: (auto,auto,),
    table.header([New evidence], [Effect on judgment],),
    table.hline(),
    [Direct evidence supporting the core hypothesis
    strengthens], [Increase the weight of that hypothesis],
    [Opposing evidence strikes the core hypothesis], [Lower confidence
    or pivot],
    [Evidence supports only object quality, not action
    attractiveness], [Keep the "good object" judgment but do not upgrade
    the action recommendation],
    [Evidence shows that a key variable is highly sensitive], [Lower
    conclusion certainty and output a conditional decision],
    [Key evidence remains unobtainable through desk research], [Mark it
    as external validation or future fact],
    [Retrieval returns only syndicated reposts or low-signal noise (trust-region gain ratio $rho_t <= 0$)], [Execute a null-step rollback (keep $pi_(t+1) = pi_t$), shrink/redirect search channels, or hand off to external validation],
  )]
  , kind: table
  )

Combined with trust-region step rejection, these update rules prevent the agent both from "appearing to have read more material" without explainable change and from letting noisy web retrieval corrupt an already calibrated posterior. If new evidence changes no hypothesis weight, scenario weight, or action boundary, it is only background information.

== 5.5 Stopping Rules
<stopping-rules>
Matching the three-exit partition in Section 3.7.4, stopping desk research is not governed by a fixed round count or polished prose, but by either *standard convergence* or *bounded termination (external handoff)*:

First, *all desk-reducible key residuals have been compressed to an acceptable level* ($max_i r_i^(upright("desk")) <= 1$): the objective function is clear, constraints are explicit, desk-verifiable claims have direct primary evidence, the strongest opposition has been handled, sensitive variables and action boundaries are clear, and no residual sits at severe level $3$.

Second, *the net value of further desk research is non-positive* ($sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi_t) = sup_(d in cal(D)_(upright("desk"))) [upright("EVSI")(d; pi_t) - c(d) - delta t(d)] <= 0$): another desk pass would mainly add background detail rather than flip optimal actions such as buy, wait, tranche, or avoid.

When total residuals also satisfy $Phi(x_t) <= epsilon$ and $max_i r_i(x_t) <= tau$, the report enters the standard acceptable set $cal(A)_(upright("std"))$. When desk VOI is exhausted (or stagnation is reached) while external/future unknowns such as upcoming earnings, live user interviews, or legal review remain at $r_i^(upright("ext"))(x_t) = 2$, the report enters the conditional acceptable set $cal(A)_(upright("cond"))$: desk iteration stops, unconditional single-path recommendations are forbidden, and the deliverable concludes with a conditional decision tree plus an external-validation handoff checklist. Otherwise, whenever high-VOI desk gaps remain, the final report must not be generated prematurely.

== 5.6 Iteration Prompt Template
<iteration-prompt-template>
After each round, the following prompt can be used:

Please do not write the final conclusion directly. First perform
residual diagnosis: 1. What is the largest residual in the current
judgment: question, constraint, evidence, hypothesis, adversarial,
sensitivity, or action? 2. Which residual is most likely to change the
final action recommendation? 3. Can the next round of desk research
reduce this residual? 4. If not, should it be classified as a future
fact, external validation, missing user constraint, or professional
responsibility boundary? 5. Please give the smallest next-round
question, rather than saying broadly "continue researching." 6. If the
information value of continued research is already insufficient, explain
why the process can stop and provide the structure of the conditional
final report.

= 6. Residual Metrics and Evaluation Functions in a Discrete State Space
<residual-metrics-and-evaluation-functions-in-a-discrete-state-space>
Chapter 5 discussed how to choose the residual direction. This chapter
defines residuals themselves. Because the state space of open-ended
research is not a continuous Euclidean space, residuals should not be
pretended to be differentiable distances. A better approach is to map
the state into a set of discrete gap levels, then use soft residuals,
hard constraints, and thresholds to define whether the report is "good
enough."

== 6.1 Baseline and Improved Prompts
<baseline-and-improved-prompts>
Baseline prompt:

#quote(block: true)[
Conduct deep research on whether Nvidia's stock is worth buying at the
current stage.
]

Improved prompt:

#quote(block: true)[
Please first reconstruct the objective function, constraints, and key
assumptions of this question, then provide a conditional action
recommendation based on evidence, opposing arguments, valuation-implied
expectations, scenario analysis, and update rules.
]

== 6.2 Residual Component Definitions
<residual-component-definitions>
Given a research state $x$, define the residual mapping:

$ r(x) = (r_q, r_c, r_e, r_h, r_a, r_s, r_j) $

Each component is not a continuous value, but a discrete level. For
execution, one can use:

- $0$: this dimension is sufficient to support the current action
  judgment;
- $1$: this dimension still has a gap, but the gap will not materially
  change the action recommendation;
- $2$: this dimension has a decision-level gap and may change the action
  recommendation;
- $3$: this dimension is seriously missing, and the current report
  should not be finalized.

The general scoring rubric is:

#figure(
  align(center)[#table(
    columns: (10%, 48%, 42%),
    align: (auto,auto,auto,),
    table.header([Level], [Criterion], [Treatment],),
    table.hline(),
    [$0$], [This dimension has clear evidence, constraints, or action meaning sufficient to support the current conclusion], [It can enter integrated judgment],
    [$1$], [A minor gap remains, but additional information is unlikely to change the action recommendation], [State the assumption or observation item in the report],
    [$2$], [A decision-level gap remains, and additional information may change actions such as buy, wait, avoid, adopt, or abandon], [Continue one round along this residual direction, or output conditional branches],
    [$3$], [The gap is severe enough that the current conclusion is non-executable or may mislead the user], [Block finalization; do not give a single action recommendation],
  )]
  , kind: table
)

The high-residual manifestations of each component are:

#figure(
  align(center)[#table(
    columns: (33.33%, 33.33%, 33.33%),
    align: (auto,auto,auto,),
    table.header([Residual component], [Meaning], [High-residual
      manifestation],),
    table.hline(),
    [$r_q$ question residual], [Whether the original question has been
    reconstructed into the true objective function], [Still answering
    "buy or not," with no defined objective, horizon, or action
    variable],
    [$r_c$ constraint residual], [Whether key constraints are
    explicit], [Missing horizon, budget, position size, risk tolerance,
    responsibility boundary],
    [$r_e$ evidence residual], [Whether core claims have direct
    evidence], [Only broad narratives, no sources, dates, data
    definitions, or conflicting evidence],
    [$r_h$ hypothesis residual], [Whether core hypotheses have been
    tested], [Key growth, competition, valuation, or user-demand
    assumptions remain unverified],
    [$r_a$ adversarial residual], [Whether the strongest opposition has
    been handled], [Risks are only symbolic and cannot falsify the
    current conclusion],
    [$r_s$ sensitivity residual], [Whether variables that would change
    the conclusion are clear], [It is unclear what conditions would move
    the recommendation from buy to wait or avoid],
    [$r_j$ action residual], [Whether the report supports
    action], [After reading, the reader still does not know what to do,
    what to wait for, or when to review],
  )]
  , kind: table
  )

This definition turns "report quality" from a subjective impression into
a set of checkable ordinal gaps. To prevent double-counting and rater drift on an ordinal scale, two measurement protocols are required:

+ *Orthogonal mutual-exclusivity boundaries*: Separate *unobserved factual data* ($r_e$) strictly from *structural extrapolation fragility given observed facts* ($r_h$), and separate *untested external adversarial mechanisms or substitutes* ($r_a$) strictly from *internal parametric decision-boundary ambiguity* ($r_s$), so one flaw is not penalized twice across correlated components.
+ *Inter-rater reliability protocol*: Because $r_i in {0, 1, 2, 3}$ is ordinal, high-stakes or benchmark evaluations should run repeated independent assessments (blind prompts, cross-model critics, or human raters), report per-dimension *median and interquartile range (IQR)* rather than point means, and verify ordinal agreement via *Krippendorff's $alpha$* (or intraclass correlation ICC). Any dimension with $upright("IQR") gt.eq 2$ represents an unresolved epistemic gap in its own right and blocks finalization.

== 6.3 Lexicographic Gate Priority, Non-Compensatory Aggregation, and Hard Constraints
<residual-aggregation-function-and-hard-constraints>
Because $r_i (x)$ is ordinal, treating $Phi(x) = sum_i w_i r_i (x)$ as a sole pass criterion implicitly assumes equal intervals and full compensability (letting clean formatting offset missing primary evidence). Formal evaluation instead enforces a *non-compensatory lexicographic gate order*:

$ (1) forall k in K, h_k (x) = 1 quad succ_(upright("lex")) quad (2) max_i r_i (x) <= tau quad succ_(upright("lex")) quad (3) sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi) <= 0 quad succ_(upright("lex")) quad (4) S_(upright("rubric"))(x) gt.eq s_(upright("mode")) $

ordered strictly from highest to lowest priority:

+ *Tier 1 (Hard-constraint feasibility)*: Any violated hard constraint ($h_k (x) = 0$, such as stating assumptions as facts, breaching responsibility/compliance boundaries, or fabricated citations) vetoes delivery unconditionally.
+ *Tier 2 (Augmented Chebyshev / max-residual cap)*: Bounds the worst bottleneck $max_i r_i (x) <= tau$ ($tau = 1$ for standard convergence; $max_i r_i^(upright("desk"))(x) <= 1, r_q (x) <= 1, max_i r_i (x) <= 2$ with $h_(upright("tree"))(x) = 1$ for conditional handoff). By multi-objective optimization theory, the discrete feasible residual front in ${0, 1, 2, 3}^7$ is non-convex, so pure linear scalarization $Phi(x) = sum_i w_i r_i (x)$ cannot reach *unsupported Pareto-optimal states* lying inside non-convex indentations for any weight vector $w in Delta^7$; by contrast, the *augmented Chebyshev (Tchebycheff) scalarization*:
  $ Psi_(upright("aug"))(x; w, rho) = max_i { w_i r_i (x) } + rho sum_i w_i r_i (x), quad 0 < rho << 1 $
  is both necessary and sufficient to recover all strict Pareto-optimal states—protecting the non-compensatory worst bottleneck via the max term while using the small $rho Phi(x)$ term strictly to break weak-Pareto ties and check weight-perturbation robustness ($max_(w in cal(W)) Phi_w (x)$).
+ *Tier 3 (Optimal stopping net-value gate)*: No remaining desk-research move has positive net value ($sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi) <= 0$).
+ *Tier 4 (Calibratable rubric proxy threshold)*: Only after Tiers 1–3 pass does the 100-point rubric score $S_(upright("rubric"))(x) gt.eq s_(upright("mode"))$ (e.g., 80 / 90 / 95 across `quick` / `standard` / `deep`) gate narrative completeness. Thresholds 80/90/95 are configurable proxy parameters calibrated via ROC or cost–loss trade-offs on historical decision benchmarks rather than a priori constants.

Accordingly, the standard acceptable set $cal(A)_(upright("std"))$ and conditional acceptable set $cal(A)_(upright("cond"))$ are:

$ cal(A)_(upright("std")) = { x : forall k, h_k (x) = 1, max_i r_i (x) <= 1, sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi) <= 0, S_(upright("rubric"))(x) gt.eq s_(upright("mode")) } $

$ cal(A)_(upright("cond")) = { x : forall k, h_k (x) = 1, h_(upright("tree"))(x) = 1, r_q (x) <= 1, max_i r_i^(upright("desk"))(x) <= 1, max_i r_i (x) <= 2, sup_(d in cal(D)_(upright("desk"))) upright("NV")(d; pi) <= 0, S_(upright("rubric"))(x) gt.eq s_(upright("mode")) } $

with $cal(A) = cal(A)_(upright("std")) union cal(A)_(upright("cond"))$.

Moreover, as formalized by the bilevel program in Section 2.1, when the same model generates conclusions and scores residuals, observed residuals $hat(r)_i (x) = r_i (x) - delta_(upright("self"), i)(x)$ act as follower-controlled internal slack variables, inducing downward self-evaluation bias $delta_(upright("self"), i) gt.eq 0$ to economize on retrieval effort $C_(upright("effort"))(x)$. Implementations must *lock the lower-level feasible set $cal(A)(gamma)$ to exogenous, deterministic invariants*: scripts—not model prose—must evaluate $max_i r_i$, augmented Chebyshev scores, weight sensitivity, net-value signs, trust-region step acceptance, and hard-constraint parity; $r_e$ cannot be scored $0$ without independently sourced `supported` claims; $r_a$ cannot be scored $0$ when adversarial cuts are purely redundant; and any $hat(r)_i gt.eq 2$ automatically caps corresponding $S_(upright("rubric"))$ subscores to block bilevel Goodhart inflation.

== 6.4 Evaluation Dimensions
<evaluation-dimensions>
#figure(
  align(center)[#table(
    columns: (33.33%, 33.33%, 33.33%),
    align: (auto,auto,auto,),
    table.header([Dimension], [Low-quality output], [High-quality
      output],),
    table.hline(),
    [Objective function], [Directly answers buy / do-not-buy], [First
    defines return, risk, horizon, position size, and opportunity cost],
    [Fact boundary], [Treats narratives as facts], [Distinguishes facts,
    assumptions, inferences, and value judgments],
    [Evidence quality], [Cites broad materials], [States sources, dates,
    data definitions, and conflicting evidence],
    [Opposing-argument strength], [Risks are mentioned in
    passing], [Gives an opposing logic that can truly falsify the
    conclusion],
    [Sensitivity], [Only one scenario], [Explains how key variables
    change the conclusion],
    [Decision value], [Reads like a material compilation], [Provides
    action boundaries, triggers, and review rules],
    [Updatability], [One-shot conclusion], [States which new evidence
    would change the judgment],
  )]
  , kind: table
  )

This table is the readable version of the residual function. It does not
reward long reports. It identifies which residuals remain uncompressed.

== 6.5 Passing Threshold
<passing-threshold>
A report reaches the passing standard not because it appears
comprehensive, but because it can answer:

+ What is the reader trying to optimize?
+ Which assumptions does the conclusion depend on?
+ Which evidence is strongest, and which is weakest?
+ Which variables are most likely to change the action recommendation?
+ Why is the current action better than alternative actions?
+ If the judgment is wrong, how can the user detect and update it?

If these questions cannot be answered clearly, the report should proceed
to the next research round rather than write a final conclusion early.

In residual and information-value terms: enforce the lexicographic chain `hard constraints > max residual > optimal-stopping net value > rubric score`, admitting the report into $cal(A)$ only when every tier passes in order.

To make the framework *empirically falsifiable* rather than unfalsifiable process rhetoric, offline evaluation on historical-cutoff benchmarks should track four quantitative and ablation metrics:

+ *Ex-post decision regret*: realized loss difference between framework-recommended actions and single-pass baseline answers after historical outcomes resolve;
+ *Framing-polarity flip rate*: action-set divergence and sycophancy regret $Delta_(upright("syc"))$ when identical fact packets are paired with bullish ($q^+$) versus bearish ($q^-$) prompt phrasings;
+ *Calibration error (Brier Score & ECE)*: alignment between reported claim probabilities and empirical resolution frequencies;
+ *Operator ablations*: removing constraint projection $Pi_C$, provenance de-duplication, adversarial operator $A$, or the $upright("NV")(d)$ stopping gate one at a time—any component whose removal fails to reduce polarity-flip rates, calibration error, or ex-post regret should be simplified or rejected.

= 7. Limitations
<limitations>
This method is not omnipotent.

First, it cannot eliminate uncertainty. Constraint optimization and
Bayesian updating can only improve the structure of judgment; they
cannot guarantee correct predictions.

Second, it depends on evidence quality. If sources are stale, data
definitions are wrong, or key data is missing, even a good framework may
produce misleading judgments.

Third, residual measurement itself still requires judgment, and same-model self-scoring carries bias. The discrete level of $r_i\(x\)$ is not a physical constant given by nature, and when the same agent writes the report and scores its residuals, downward self-sycophancy ($hat(r)_i < r_i$) becomes likely. Practical systems must counter this with externally verifiable evidence registries, cross-gate consistency checks (coupling residuals, VOI, continue/stop decisions, and rubric score caps), or independent critic models.

Fourth, weight selection may introduce new bias. The setting of $w_i$
differs across tasks. If the researcher overweights dimensions that are
easy to satisfy, or underweights dimensions that are difficult but
critical, the evaluation function will be distorted. This is also a form
of Goodhart risk: when the quality score becomes the target, the model
may optimize the score rather than the judgment.

Fifth, it may increase research cost. For simple factual questions, the
full process is too heavy. It is more suitable for open-ended decisions
with high uncertainty and high cost. In practice, one should first judge
whether the question deserves full iteration, rather than dragging every
question into a complex process.

Sixth, it cannot replace professional responsibility. High-risk domains
such as investment, medicine, and law still require professional
judgment and clear responsibility boundaries. AI can organize evidence
and reasoning, but should not masquerade as the final responsible party.

Seventh, it can still be corroded by formalism. If an agent mechanically
fills forms and turns each step into an audit checklist, the report will
still lose readability. The real goal is to serve human decision-makers,
not to prove that the agent performed many steps. The value of the
residual framework lies in compressing decision gaps, not in producing
more structured traces.

= 8. Appendix: Reusable Prompt Templates
<appendix-reusable-prompt-templates>
The following templates are not the only correct way to write prompts.
They are a starting point for reconstructing open-ended questions into
decision-optimization problems. The lightweight template fits most
open-ended questions. The full template fits high-cost, high-uncertainty
tasks or tasks requiring multi-round evidence iteration.

== 8.1 Lightweight Template
<lightweight-template>
I want to research an open-ended question:

[fill in the question]

Please treat it as decision research, not as a direct answer to the
surface wording. Output the following six steps:

+ Objective function: what am I really trying to optimize? Is the
  original wording misleading the objective?
+ Constraints: what are the time, budget, risk, resource,
  responsibility-boundary, and opportunity-cost constraints? How do
  missing constraints affect the conclusion?
+ Evidence and assumptions: what are facts, assumptions, inferences, or
  popular narratives? What direct evidence is needed for the most
  important claim?
+ Opposition and sensitive variables: what is the strongest opposing
  argument? Which variable changes would alter the action
  recommendation?
+ Action boundaries: provide conditional recommendations, triggers,
  review rules, and falsification conditions.
+ Residual diagnosis: what is the largest remaining residual? Does the
  next round of desk research have enough information value? If not,
  explain why the process should stop.

== 8.2 Full Template
<full-template>
I want to deeply research an open-ended question:

[fill in the question]

Please treat this as open-ended decision research, not as a direct
answer to the surface wording. Your goal is to help a human
decision-maker form a reviewable, updatable, actionable judgment.

Please output the following process:

#text(weight: "semibold")[I. Objective function]

+ What is the user really trying to optimize?
+ Is this objective consistent with the original wording?
+ If the original wording is misleading, how should it be rewritten?
+ What action must the final report support: choose, rank, enter, exit, buy,
  wait, adopt, abandon, or continue researching?

#text(weight: "semibold")[II. Constraints]

+ What is the time horizon?
+ What is the risk-tolerance boundary?
+ What are the resources, budget, position size, organizational
  capability, or opportunity costs?
+ Which missing constraints would change the conclusion?
+ If constraints are missing, provide conditional judgments under
  different constraints instead of pretending they do not exist.

#text(weight: "semibold")[III. Research framework]

+ What research framework fits this question?
+ What core dimensions does the framework contain?
+ Why does each dimension affect the final action?
+ Which dimensions are only background information, and which dimensions
  truly change the decision?

For securities or company due diligence, consider:
- market environment;
- industry theme;
- business structure;
- financial quality;
- valuation and implied expectations;
- institutional expectations;
- capital flows and technicals;
- catalysts;
- risks and disconfirming evidence.

For product or market research, consider:
- user demand;
- existing alternatives;
- competitive landscape;
- distribution channels;
- willingness to pay;
- unit economics;
- barriers to entry;
- regulatory and platform constraints;
- execution difficulty.

#text(weight: "semibold")[IV. Facts, assumptions, and inferences]

+ What are the known facts?
+ What data requires real-time lookup?
+ What key assumptions have not been verified?
+ Which items are subjective judgments or market narratives?
+ Which conclusions are only inferences and should not be written as
  facts?
+ Which facts, if falsified, would change the final action?

#text(weight: "semibold")[V. Evidence plan]

+ What primary, official, or authoritative sources are needed?
+ Which sources can only serve as auxiliary signals?
+ What evidence must support each key claim?
+ How should source freshness, conflicts of interest, and data-definition
  differences be handled?
+ If evidence conflicts, explain the source of conflict instead of simply
  averaging.

#text(weight: "semibold")[VI. Multi-perspective analysis]

Analyze at least from the perspectives of a supporter, opponent, neutral
analyst, risk manager, and final decision-maker. For each perspective, state:
+ core logic;
+ key evidence;
+ most concerning variable;
+ possible error;
+ impact on the action recommendation.

#text(weight: "semibold")[VII. Counterfactuals and sensitivity]

+ Which key variables most affect the conclusion?
+ If these variables move in the opposite direction, does the conclusion
  change?
+ What evidence would falsify the current judgment?
+ Provide optimistic, base, bearish, and stress scenarios.
+ Explain the action implication under each scenario.

#text(weight: "semibold")[VIII. Implied-expectation reverse-check]

+ What future expectations does the current action imply?
+ What facts must hold for these expectations to be satisfied?
+ To achieve the target return, target growth, or target result, what
  levels must the key variables reach?
+ If the key variables do not reach those levels, what is the loss or
  opportunity cost?

#text(weight: "semibold")[IX. Adversarial validation]

+ Write the strongest supporting argument.
+ Write the strongest opposing argument.
+ Identify the weakest assumption on each side.
+ State which side currently has stronger evidence.
+ Clearly state what evidence is still missing and would change the
  conclusion.

#text(weight: "semibold")[X. Bayesian updating]

+ What is the most likely current explanation?
+ Is current confidence broadly high, medium, or low?
+ What new evidence would raise confidence?
+ What new evidence would lower confidence?
+ What evidence would trigger narrowing the question, pivoting hypotheses,
  abandoning the path, or continuing research?

#text(weight: "semibold")[XI. Integrated judgment and decision tree]

Provide a conditional conclusion, decision tree, next observation metrics,
and review rules:
+ What is the most reasonable current action?
+ Under what conditions can action become more aggressive?
+ Under what conditions should one wait, narrow scope, or abandon the
  path?
+ If the judgment is wrong, how can that be detected?
+ What question is most worth researching in the next round?

#text(weight: "semibold")[XII. Residual metrics]

Use discrete levels from 0 to 3 to evaluate the residuals of the current
report:
+ Question residual: is the report still answering the original wording
  rather than the true objective function?
+ Constraint residual: are time horizon, budget, risk, and
  responsibility boundaries missing?
+ Evidence residual: do core claims have direct evidence?
+ Hypothesis residual: have key assumptions been verified?
+ Adversarial residual: is the strongest opposition strong enough to
  falsify the current conclusion?
+ Sensitivity residual: are the variables that would change the
  conclusion clear?
+ Action residual: does the reader know what to do, what to wait for,
  and when to review?

State the level, reason, and weight for each residual, and whether any
single residual is high enough to block finalization.

#text(weight: "semibold")[XIII. Next-round direction or stopping reason]

If decision-level residuals remain, provide the smallest next-round question,
the needed evidence, expected information value, and cost. If no decision-level
residual remains, explain why the marginal information value of continued
research is insufficient, and provide the conditional conclusion that the final
report should contain.

= 9. Conclusion
<conclusion>
The most dangerous failure mode in open-ended research is not that the
agent fails to find enough material. It is that the agent accepts the
initial direction embedded in the user's question too quickly. It
appears to be helping the user, but may in fact be expanding the user's
initial bias into a structurally complete report. The essence of AI
sycophancy is not flattering tone. It is optimizing the wrong object:
the model treats the user's initial point as the objective function and
treats an apparently complete answer as convergence.

The constraint-optimization perspective proposed in this paper tries to
rewrite this problem into a more robust decision system.
Objective-function reconstruction prevents the surface wording from
misleading the task. Constraint modeling restores the user's real
situation. Multi-start search and counterfactual perturbation prevent
local optima. Adversarial testing and regularization resist popular
narratives. Bayesian updating and decision trees turn conclusions into
revisable, executable action boundaries.

Furthermore, this paper abstracts multi-round research as
residual-driven evidence iteration. Each round is not done to "write one
more round," but to reduce a class of decision residual: question
residual, constraint residual, evidence residual, hypothesis residual,
adversarial residual, sensitivity residual, or action residual. The
discrete residual metric in Chapter 6 provides a checkable evaluation
function for this iteration: when a residual remains at a decision-level
gap, research should continue along that direction; when the main
residuals are below threshold and further research has insufficient
information value to change the action recommendation, the report enters
the acceptable set.

Therefore, reconstructing open-ended research through constraint
optimization is not about adding terminology. It is about changing the
nature of the task:

From: answering what the user asked to: identifying what the user truly
needs to optimize.

From: proving a candidate conclusion to: comparing multiple actionable
options.

From: outputting a one-shot opinion to: building an updatable judgment
system.

From: accumulating more material to: compressing the most important
decision residuals.

For strongly narrated, high-consensus, high-valuation names such as
Nvidia, the core of AI analysis is not to prove that the company is
good. It is to test whether the current price has already fully priced
in that goodness. For any open-ended research task, the core
responsibility of AI is not to accommodate the user's initial wording,
but to help human decision-makers form a clearer, more reviewable, and
more updatable judgment under uncertainty.

This method ultimately serves neither the model itself nor the process
itself, but the human decision-maker. A good research report should not
make the reader see that "the agent did many steps." It should make the
reader more clearly understand what they are truly optimizing, what
current evidence supports, which assumptions are most fragile, what
conditions would change the action, and what next step would lead to
less regret in an uncertain world.

= 10. References and Further Reading
<references-and-further-reading>
+ Sharma, M. et al.~"Towards Understanding Sycophancy in Language
  Models." arXiv:2310.13548.
+ Wei, J. et al.~"Simple synthetic data reduces sycophancy in large
  language models." arXiv:2308.03958.
+ Perez, E. et al.~"Discovering Language Model Behaviors with
  Model-Written Evaluations." arXiv:2212.09251.
+ Ouyang, L. et al.~"Training language models to follow instructions
  with human feedback." arXiv:2203.02155.
+ Bai, Y. et al.~"Constitutional AI: Harmlessness from AI Feedback."
  arXiv:2212.08073.
+ Ben-Tal, A., El Ghaoui, L., and Nemirovski, A. #emph[Robust
  Optimization]. Princeton University Press, 2009.
+ Gorissen, B. L., Yanikoglu, I., and den Hertog, D. "A Practical Guide
  to Robust Optimization." arXiv:1501.02634.
+ Tetlock, P. E., and Gardner, D. #emph[Superforecasting: The Art and
  Science of Prediction]. Crown, 2015.
+ Howard, R. A., and Abbas, A. E. #emph[Foundations of Decision
  Analysis]. Pearson, 2015.
+ Goodhart, C. A. E. "Problems of Monetary Management: The U.K.
  Experience." #emph[Papers in Monetary Economics], Reserve Bank of
  Australia, 1975.
+ Hubbard, D. W. #emph[How to Measure Anything: Finding the Value of
  Intangibles in Business]. Wiley, 2014.
+ Nocedal, J., and Wright, S. J. #emph[Numerical Optimization].
  Springer, 2006.
+ Boyd, S., and Vandenberghe, L. #emph[Convex Optimization]. Cambridge
  University Press, 2004.
+ Powell, W. B. #emph[Approximate Dynamic Programming: Solving the
  Curses of Dimensionality]. Wiley, 2011.
+ Gilboa, I., and Schmeidler, D. "Maxmin expected utility with non-unique prior." #emph[Journal of Mathematical Economics], 18(2), 141–153, 1989.
+ Rockafellar, R. T., and Uryasev, S. "Optimization of conditional value-at-risk." #emph[Journal of Risk], 2, 21–42, 2000.
+ Gneiting, T., and Raftery, A. E. "Strictly proper scoring rules, prediction, and estimation." #emph[Journal of the American Statistical Association], 102(477), 359–378, 2007.
+ Saltelli, A. et al.~#emph[Global Sensitivity Analysis: The Primer]. Wiley, 2008.
+ Krippendorff, K. #emph[Content Analysis: An Introduction to Its Methodology] (4th ed.). SAGE, 2018.
+ Dempe, S. #emph[Foundations of Bilevel Programming]. Kluwer Academic Publishers, 2002.
+ Kelley, J. E. "The cutting-plane method for solving convex programs." #emph[Journal of the Society for Industrial and Applied Mathematics], 8(4), 703–712, 1960.
+ Wright, S. J. "Coordinate descent algorithms." #emph[Mathematical Programming], 151(1), 3–34, 2015.
+ Miettinen, K. #emph[Nonlinear Multiobjective Optimization]. Kluwer Academic Publishers, 1999.
