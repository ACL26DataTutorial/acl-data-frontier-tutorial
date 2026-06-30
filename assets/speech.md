# Speaker Script

Delivery style: technical explainer for an ACL tutorial. The spoken script is in English and designed to be read directly.

## Slide 1: The Data Frontier for Large Language Models

Welcome to the tutorial. The central claim today is simple: for large language models, better capability increasingly comes from better data decisions. This tutorial treats selection, synthesis, and tools as one connected stack rather than as separate engineering chores.

The loop on the right is the mental model for the whole session. Data is sourced, selected, synthesized, evaluated, and then improved. The three speakers' work enters at different points in this loop, so this format is designed to connect research papers, practical pipelines, and open platforms.

By the end, the practical habit is to inspect a model failure and ask a data question: which data should be selected, synthesized, verified, or operationalized next?

## Slide 2: Presenter Expertise as a Data Lifecycle Stack

Before the technical material begins, presenter expertise is framed through the data lifecycle rather than through biographies. That is intentional. The tutorial is not a list of isolated projects; it is a coherent view of how data is built, evaluated, and reused.

Lijun's work provides a strong thread on data value, reasoning data, and evaluation. Wentao's work is most visible as the executable pipeline layer through DataFlow. Conghui's work anchors document parsing, open data infrastructure, and multimodal corpora. The overlap is where the tutorial becomes most useful: selection signals flow into synthesis, and both need tools and evaluation.

## Slide 3: Tutorial Roadmap and Timing

Let me first show how the three hours are organized.

The path for the tutorial is to start with the data-centric view, then spend most of the time on two technical questions: how to choose valuable data, and how to create high-quality data when the right examples are missing.

Then the final part is about tools, because selection and synthesis only matter if they can be repeated, audited, and connected to evaluation. We will come back to this roadmap whenever the topic moves from one data decision type to another.

## Slide 4: What Attendees Should Be Able to Do

Let me state the practical promise of the tutorial. The goal is not just to recognize famous datasets or papers. The goal is to make better decisions when you are building or debugging an LLM data pipeline.

The three outcomes are diagnostic. You should be able to identify what kind of data object a capability needs, choose a selection or synthesis method with evidence rather than habit, and make the pipeline reproducible enough that another team can inspect it, rerun it, and improve it.

Those outcomes are the lens for the case studies; every paper is used to answer at least one of these questions.

## Slide 5: How to Read the Case Studies

Here is how we will read the examples for the rest of the tutorial. Each paper is treated by its data decision, supporting evidence, and limitations.

Impact matters, but impact is not only a citation count. Adoption, benchmark role, institutions, open artifacts, and reproducibility indicate whether a work has shaped the field. At the same time, the framework stays careful about trade-offs: many useful data recipes are conditional, not universal.

With that reading frame in place, the tutorial starts from the basic data-centric view.

## Slide 6: Part 1 Overview - The Data-Centric View

OK, let's start with the basic data-centric view.

We start with the data-centric view. Before discussing selection algorithms or synthetic data pipelines, we need a shared language for why data choices move model behavior.

In this part, listen for three ideas: data is an intervention, different training stages need different data contracts, and evidence matters because many data decisions look plausible before training but fail downstream.

## Slide 7: From Model-Centric to Data-Centric LLM Development

The shift here is from asking only which architecture was used to also asking what practice distribution the model saw. The same model family can behave very differently when the data mixture, filters, and training objectives change.

This matters for reasoning, safety, domain expertise, and instruction following. When those behaviors fail, the fix is often not a larger model first; it is a better diagnosis of missing, duplicated, contaminated, or poorly balanced data.

So the data-centric view does not replace model design. It makes model design harder to evaluate without knowing the data story behind it.

## Slide 8: Data Is a Training Signal, Not Just a Corpus

A token is not just a token. In pretraining, the same piece of text can teach factual knowledge, writing style, task format, social bias, unsafe behavior, or a shortcut that only looks useful on a benchmark.

That is why raw corpus size is an incomplete description. The key question is what signal the example carries for the current training stage, and whether downstream evaluation confirms that the signal is useful.

This is also why curation cannot be judged only by how clean the text looks before training.

## Slide 9: Three Training Stages, Three Data Contracts

Think of the three rows here as three different contracts between data and model. Pretraining data teaches broad language and knowledge; SFT data teaches how to respond to tasks; preference and safety data teaches which responses are better or unacceptable.

Mixing those contracts up leads to confusion. A great pretraining document may be a bad instruction example, and a useful preference pair may tell us very little about broad domain coverage.

In the rest of the session, quality claims should always specify: which training stage and which behavior are being evaluated?

## Slide 10: Dataset Lifecycle: Where Decisions Enter

Let's make the lifecycle concrete.

This lifecycle is the backbone of the tutorial. Data decisions enter long before training begins: sourcing, parsing, filtering, deduplication, balancing, synthesis, evaluation, and release all change what the model can learn.

The important part is that none of these stages is neutral. A parser can lose tables; a filter can remove dialectal text; a dedup policy can change memorization; a benchmark can reward the wrong behavior.

The rest of the tutorial walks through concrete methods for making these interventions deliberate and measurable.

## Slide 11: GPT-3 and the Starting Point of Data Mixtures

Use GPT-3 and the Starting Point of Data Mixtures as a concrete example in the data lifecycle.

GPT-3 popularized large mixed pretraining corpora as a capability driver. The mixture includes filtered web, books, Wikipedia, and WebText-like sources. Taken together, the lesson is not only scale: composition and contamination became central concerns.

## Slide 12: T5 and C4: A Famous Model Depends on a Data Recipe

OK, this example shows how the data decision appears in an actual system.

For this case, start from the data choice, and then interpret the result through that choice.

T5 unifies tasks as text-to-text, but C4 makes the web corpus usable. C4 filtering choices affect language, toxicity, domains, and retained text. The model result is inseparable from the corpus construction recipe.

The result is useful because the data path is visible.

## Slide 13: C4 Documentation: Filtering Is a Large Intervention

Here is the main reason C4 Documentation belongs in the story.

For C4 Documentation, I would look first at the data recipe rather than the model name.

Corpus variants show that cleaning changes document and token counts sharply. That brings up the next issue: blocklists and heuristic filters remove non-neutral slices of the web. Practically, auditing removed data is part of responsible corpus construction.

The practical question is whether the data intervention helped for the reason claimed.

## Slide 14: The Pile: Mixture Design Is a Curriculum Decision

The Pile is worth pausing on because it shows exactly where data quality enters the system.

A pretraining corpus encodes what the model practices. The key point is that the Pile's 22-source mixture makes domains explicit. So the lesson is source weights matter for biomedical, legal, code, web, and academic behavior.

This case is useful because the data decision is measurable before model internals enter the discussion.

## Slide 15: LLaMA and Llama 2: Public Data Diets Meet Alignment Data

Let's make this concrete with LLaMA and Llama 2.

With LLaMA and Llama 2, the data idea turns into an actual recipe.

LLaMA-style models made public data recipes central to open model reproduction. The important caveat is that Llama 2 exposes the transition from pretraining data to SFT and RLHF loops. Alignment data is a continuing stream, not a one-time dataset.

The practical question is whether the data intervention helped for the reason claimed.

## Slide 16: Llama 2 Safety Data: Alignment Mixtures Are Tunable

Now let's look at Llama 2 Safety Data as a case study.

The useful part of Llama 2 Safety Data is not only the final score; it is the supervision object or data operation behind the result.

Safety and helpfulness move with data mixture choices. Just as importantly, more safety data is not automatically better without measuring trade-offs. That is why alignment curation needs explicit evaluation curves.

The structure in Llama 2 Safety Data is useful because behavior moves even when model architecture is held constant.

## Slide 17: Scaling Laws Made Data a Compute Variable

Scaling Laws Made Data a Compute Variable connects a broad claim about data to a concrete intervention.

Scaling laws connect loss to model size, data, and compute. Another thing to notice is that Chinchilla shifted attention toward token budgets and compute-optimal training. Data is inside the compute allocation problem, not outside it.

## Slide 18: Chinchilla: More Data, Smaller Model, Better Compute Use

Here is the main reason Chinchilla belongs in the story.

With Chinchilla, the data idea turns into an actual recipe.

Chinchilla corrected undertrained large-model regimes. The second point is that compute-optimal training requires matching parameters and token count. In data terms, this motivates evaluating data recipes under fixed compute.

The useful lesson is that data choices can be tested directly, not only inferred from model behavior.

## Slide 19: Data-Constrained Scaling: What Happens When Unique Tokens Run Out

Let's use Data-Constrained Scaling to ground the idea.

This case makes clear that data work changes the model, not just the dataset file.

Data scarcity changes the value of repeated epochs. Repetition can work for a while, then marginal value decays. That is why synthetic data and better selection become natural responses.

The structure in Data-Constrained Scaling is useful because behavior moves even when model architecture is held constant.

## Slide 20: DCLM: Benchmarking Data Recipes Under Fixed Training

DCLM is a good place to make one data move visible.

DCLM treats data construction as the experimental variable. The caveat is that the model, training recipe, and evaluation are held constant. For data construction, this becomes a template for credible data claims.

What matters here is that the data intervention can be evaluated before turning to model internals.

## Slide 21: Data Failures to Keep Visible

Use Data Failures to Keep Visible as a concrete example in the data lifecycle.

Memorization is not the same as bias or toxicity. It also shows that contamination can inflate evaluation without improving real capability. In practice, a curation pipeline needs multiple failure detectors.

## Slide 22: Part 1 Takeaways

Before moving on, let's compress the first part into a few working principles.

Part 1 closes by separating the thesis from the examples. The thesis is that data is not a passive input; it is one of the main ways behavior is shaped.

The examples showed three recurring questions: what distribution did the model practice on, what stage of training are we talking about, and what evidence tells us the data choice mattered?

That gives the motivation for Part 2, where the question becomes how to select and curate data deliberately.

## Slide 23: Transition to Selection

OK, now we move from the basic data-centric view into the first technical block: selection.

If raw web data is noisy, the first practical problem is deciding what to keep. Selection is about quality, uniqueness, coverage, safety, and value, so the next section moves from lifecycle framing to curation mechanisms.

## Slide 24: Part 2 Overview - Advanced Data Selection and Curation

OK, now we turn from motivation to selection and curation.

Part 2 is where we move from motivation to control. The question is no longer whether data matters; the question is how to choose which examples deserve to be in the training mixture.

Selection is not one operation. It includes cleaning, deduplication, quality scoring, diversity, domain balance, and target-task relevance. The case studies in this section show why those choices have to be measured rather than assumed.

## Slide 25: Selection Is a Sequence of Data Decisions

Selection Is a Sequence of Data Decisions gives vocabulary for the examples that follow.

Detect low-quality data, remove duplicates, balance domains, reduce harm. That brings up the next issue: Each decision has false positives and false negatives. Practically, good curation keeps metadata and provenance for later audits.

## Slide 26: Four Axes of Curation

Here are four axes that appear again and again in curation.

Quality asks whether an example teaches useful behavior. Deduplication asks whether it adds new signal. Diversity asks whether the mixture covers the domains, languages, and formats we care about. Safety asks whether the same pipeline is also controlling harm.

The important point is that these axes can disagree. A dataset can be clean but narrow, diverse but noisy, or safe but missing important capability coverage.

## Slide 27: From Rules to Models to Judges

From Rules to Models to Judges connects a broad claim about data to a concrete intervention.

Heuristics are cheap but brittle. The important caveat is that classifiers can learn target-specific quality signals. LLM judges are flexible but require calibration.

## Slide 28: Web Data Pipeline: Common Crawl Is Not Yet Training Data

Now let's follow the workflow for Web Data Pipeline.

The main idea in Web Data Pipeline is that data quality is enforced through a workflow, not one isolated filter.

Common Crawl needs extraction, language identification, filtering, deduplication, and regrouping. Just as importantly, infrastructure choices constrain feasible curation. That is why CCNet is a canonical early pipeline.

Each box in Web Data Pipeline marks a place where the pipeline can keep, transform, reject, or verify data.

## Slide 29: CCNet: Common Crawl to High-Quality Monolingual Data

CCNet is worth pausing on because it shows exactly where data quality enters the system.

CCNet combines paragraph hashing, language ID, LM filtering, and regrouping. Another thing to notice is that it demonstrates that scale is an engineering and data-science problem. The pipeline supports multilingual corpus construction.

The useful lesson is that data choices can be tested directly, not only inferred from model behavior.

## Slide 30: C4 Auditing: The Cost of a Clean Corpus

Let's make this concrete with C4 Auditing.

For C4 Auditing, I would look first at the data recipe rather than the model name.

Filtering removes noise but also shifts representation. The second point is that blocklists can disproportionately affect identity-related text. In data terms, dataset documentation should describe both retained and removed data.

A single result number is not enough here; the data path explains why the result should be trusted.

## Slide 31: Exact Deduplication and Near-Deduplication

Use Exact Deduplication and Near-Deduplication as a concrete example in the data lifecycle.

Exact duplicates waste compute and increase memorization risk. Near-duplicates create repeated gradients and contamination risk. That is why the duplicate definition must match the task and corpus scale.

## Slide 32: MinHash and LSH Mechanics

At this point, MinHash and LSH Mechanics turns the broad data-centric thesis into a practical design question.

Shingles convert text into comparable sets. The caveat is that MinHash approximates Jaccard similarity. For data construction, LSH makes near-duplicate search feasible at web scale.

## Slide 33: Lee et al.: Dedup Makes Language Models Better

Here is the main reason Lee et al. belongs in the story.

The reminder from this case is that data work changes the model, not just the dataset file.

Deduplication reduces memorization and improves training efficiency. It also shows that cluster-size evidence makes duplication measurable. In practice, dedup is a safety and evaluation control, not only storage cleanup.

The structure in Lee et al. is useful because behavior moves even when model architecture is held constant.

## Slide 34: Semantic Deduplication

The important move in Semantic Deduplication is to expose a data choice that is often left implicit.

Textual near-duplicate removal misses semantic redundancy. This changes the discussion. Embedding and clustering can remove examples that teach the same signal. Semantic pruning must avoid deleting minority topics or rare formulations.

## Slide 35: SemDeDup: Data-Efficient Learning at Web Scale

The practical reminder is that data work changes the model, not just the dataset file.

SemDeDup clusters embeddings and prunes within semantic clusters. It targets data efficiency rather than string duplication alone. Taken together, the key question is how much redundancy can be removed without losing coverage.

This gives a clean way to discuss data value before attributing everything to architecture.

## Slide 36: Diversity and Domain Balancing

The focus here is the teaching signal: what behavior the data rewards, and how that signal is validated.

A clean corpus can still be narrow. Domain mixture controls what capabilities receive training budget. Biomedical, legal, code, math, and multilingual data require separate coverage checks.

## Slide 37: FineWeb: Every Processing Step Should Show Lift

OK, this example shows how the data decision appears in an actual system.

FineWeb is useful because it treats every processing step as a hypothesis that should show downstream lift.

The work studies extraction, filtering, dedup granularity, and crawl history. One practical lesson is that global deduplication can hurt depending on crawl and domain behavior, so a good curation paper needs to report stepwise downstream effects.

This is why FineWeb is a strong selection example: the data decision is not assumed to be good; it is measured.

## Slide 38: FineWeb Dedup: When Global MinHash Can Be Worse

FineWeb Dedup is a nice example of why a clean-sounding rule is not always the right rule.

The scope of deduplication changes which repeated information remains. Old crawls and new crawls can carry different signal, so the right policy is empirical rather than obvious from cleanliness alone.

For the tutorial, the lesson is that curation policies need evidence under the target training setup.

## Slide 39: FineWeb-Edu: Quality as a Learned Signal

Let's use FineWeb-Edu to ground the idea.

FineWeb-Edu moves from hand-written heuristics toward learned quality signals.

Educational quality can be learned from labeled examples, but the classifier is itself a data product with its own bias. The same pattern can be adapted to medical, legal, code, or safety data only if the labels and audits are domain-aware.

So the useful takeaway is not just 'use a classifier'; it is to make the quality signal explicit and then validate what it selects.

## Slide 40: Dolma and OLMo: Reproducibility Is a Data Artifact

Let's make this concrete with Dolma and OLMo.

Dolma and OLMo is worth pausing on because it shows exactly where data quality enters the system.

Dolma exposes corpus composition and source categories. Just as importantly, OLMo links data, code, checkpoints, logs, and evaluations. That is why openness makes data-centric claims inspectable.

What matters here is that the data intervention can be evaluated before turning to model internals.

## Slide 41: RedPajama and Open Corpus Replication

Use RedPajama and Open Corpus Replication as a concrete example in the data lifecycle.

Replicating a strong model often starts with replicating its data recipe. Another thing to notice is that RedPajama shows the open-source pressure to document data mixtures. Modern open corpora increasingly publish quality signals and metadata.

## Slide 42: DCLM Quality Filtering: Classifier Choice Matters

OK, this example shows how the data decision appears in an actual system.

DCLM Quality Filtering is a good place to make one data move visible.

Different filtering classifiers can change downstream CORE and EXTENDED performance. A second point is that data quality cannot be judged by plausibility alone. In data terms, fixed-compute benchmarks make selection claims comparable.

The useful lesson is that data choices can be tested directly, not only inferred from model behavior.

## Slide 43: Meta-rater and Data Mixing as Optimization

With Meta-rater and Data Mixing as Optimization, we can see how raw material becomes a training signal.

Meta-rater scores pretraining data across professionalism, readability, reasoning, and cleanliness, then learns how to combine quality signals. That becomes useful when we connect it to the next point: DoReMi-style mixture optimization and Meta-rater share the same lesson: data composition can be learned from proxy evidence.

## Slide 44: Data Selection for SFT: Different Object, Same Principle

Data Selection for SFT shows how a data decision turns into a modeling result.

SFT examples are expensive because they encode task format and behavior. The caveat is that quality, complexity, diversity, and relevance are separate axes. For data construction, data volume is often less important than example value.

The practical lesson from Data Selection for SFT is to ask what kind of supervision changed and why it changed behavior.

## Slide 45: LIMA: Small Alignment Data Is a Hypothesis, Not a Slogan

Let's make this concrete with LIMA.

For this case, start from the data choice, and then interpret the result through that choice.

LIMA tests whether a small curated SFT set can align a strong base model. It also shows that the 1,000 examples are curated, not random. In practice, the lesson is about data quality and diversity under a strong pretrained prior.

This makes the evaluation question sharper: did the data choice change the intended behavior?

## Slide 46: LIMA Preference Evidence

This is less about the label alone and more about what the label teaches the model to do.

Human preference comparisons test whether small curated data transfers. This changes the discussion. The results are meaningful only against base model strength and evaluation protocol. This case motivates selective SFT data construction.

## Slide 47: AlpaGasus: Filter Alpaca by Response Quality

With AlpaGasus, the data idea turns into an actual recipe.

AlpaGasus uses an LLM grader to score Alpaca-style triples. It keeps fewer examples while improving judged output quality. Taken together, it is a simple entry point to automatic SFT data selection.

The result is useful because the data path is visible.

## Slide 48: AlpaGasus Results: Less Data, More Value

Now let's look at what the evidence says for AlpaGasus Results.

The evidence for AlpaGasus Results is about what became measurable in behavior.

There are two details to keep in mind. Judged response quality can improve with a smaller selected subset. Cost and training time are part of the data-value equation.

So the figure is the decision anchor: what changed in behavior, what changed in setup, and what changed first.

## Slide 49: DEITA: Complexity, Quality, and Diversity

Let's use DEITA to ground the idea.

DEITA shows how a data decision turns into a modeling result.

DEITA scores instruction data by complexity and quality. That brings up the next issue: Diversity-aware selection avoids near-redundant high-score examples. Practically, it turns SFT selection into a multi-objective optimization problem.

The main reason to include this work is the data lesson that transfers to other settings.

## Slide 50: DEITA Result Readout

Here the important move is to connect the data intervention to the measured behavior.

This evidence keeps the previous claim honest by showing what changed after the data intervention.

The useful contrast is simple: strong results can come from smaller selected SFT and DPO sets, but the outcome depends on learned scoring functions and diversity.

The readout should stay technical: what was measured, what was held constant, and what actually moved.

## Slide 51: LESS: Target-Conditioned Data Selection

Now let's look at LESS as a case study.

The useful part of LESS is not only the final score; it is the supervision object or data operation behind the result.

LESS selects examples by gradient similarity to target tasks. The important caveat is that it is not semantic search; it estimates influence on desired behavior. Target-conditioned selection is useful for specialized models.

The evidence becomes much stronger once the data recipe is visible.

## Slide 52: LESS Evidence: Capability-Specific Data Value

OK, this example shows how the data decision appears in an actual system.

For LESS Evidence, I would look first at the data recipe rather than the model name.

Selected subsets can beat full-data tuning for target tasks. Just as importantly, data value depends on the validation objective. This later motivates data-value evaluation platforms.

This gives a clean way to discuss data value before attributing everything to architecture.

## Slide 53: LLM-as-a-Judge for Curation

With LLM-as-a-Judge for Curation, we can see how raw material becomes a training signal.

LLM judges can score quality, helpfulness, safety, and preference. Another thing to notice is that judge prompts define the measurement, not just the model. Calibration against humans and bias tests are mandatory.

## Slide 54: MT-Bench and Chatbot Arena: Judge Calibration

Let's use MT-Bench and Chatbot Arena to ground the idea.

MT-Bench and Chatbot Arena is a good place to make one data move visible.

MT-Bench exposes position bias, verbosity bias, and domain failure modes. The second point is LLM-as-a-judge can work but cannot be treated as ground truth by default. In data terms, data filters based on judges inherit these measurement errors.

This case gives a concrete way to ask whether a data intervention is helping for the intended reason.

## Slide 55: Active Learning and Annotation Efficiency

Active Learning and Annotation Efficiency gives vocabulary for the examples that follow.

Selection can decide what humans should label next. Active learning maximizes learning per annotation dollar. That makes LLMs can propose, score, and route uncertain examples.

## Slide 56: Toxicity and Bias Filtering

The useful question is what supervision signal the data actually provides.

Safety filters must separate harmful content from identity mentions. The caveat is multilingual and dialect coverage changes risk. For data construction, filters should be audited for both removed data and remaining harm.

## Slide 57: Multilingual and Low-Resource Curation

Multilingual and Low-Resource Curation connects a broad claim about data to a concrete intervention.

Language identification and quality signals are weaker for low-resource languages. It also shows that filtering can remove precisely the text needed for inclusion. In practice, evaluation slices must be defined before aggressive filtering.

## Slide 58: Domain Data: Biomedical, Legal, Code, Math

Here is the main reason Domain Data belongs in the story.

For this case, start from the data choice, and then interpret the result through that choice.

Domain data is not a niche add-on when the target model needs specialized capability. This changes the discussion. Domain quality criteria differ from generic web cleanliness. Mixture and contamination controls become more important.

A single result number is not enough here; the data path explains why the result should be trusted.

## Slide 59: Multimodal Selection Overview

Treat Multimodal Selection Overview as a data-design problem first, not only as a modeling topic.

Image-text data adds alignment, image quality, watermark, duplicate, and safety signals. Text filters alone do not solve visual noise. Taken together, selection must coordinate visual and language embeddings.

## Slide 60: CLIP: Alignment as a Selection Signal

Let's make this concrete with CLIP.

CLIP is a good place to make one data move visible.

Contrastive training provides a practical image-text alignment score. CLIP scores became a building block for web-scale image-text curation. Alignment scores do not capture all visual quality or safety.

The metric is useful only when the construction recipe is visible.

## Slide 61: LAION-5B: CLIP-Filtered Web Image-Text Data

Now let's look at LAION-5B as a case study.

For LAION-5B, I would look first at the data recipe rather than the model name.

LAION turns Common Crawl image-text pairs into a massive open dataset. That brings up the next issue: The pipeline uses download, filtering, CLIP thresholding, and metadata. Practically, Open image-text data also exposes NSFW, watermark, and provenance concerns.

The metric is useful only when the construction recipe is visible.

## Slide 62: DataComp: Benchmarking Multimodal Data Recipes

DataComp is worth pausing on because it shows exactly where data quality enters the system.

DataComp fixes CLIP training while varying the selected data. The constraint is it turns image-text curation into a controlled benchmark. So the lesson is data recipe quality can beat unfiltered scale.

For the tutorial, the important lesson is not the paper name alone; it is the reusable data decision behind the result.

## Slide 63: DataComp Evidence: Better Data Beats More Data

Here is the main reason DataComp Evidence belongs in the story.

With DataComp Evidence, the data idea turns into an actual recipe.

Filtering results show that data recipe choices change downstream CLIP performance. The important caveat is that evaluation spans multiple tasks, not one validation set. The same benchmark idea will reappear in OpenDataArena.

The result is useful because the data path is visible.

## Slide 64: Aesthetic and Visual Quality Filters

The important move in Aesthetic and Visual Quality Filters is to expose a data choice that is often left implicit.

Low-resolution, blurry, watermarked, or corrupted images teach poor visual priors. Just as importantly, aesthetic scores are useful but culturally and domain biased. That is why quality filtering must preserve rare but valid visual domains.

## Slide 65: Multimodal Deduplication

Multimodal Deduplication gives vocabulary for the examples that follow.

Images require perceptual hashes or embedding-space near-duplicate search. Another thing to notice is that captions can be duplicated while images differ, and vice versa. Dedup policy affects diversity and memorization.

## Slide 66: OmniCorpus: Interleaved Web Documents Need Document-Level Selection

Now let's look at OmniCorpus as a case study.

With OmniCorpus, the data idea turns into an actual recipe.

OmniCorpus builds a 10B-level interleaved image-text corpus from large-scale web documents. The second point is interleaved data requires document-level extraction, filtering, and ordering rather than isolated image-text pairs. In data terms, this connects Conghui He's multimodal data-engineering line to Part 2 selection and Part 3 document synthesis.

The paper name is less important than the data operation it makes reusable.

## Slide 67: Data Selection Playbook

Data Selection Playbook connects a broad claim about data to a concrete intervention.

Start from a target capability and evaluation suite. Choose filters whose errors you can audit. That makes keep provenance and metadata so selection can be replayed.

## Slide 68: Part 2 Case Study Map

This map is a way to organize many works without flattening them into a list. The important question is where each work sits in the data lifecycle and what kind of decision it helps make.

The main clusters are: Web corpora: CCNet, C4, FineWeb, Dolma, RedPajama. Dedup/value: Lee, SemDeDup, LIMA, AlpaGasus, DEITA, LESS. Multimodal: CLIP, LAION, DataComp.

The map shows which detailed examples were covered and which part of the design space still needs tools or evaluation.

## Slide 69: Part 2 Takeaways

Let's pause here and collect what the selection examples have taught us.

This section gives a practical habit: do not ask whether data is good in the abstract. Ask whether it is valuable for a target capability under a controlled comparison.

Cleaning, deduplication, quality scoring, diversity, and relevance all remove or reweight examples. The reusable lesson is to measure those interventions rather than trust intuition.

With that in place, the argument moves from the claim to the mechanism.

## Slide 70: Intermission - From Finding Data to Creating Data

Now the tutorial changes gear: selection is not enough when the right data does not exist yet.

OK, this is the turning point of the tutorial. Up to now, we have mostly asked how to find better data inside existing corpora. That is already hard: we have seen filtering, deduplication, quality scoring, mixtures, and multimodal selection.

But many capabilities require data that is rare, expensive, or not naturally present in the raw web. The next part asks how to synthesize data responsibly, and how to verify that the synthetic data is actually teaching the intended behavior.

## Slide 71: Part 3 Overview - Data Synthesis for High-Quality Gaps

So, let's turn to data synthesis.

Part 3 begins from a different failure mode: sometimes the data we need is not sitting in a corpus waiting to be selected. The capability may require rare reasoning traces, verified code, agent trajectories, or multimodal examples.

The central question here is how to synthesize data without turning the model into a factory for unverified noise. The emphasis is on generators, filters, verifiers, and feedback loops.

## Slide 72: Why Synthesize Data?

At this point, Why Synthesize Data? turns the broad data-centric thesis into a practical design question.

Complex tasks often lack enough human-labeled examples. Strong models can distill behavior into weaker or specialized models. Synthesis allows controlled difficulty, style, domain, and format.

## Slide 73: Synthetic Data Is a Pipeline, Not a Dump

OK, this is where the idea becomes a process.

Think of Synthetic Data Is a Pipeline, Not a Dump as a process, not as a static architecture chart.

Seed, generate, filter, verify, balance, evaluate, and iterate. That brings up the next issue: The generator, prompt, temperature, and filter all define the dataset. Practically, provenance is necessary for reuse and debugging.

For Synthetic Data Is a Pipeline, Not a Dump, the practical question is where the workflow can fail before the model is even trained.

## Slide 74: FLAN and T0: Instruction Tuning Before Chat Models

For this case, start from the data choice, and then interpret the result through that choice.

Instruction tuning first emerged as multi-task natural language supervision. The key point is that tasks are rewritten into instruction-like prompts. That explains why post-training data is a format intervention.

The important caveat is that measurement and data construction have to be interpreted together.

## Slide 75: Self-Instruct: Bootstrapping Instruction Data

Let's make this concrete with Self-Instruct.

With Self-Instruct, the data idea turns into an actual recipe.

A model generates new instructions, instances, and outputs from seed tasks. The important caveat is that filtering removes invalid, duplicate, or low-quality generations. It made synthetic SFT data concrete for open research.

The practical lesson from Self-Instruct is to ask what kind of supervision changed and why it changed behavior.

## Slide 76: Self-Instruct Evidence: Where Useful Data Comes From

Now let's look at Self-Instruct Evidence as a case study.

Self-Instruct Evidence shows how a data decision turns into a modeling result.

Statistics show how many generated tasks survive filtering. Just as importantly, the filtering stage is as important as generation. That is why dataset audits provide a template for synthetic SFT reporting.

The main reason to include this work is the data lesson that transfers to other settings.

## Slide 77: Alpaca: Low-Cost Open Instruction Tuning

The reminder from this case is that data work changes the model, not just the dataset file.

Alpaca showed that Self-Instruct-style data could make LLaMA follow instructions. Another thing to notice is that the community impact came from a simple recipe and open artifacts. It also exposed risks around data provenance and evaluation quality.

This makes the evaluation question sharper: did the data choice change the intended behavior?

## Slide 78: WizardLM and Evol-Instruct: Engineering Harder Instructions

Here is the main reason WizardLM and Evol-Instruct belongs in the story.

WizardLM and Evol-Instruct is a good place to make one data move visible.

Evol-Instruct rewrites simple instructions into harder, more constrained variants. The second point is complexity is engineered through explicit operators. In data terms, harder data is useful only if it remains correct and diverse.

WizardLM and Evol-Instruct shows that synthesis quality is controlled by validation first, not by scale.

## Slide 79: Evol-Instruct Operators

Treat Evol-Instruct Operators as a data-design problem first, not only as a modeling topic.

Add constraints, deepen reasoning, increase specificity, or broaden context. Operators define the target distribution of difficulty. That is why verification is needed because complexity can create invalid tasks.

## Slide 80: Magpie: Self-Synthesis from an Aligned Model's Prior

Magpie is worth pausing on because it shows exactly where data quality enters the system.

Magpie prompts an aligned model with a chat-template prefix and lets it invent user turns. The caveat is that this reduces manual seed engineering. For data construction, it reframes aligned models as data generators.

This gives a clean way to discuss data value before attributing everything to architecture.

## Slide 81: Magpie Result Readout

OK, the recipe is clear; the next question is what changed in the results.

This figure asks a narrow question: which data choice changed the downstream result?

Synthetic instruction data quality depends on sampling and filtering. The immediate implication is results help compare self-synthesis against seed-based synthesis.

The takeaway from this chart is not a ranking; it is a contrast between a data operation and an observed behavior.

## Slide 82: TinyStories: Synthetic Data as a Controlled Science Experiment

OK, this example shows how the data decision appears in an actual system.

For this case, start from the data choice, and then interpret the result through that choice.

TinyStories constrains vocabulary and narrative style. This changes the discussion. The dataset lets researchers study what small models can learn. Synthetic data can be an experimental instrument, not only a scale substitute.

For the tutorial, the important lesson is not the paper name alone; it is the reusable data decision behind the result.

## Slide 83: Reasoning Data: Traces, Answers, and Verifiers

For this case, start from the data choice, and then interpret the result through that choice.

Reasoning data includes intermediate traces, final answers, and verification signals. A trace can teach useful decomposition or harmful rationalization. Taken together, verification determines whether synthesis scales safely.

The reusable lesson from Reasoning Data is that generation needs a validator, otherwise scale only multiplies uncertainty.

## Slide 84: Chain-of-Thought: Reasoning Traces Become a Data Format

Let's use Chain-of-Thought to ground the idea.

With Chain-of-Thought, the data idea turns into an actual recipe.

CoT prompting showed that intermediate reasoning improves performance on hard tasks. Traces changed what synthetic data should contain. The format later shaped reasoning SFT and distillation.

The metric is useful only when the construction recipe is visible.

## Slide 85: Chain-of-Thought Evidence

Chain-of-Thought Evidence gives vocabulary for the examples that follow.

Scaling and task difficulty interact with CoT benefits. That brings up the next issue: Reasoning traces are especially useful when the model can follow them. Practically, evaluation must distinguish trace quality from answer accuracy.

## Slide 86: Orca: Learn Explanation Traces, Not Just Answers

Orca shows how a data decision turns into a modeling result.

Orca uses rich teacher explanations as the distillation target. The constraint is it separates imitation of style from learning reasoning behavior. So the lesson is the data object is a response with detailed rationale.

A single result number is not enough here; the data path explains why the result should be trusted.

## Slide 87: Orca in the Instruction-Tuned Model Landscape

Orca in the Instruction-Tuned Model Landscape connects a broad claim about data to a concrete intervention.

The original comparison table positions Orca among instruction-tuned models. The important caveat is that teacher type and tuning data are central comparison axes. This helps interpret model claims as data claims.

## Slide 88: AlphaCode: Verifiers Convert Sampling Into Supervision

Here is the main reason AlphaCode belongs in the story.

For AlphaCode, I would look first at the data recipe rather than the model name.

Code generation uses large-scale sampling plus tests, clustering, and reranking. Just as importantly, test cases act as a verifier and selection mechanism. That is why code data links training data, benchmark data, and inference-time search.

The practical lesson from AlphaCode is to ask what kind of supervision changed and why it changed behavior.

## Slide 89: AlphaCode Problem Structure

Treat AlphaCode Problem Structure as a data-design problem first, not only as a modeling topic.

Competitive programming tasks include statements, examples, hidden tests, and constraints. Another thing to notice is that data is not just code; it includes problem context and executable validation. This makes code data a special case of verifiable synthesis.

## Slide 90: OpenMathInstruct-2: Math SFT as a Recipe Study

Let's make this concrete with OpenMathInstruct-2.

With OpenMathInstruct-2, the data idea turns into an actual recipe.

Math data synthesis depends on question generation, solution augmentation, and filtering. The second point is that teacher choice and format change downstream reasoning. In data terms, open math data is valuable because it exposes the recipe; it sets up CaCo's code-assisted verification loop.

The useful lesson is that data choices can be tested directly, not only inferred from model behavior.

## Slide 91: CaCo: Code-Assisted Chain-of-Thought Data

Now let's look at CaCo as a case study.

The useful part of CaCo is not only the final score; it is the supervision object or data operation behind the result.

CaCo uses code as an executable scaffold for generating instruction-CoT reasoning data. It validates reasoning traces through code execution and rule-based filtering before translating back into natural-language instructions and CoTs. That makes this a strong self-work example for the tutorial's verifier-guided synthesis theme.

CaCo shows that reusable methods come from clear data contracts, not from isolated model tricks.

## Slide 92: DeepSeek-R1: Reasoning From RL and Rejection Loops

Now let's follow the workflow for DeepSeek-R1.

The main idea in DeepSeek-R1 is that data quality is enforced through a workflow, not one isolated filter.

RL can elicit reasoning behaviors without only imitating human-written traces. The caveat is long trajectories and self-reflection become data signals. For data construction, distillation transfers reasoning behavior to smaller models.

Each box in DeepSeek-R1 marks a place where the pipeline can keep, transform, reject, or verify data.

## Slide 93: DeepSeek-R1 Aha Moment

With DeepSeek-R1 Aha Moment, we can see how raw material becomes a training signal.

Trace examples show self-correction emerging during training. It also shows that this trace should be treated as data evidence, not only as model behavior. In practice, the trace is useful only when it is excerpted cleanly rather than treated as a dumped paper table.

## Slide 94: OpenThoughts: Publish the Reasoning Data Recipe

Let's use OpenThoughts to ground the idea.

OpenThoughts shows how a data decision turns into a modeling result.

OpenThoughts emphasizes controlled experiments over sources, teachers, filters, and sampling. This changes the discussion. The contribution is a reproducible recipe, not just a data dump. It is a good community counterpart before introducing our multimodal reasoning-data work.

The practical lesson from OpenThoughts is to ask what kind of supervision changed and why it changed behavior.

## Slide 95: MMFineReason: Multimodal Reasoning Data with Selection

The reminder from this case is that data work changes the model, not just the dataset file.

MMFineReason targets the data gap behind open-source VLM reasoning: STEM diagrams, visual puzzles, games, and complex diagrams. The pipeline combines collection/standardization, long-form visually grounded CoT generation, and reasoning-quality plus difficulty-aware selection. Taken together, it is a direct overlap of Lijun Wu, Wentao Zhang, and Conghui He's work and fits the tutorial's selection-synthesis-tools thesis.

Takeaway here is consistency: define the supervision object, keep provenance, and then compare outcomes.

## Slide 96: Preference and Feedback Data Overview

The technical question is what the data teaches and how that teaching signal is checked.

Alignment data is structured: demonstrations, rankings, critiques, rubrics, and judge outputs. Preference data changes the supervision type. Algorithm simplification increases pressure on data quality.

## Slide 97: InstructGPT: The Canonical RLHF Pipeline

OK, this is where the idea becomes a process.

The value here is that each operator marks one decision boundary.

InstructGPT separates SFT demonstrations, preference rankings, reward modeling, and PPO. That brings up the next issue: Human feedback changes the target from next-token prediction to preferred behavior. Practically, the pipeline became the reference template for post-training.

For InstructGPT, the practical question is where the workflow can fail before the model is even trained.

## Slide 98: DPO: Algorithm Simplicity Makes Data Quality More Visible

For this case, start from the data choice, and then interpret the result through that choice.

DPO removes explicit reward modeling and RL from the training loop. The key point is that the pairwise preference data becomes the central supervision object. So the lesson is noisy or ambiguous preference pairs directly affect optimization.

A practical rule from this work: the supervision object should reflect the behavior to optimize.

## Slide 99: UltraFeedback: Scaled AI Feedback as a Data Factory

Let's use UltraFeedback to ground the idea.

With UltraFeedback, the data idea turns into an actual recipe.

UltraFeedback samples completions and annotates them with GPT-4 feedback. The important caveat is that it creates multi-dimensional preference and critique data. It became a widely used open preference-data source.

Without the recipe, the metric is hard to trust; with the recipe, the result becomes actionable.

## Slide 100: UltraFeedback Rubrics

For UltraFeedback Rubrics, focus on the data decision behind the headline result.

Feedback dimensions define what the model learns to prefer. Just as importantly, rubrics can encode helpfulness, honesty, instruction following, and safety. That is why AI feedback requires bias and calibration checks.

## Slide 101: GRA: Small-LLM Peer Review for Data Synthesis

With GRA, the data idea turns into an actual recipe.

GRA coordinates smaller LLMs as generator, reviewer, and adjudicator to synthesize data. Another thing to notice is that the point is cost-effective quality control: multiple specialized small models can approximate a larger teacher's data quality. This is a self-work bridge from preference/judge data to agentic synthesis workflows.

The reason GRA fits this tutorial is that it connects data construction, verification, and reuse.

## Slide 102: Agentic Data Synthesis Overview

At this point, Agentic Data Synthesis Overview turns the broad data-centric thesis into a practical design question.

Some examples require planning, tools, browsing, code execution, or multi-step workflows. The second point is that a single prompt-response pair may not capture the right supervision. In data terms, agentic synthesis creates tasks, trajectories, UI actions, environment states, answers, and feedback.

## Slide 103: AgentInstruct: Synthetic Data as Agent Workflow

The useful way to think about this is as a sequence of decisions, not just a diagram.

AgentInstruct is useful because it shows where a data recipe becomes executable.

AgentInstruct generates teaching data from raw sources using agentic flows. The data targets multiple skills, not a single chat behavior. That makes it a representative frontier example for agent and tool data.

The feedback line in AgentInstruct is essential. Without it, this stays a static diagram instead of becoming a method.

## Slide 104: AgentInstruct Capability Coverage

The important move in AgentInstruct Capability Coverage is to expose a data choice that is often left implicit.

Generated data is organized by capability flow. The caveat is that capability tables help verify coverage beyond aggregate metrics. For data construction, this pattern is useful before moving to GUI and web agents, where task coverage and action coverage must both be measured.

## Slide 105: Multimodal Synthesis Overview

Multimodal Synthesis Overview gives vocabulary for the examples that follow.

Multimodal synthesis includes images, captions, VQA, grounding, charts, and documents. It also shows that the output needs visual correctness and text correctness. In practice, synthetic multimodal reasoning data, as in MMFineReason, requires stronger grounding and difficulty-aware selection than plain text.

## Slide 106: Text-to-Image for Targeted Visual Data

The useful question is what supervision signal the data actually provides.

Generators can create images for rare concepts, styles, or controlled attributes. This changes the discussion. Useful training data needs prompt, image, caption, and quality metadata. Synthetic images can fill gaps but may introduce generator artifacts.

## Slide 107: Hard Negatives for Contrastive Learning

Hard Negatives for Contrastive Learning connects a broad claim about data to a concrete intervention.

Synthetic or mined negatives can teach fine-grained visual distinctions. Hard negatives must be plausible but wrong. Taken together, poor negative design can teach shortcuts.

## Slide 108: Synthetic Captions for Dense Supervision

The point of Synthetic Captions for Dense Supervision is to make the data operation visible before discussing model behavior.

VLMs can replace weak alt-text with detailed captions. Captions should capture objects, relations, attributes, and context. Caption hallucination requires cross-checking against the image.

## Slide 109: Synthetic VQA and Answer-First Generation

Treat Synthetic VQA and Answer-First Generation as a data-design problem first, not only as a modeling topic.

VQA data can be generated from images, captions, or structured labels. That brings up the next issue: Answer-first generation can reduce hallucinated labels. Practically, evaluation needs both language and visual grounding checks.

## Slide 110: Grounded Labels: Boxes, Regions, and Referring Expressions

For this case, start from the data choice, and then interpret the result through that choice.

Region-level supervision differs from image-level captions. The key point is that boxes, masks, referring expressions, and dense labels have separate error modes. So the lesson is synthetic grounding data needs geometry-aware validation.

The limitation matters as much as the intervention: the metric only tells a useful story when the data recipe is visible.

## Slide 111: ChartVerse and Programmatic Visual Reasoning Data

Use ChartVerse and Programmatic Visual Reasoning Data as a concrete example in the data lifecycle.

ChartVerse synthesizes complex chart reasoning data from executable programs and source tables. The important caveat is that answer-first generation and consistency checks reduce hallucinated visual QA labels. This is a strong overlap work across the presenters for multimodal reasoning-data synthesis.

## Slide 112: Interleaved Image-Text and Document Synthesis

OK, the question here is what becomes repeatable in the workflow.

Interleaved image-text and document synthesis is useful when the target model needs to read across modalities, not just caption isolated images.

The data object is a document-like sequence: text, figures, tables, screenshots, layout, and sometimes long-range references between them. That makes validation harder, because the example has to preserve both local labels and global document structure.

This prepares the move into agent and web data, where the supervision object becomes even more structured: a task plus a trajectory through an environment.

## Slide 113: Multilingual Synthesis and Aya-Style Coverage

With Multilingual Synthesis and Aya-Style Coverage, we can see how raw material becomes a training signal.

Low-resource languages need community contribution, translation, and synthesis. Another thing to notice is that quality control must be language-specific. Inclusion requires measuring coverage, not just adding examples.

## Slide 114: GUI and Web Agent Data: Tasks, Trajectories, and Verifiers

Let's use GUI and Web Agent Data to ground the idea.

Agent data belongs in this tutorial because it changes the unit of supervision. Data collection is no longer only prompts and answers; it is tasks, observations, actions, state transitions, and success checks.

Mind2Web and Android in the Wild show the data side: real websites or apps, natural-language goals, and action traces. WebArena, WebVoyager, WorkArena, OSWorld, and WindowsWorld show the evaluation side: the trajectory has to work inside an executable environment, not only look plausible as text.

For data synthesis, the important object is therefore a verified trajectory. The generator can propose a task and a sequence of actions, but the verifier has to check whether the environment state actually reaches the goal.

## Slide 115: Risks in Synthetic Data

Risks in Synthetic Data gives vocabulary for the examples that follow.

Synthetic data can amplify model errors and biases. Self-training loops risk collapse or homogenization. That is why leakage, contamination, and unlicensed source use must be controlled.

## Slide 116: Synthesis Method Selection Matrix

Now let's translate the discussion into a practical choice.

Before leaving synthesis, it helps to choose methods by the kind of missing data we are trying to create.

If the target is instruction following, self-instruction or teacher generation may be enough, but filtering is still necessary. If the target is reasoning, code, or math, verifiers become central. If the target is multimodal or agent behavior, the data object has to include grounding, state, and success checks.

So the choice is not synthetic versus non-synthetic. The choice is which generator, validator, and evaluation loop match the capability gap.

## Slide 117: Part 3 Case Study Map

This map is a way to organize many works without flattening them into a list. The important question is where each work sits in the data lifecycle and what kind of decision it helps make.

The main clusters are: Instruction: FLAN/T0, Self-Instruct, Alpaca, WizardLM, Magpie. Reasoning/code: CoT, Orca, AlphaCode, OpenMathInstruct, CaCo, DeepSeek-R1, OpenThoughts. Preference/agentic/multimodal: InstructGPT, DPO, UltraFeedback, GRA, AgentInstruct, Mind2Web/WebArena, Android in the Wild/OSWorld, MMFineReason, ChartVerse.

The map shows which detailed examples were covered and which part of the design space still needs tools or evaluation.

## Slide 118: Part 3 Takeaways

Before moving to tools, let's summarize what responsible synthesis requires.

For synthesis, the lesson is that generated data is useful only when the missing capability is defined clearly and the pipeline contains verification.

Seed prompts, self-synthesis, reasoning traces, preference feedback, multimodal generation, and agent trajectories all need different validators. Without that validator, scale can simply manufacture more noise.

The last major step is to make these decisions operational, reproducible, and visible.

## Slide 119: Transition to Tools

OK, now we move from methods into infrastructure.

Selection and synthesis methods become useful only when they are executable. Tools make data recipes reproducible, inspectable, and reusable, so the final technical section maps these methods into an open-source stack.

## Slide 120: Part 4 Overview - Open-Source Tools and Platforms

OK, now we turn from methods to the tool layer that makes them usable.

Part 4 is about making the previous two sections usable. A clever selection method or synthesis recipe is hard to trust if it lives only in a paper paragraph or a one-off script.

The tool layer gives us shared interfaces, executable workflows, document parsing, dataset lineage, and controlled evaluation. This is where data-centric research becomes data engineering.

## Slide 121: The Practical Tool Stack

Now let's make the tool discussion practical.

This is the bridge from research ideas to day-to-day data engineering. A practical stack needs loaders, parsers, deduplication, quality controls, workflow execution, evaluation, and release infrastructure.

The point is not that every team must use exactly these tools. The point is that selection and synthesis become trustworthy only when the surrounding tooling preserves provenance, exposes intermediate decisions, and makes reruns possible.

## Slide 122: Hugging Face Datasets as the Baseline Interface

We start with the dataset interface that many people already know.

Hugging Face Datasets is the baseline interface many people already know, so it is a good place to start the tools section. It gives a common way to load, transform, stream, and share datasets.

At the same time, it is not the whole data engine. For this tutorial, its role is to show the interface layer: once data can be loaded and transformed consistently, curation experiments become easier to compare and reproduce.

## Slide 123: text-dedup and cleanlab: Practical Quality Controls

Now let's look at text-dedup and cleanlab from the tooling perspective.

The reason to include text-dedup and cleanlab is practical: it turns a data idea into something a team can actually run.

text-dedup operationalizes exact and fuzzy deduplication. The important caveat is that cleanlab helps identify label and data-quality issues. These tools cover recurring operations in real pipelines.

For tools, the same evidence discipline applies as for papers: what changes, what stays fixed, what can be rerun.

## Slide 124: DataFlow: Executable Data Recipes

Now let's look at DataFlow as the executable workflow layer.

DataFlow is where the tutorial's data recipes become executable. Instead of leaving a recipe as prose, the system represents generation, cleaning, filtering, and evaluation as pipeline operators.

That matters because the same data idea can then be rerun, inspected, and modified. The practical lesson is simple: if a data method cannot be executed and audited, it is hard to compare against the next method.

This presentation treats DataFlow as infrastructure for scientific iteration, not as a detour from the modeling story.

## Slide 125: DataFlow-Agent: Natural Language to Verified Pipeline

OK, this is where the idea becomes a process.

The main idea in DataFlow-Agent is that data quality is enforced through a workflow, not one isolated filter.

DataFlow-Agent maps an intent into a DAG of operators. Another thing to notice is that verification turns LLM-generated workflows into executable data pipelines. This connects agentic synthesis with reproducible data engineering.

For DataFlow-Agent, the practical question is where the workflow can fail before the model is even trained.

## Slide 126: MinerU: Document Parsing as Data Intake

Now let's look at MinerU from the tooling perspective.

For MinerU, the useful question is where it sits in the data workflow.

Many valuable datasets begin as PDFs, documents, tables, formulas, and figures. The second point is that MinerU converts complex documents into structured training-ready content. In data terms, this is the intake layer for document and multimodal data pipelines.

The workflow is the point here. The tool functions as an operational control for repeatable data work.

## Slide 127: MinerU Data Curation Pipeline

The useful way to think about this is as a sequence of decisions, not just a diagram.

The value here is that each operator marks one decision boundary.

Document parsing quality depends on curated layout, formula, table, and OCR data. That becomes useful when we connect it to the next point: MinerU is itself a data-engineering story.

The feedback line in MinerU Data Curation Pipeline is essential. Without it, this stays a static diagram instead of becoming a method.

## Slide 128: OmniDocBench and MinerU2.5-Pro: Difficulty-Aware Document Data

Now let's connect document parsing back to data construction.

OmniDocBench and MinerU2.5-Pro make the document-data story more concrete. Document parsing is not one uniform task; pages vary by layout, formulas, tables, figures, reading order, and visual complexity.

The data decision here is difficulty awareness. If we know which document elements and page types are hard, we can sample, annotate, and evaluate them deliberately instead of hoping a larger parser learns them by accident.

This connects back to the lifecycle: evaluation is not only a final score, but a guide for building the next round of document data.

## Slide 129: OpenDataLab, DSDL, and WanJuan: Data Ecosystem Layer

OK, this is the open-data infrastructure layer.

These are ecosystem components rather than one product pitch. OpenDataLab gives the community and infrastructure context for open datasets. DSDL gives a standard way to describe multimodal dataset structure. WanJuan-style corpus work connects open data infrastructure to large-model training.

The tutorial reason to include this layer is reproducibility. Once datasets become structured, documented, and shareable, selection and synthesis methods can be compared more fairly across teams.

## Slide 130: OpenDataArena: Evaluating Data Value

Now let's look at OpenDataArena as the evaluation side of the stack.

OpenDataArena matters here because it makes a data decision repeatable rather than anecdotal.

Put the two together: OpenDataArena evaluates the value of post-training datasets under controlled conditions, while it makes data comparisons visible through leaderboards and lineage.

The value is in repeatability: can someone else reproduce this step from the artifact and log.

## Slide 131: OpenDataArena Leaderboard and Lineage

Let's use this result as a check on the data claim.

This evidence is useful because it ties a data operation to an observed capability shift.

Start with the setup: leaderboards convert data recipes into comparable evidence. Then the reason it matters is lineage helps explain why a dataset works, not only that it ranks high.

Treat the result as evidence about a data decision, not as a leaderboard claim by itself.

## Slide 132: Closing the Data Loop

Now let's follow the workflow for Closing the Data Loop.

In Closing the Data Loop, start at the input end and notice every transform, filter, or verifier before the model.

Evaluation results should feed back into data construction. ODA-Math and ODA-Mixture-style cases show data improvement as iteration. The key idea is moving from scoring datasets to building better datasets.

Each box in Closing the Data Loop marks a place where the pipeline can keep, transform, reject, or verify data.

## Slide 133: Closing the Data Loop Result Readout

OK, the recipe is clear; the next question is what changed in the results.

Here we move from recipe to readout. The table or plot matters because it makes the data claim falsifiable.

Result tables make closed-loop construction measurable. That becomes useful when we connect it to the next point: the important pattern matters more than every individual number.

Read the axes before the method names; the gain only makes sense after the intervention is clear.

## Slide 134: How the Three Presenters' Work Overlaps

Here the presenters' work comes back into one lifecycle: data intake and infrastructure, selection, processing workflows, synthesis, and finally evaluation with a feedback loop.

The useful point is the overlap. OpenDataLab, DSDL, WanJuan, OmniCorpus, and MinerU make raw documents and corpora usable. Meta-rater represents selection. DataFlow is the executable workflow layer. CaCo, GRA, MMFineReason, and ChartVerse show verified synthesis. OpenDataArena closes the loop by measuring data value.

That structure is why the tutorial can include our own work without turning into a project list: each project occupies a different part of the same data stack.

## Slide 135: A Reproducible Tutorial Pipeline

The useful way to think about this is as a sequence of decisions, not just a diagram.

The main idea in A Reproducible Tutorial Pipeline is that data quality is enforced through a workflow, not one isolated filter.

Ingest with document/data tools. The important caveat is that select and synthesize with executable recipes. Evaluate data value and iterate.

The feedback line in A Reproducible Tutorial Pipeline is essential. Without it, this stays a static diagram instead of becoming a method.

## Slide 136: Part 4 Takeaways

Let's close the tools section by pulling the operational lessons together.

For the tools section, the core lesson is reproducibility. Data decisions should leave behind enough structure for another team to inspect, rerun, and improve them.

That means provenance, executable workflows, document parsing, dataset lineage, and evaluation are not administrative details. They are what make selection and synthesis scientifically usable.

Now close the tutorial by turning the methods into practical decisions.

## Slide 137: Part 5 Overview - Conclusion and Q&A

Now let's step back and close the tutorial.

At this point, the goal is to reconnect all the details back to the thesis: selection, synthesis, and tools are not separate topics; they are one data-centric stack.

We have covered how to choose data, how to create missing data, and how to make the process reproducible. The remaining discussion turns that into takeaways, a decision matrix, and open discussion.

## Slide 138: Five Takeaways for Attendees

Let me summarize the full tutorial in five takeaways.

The full tutorial compresses into five practical takeaways. The starting move is to define the target capability before building or collecting data. Without that target, quality and diversity are impossible to judge.

Four habits then matter: measure data decisions under controlled evaluation, treat synthetic data as a verified pipeline, preserve provenance and lineage, and iterate from data value back to data construction. These habits are what make data work scientific rather than accidental.

These habits lead directly to a decision matrix for choosing a data method.

## Slide 139: Decision Matrix for Building an LLM Dataset

To make those takeaways actionable, here is a simple decision matrix.

This matrix is meant to be practical. When building a dataset, the first question is not which method is fashionable. The first question is what kind of data problem you have.

If useful data exists but is noisy, selection and curation are the right starting point. If the capability is missing, then synthesis needs verifiers. If value is unclear, controlled evaluation should come before scaling. And if the pipeline is ad hoc, the work should move into tools so it can be rerun and compared.

The key decision habit is to diagnose the data problem before choosing the data method.

## Slide 140: The Future Role: AI Data Curator

The last conceptual point is about the role this creates for data work.

The forward-looking role is the AI data curator. This is not only someone who cleans files. It is someone who designs data strategy, measures data value, uses synthesis where appropriate, and keeps provenance and safety visible.

The important point is the partnership. AI systems can help search, filter, generate, and scale data operations, but humans still define goals, constraints, evaluation standards, and acceptable risk. Better models will increasingly come from better data loops, not only larger model runs.

## Slide 141: Suggested Reading Map

Finally, here is a reading map for follow-up.

This reading map is mainly for follow-up after the tutorial. The left column gives foundations and pretraining references; the middle column focuses on selection and curation; the right column collects synthesis, preference data, tools, and agent data.

It is not a complete bibliography; it is a route map. For pretraining mixtures, start from the left column. For data value and filtering, start from the middle column. For alignment, reasoning, or agents, trace the right column backward to selection and evaluation.

This map can serve as a reading guide, and the remaining time can go to questions.

## Slide 142: Q&A

OK, let's stop here and open the discussion.

Now we can move into discussion. Useful questions are usually concrete: a domain where data is scarce, a model behavior that is hard to improve, a pipeline that is hard to reproduce, or an evaluation result that does not explain what to do next.

The loop on the right is also a prompt for questions. Are you stuck at selection, synthesis, curation, evaluation, or deployment? Each point in the loop suggests a different technical tool and a different failure mode.

Thank you for joining the tutorial. Discussion is welcome on papers, datasets, tools, or your own use cases.
