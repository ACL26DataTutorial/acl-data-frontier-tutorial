# The Data Frontier for Large Language Models: Selection, Synthesis, and Tools

Deck status: outline draft for approval. No `deck_spec.json`, prompt jobs, slide images, speaker notes, or PPTX have been generated.

Source proposal: `/Users/apeters/Downloads/acl26_tutorial.pdf`

Target: ACL 2026 tutorial, around 3 hours. The proposal sections sum to 190 minutes, so this draft uses 142 slides, designed for a 180-190 minute delivery with selective pacing.

Visual/content policy:
- Use `codex-ppt` image-based slides and `codex-gpt-image` local PNG generation after approval.
- Use old deck only as a content/material index, not as final style.
- Use original paper figures as evidence where useful, but crop and recompose them cleanly; avoid dumping dense screenshots.
- Present community work broadly; include the presenters' own projects where they complete the data lifecycle story.
- Keep Wentao Zhang-related content visible but moderate, mainly through DataFlow as the pipeline layer.

## Slide 1: The Data Frontier for Large Language Models
- Key points:
  - Selection, synthesis, and tools as the new data-centric stack for LLMs.
  - ACL 2026 tutorial, 3-hour structure.
  - Presenters: Lijun Wu, Wentao Zhang, Conghui He.
- Visual idea: Clean title slide with a data lifecycle loop: source -> select -> synthesize -> evaluate -> build.
- Layout role and intent: Cover; establish topic and scope.
- Required images: none.

## Slide 2: Presenter Expertise as a Data Lifecycle Stack
- Key points:
  - Lijun Wu: data value evaluation, OpenDataArena, CaCo/MMFineReason, GRA, reasoning-data synthesis.
  - Wentao Zhang: DataFlow and data-centric AI systems; keep as pipeline layer.
  - Conghui He: MinerU, OpenDataLab, OmniDocBench/OmniCorpus, MMFineReason, GRA.
- Visual idea: Three-column stack mapped to lifecycle layers, not a biography wall.
- Layout role and intent: Presenter framing; show credibility without over-promoting.
- Required images: optional logos/homepage screenshots later.

## Slide 3: Tutorial Roadmap and Timing
- Key points:
  - Part 1: data-centric view and data diets.
  - Part 2: advanced selection and curation.
  - Part 3: synthesis for high-quality gaps.
  - Part 4: tools and platforms; Part 5: wrap-up.
- Visual idea: Horizontal agenda with 25/70/70/20/5 minute blocks.
- Layout role and intent: Agenda; align with proposal.
- Required images: none.

## Slide 4: What Attendees Should Be Able to Do
- Key points:
  - Diagnose which data object a model capability needs.
  - Choose a selection or synthesis method with evidence.
  - Build a reproducible data pipeline rather than a one-off dataset.
- Visual idea: Three outcome cards: diagnose, choose, operationalize.
- Layout role and intent: Learning objectives.
- Required images: none.

## Slide 5: How to Read the Case Studies
- Key points:
  - Each work is read as a data decision plus an empirical readout.
  - Impact is inferred from adoption, institution, benchmark role, citations when robust, and open assets.
  - The tutorial emphasizes trade-offs rather than a single winning recipe.
- Visual idea: Paper-readout template: decision -> method -> evidence -> limitation.
- Layout role and intent: Meta-frame for the rest of the deck.
- Required images: none.

## Slide 6: Part 1 Overview - The Data-Centric View
- Key points:
  - Data is no longer a static ingredient after model design.
  - Pretraining, SFT, preference data, and evaluation data teach different behaviors.
  - The rest of the tutorial is organized around the dataset lifecycle.
- Visual idea: Section divider with lifecycle loop.
- Layout role and intent: Part 1 divider.
- Required images: none.

## Slide 7: From Model-Centric to Data-Centric LLM Development
- Key points:
  - Model architecture improvements now interact tightly with data quality and mixture.
  - Reasoning, instruction following, safety, and domain skill are data-shaped capabilities.
  - Failures often trace to data: contamination, memorization, bias, toxicity, missing domains.
- Visual idea: Before/after split: parameter race vs data flywheel.
- Layout role and intent: Motivation.
- Required images: none.

## Slide 8: Data Is a Training Signal, Not Just a Corpus
- Key points:
  - A token can teach knowledge, style, skill, safety, or a spurious shortcut.
  - The same source can be useful or harmful depending on objective and model stage.
  - Data curation must be evaluated through downstream behavior.
- Visual idea: One document decomposed into signals and risks.
- Layout role and intent: Concept explanation.
- Required images: none.

## Slide 9: Three Training Stages, Three Data Contracts
- Key points:
  - Pretraining data supplies broad knowledge and language patterns.
  - SFT data teaches task format and instruction following.
  - Preference and safety data teach comparative judgments and refusal boundaries.
- Visual idea: Three lanes: pretrain, SFT, preference/RLHF/DPO.
- Layout role and intent: Core framework.
- Required images: none.

## Slide 10: Dataset Lifecycle: Where Decisions Enter
- Key points:
  - Sourcing, parsing, filtering, deduplication, balancing, synthesis, evaluation, release.
  - Every stage creates bias and capability consequences.
  - Selection and synthesis are complementary interventions.
- Visual idea: Pipeline with intervention markers.
- Layout role and intent: Lifecycle map.
- Required images: none.

## Slide 11: GPT-3 and the Starting Point of Data Mixtures
- Key points:
  - GPT-3 popularized large mixed pretraining corpora as a capability driver.
  - The mixture includes filtered web, books, Wikipedia, and WebText-like sources.
  - The lesson is not only scale: composition and contamination became central concerns.
- Visual idea: Data mixture map with caution badges.
- Layout role and intent: Historical anchor.
- Required images: none.

## Slide 12: T5 and C4: A Famous Model Depends on a Data Recipe
- Key points:
  - T5 unifies tasks as text-to-text, but C4 makes the web corpus usable.
  - C4 filtering choices affect language, toxicity, domains, and retained text.
  - The model result is inseparable from the corpus construction recipe.
- Visual idea: T5 task interface plus C4 cleaning funnel.
- Layout role and intent: Case study.
- Required images:
  - T5 text-to-text figure; strict evidence asset; crop and recompose cleanly.
    ![T5 Figure]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/t5_fig1_text_to_text.png )

## Slide 13: C4 Documentation: Filtering Is a Large Intervention
- Key points:
  - Corpus variants show that cleaning changes document and token counts sharply.
  - Blocklists and heuristic filters remove non-neutral slices of the web.
  - Auditing removed data is part of responsible corpus construction.
- Visual idea: Corpus-size table translated into a funnel with audit notes.
- Layout role and intent: Evidence readout.
- Required images:
  - C4 corpus statistics table; strict evidence asset; preserve numbers.
    ![C4 Table]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/c4_table1_corpus_stats.png )

## Slide 14: The Pile: Mixture Design Is a Curriculum Decision
- Key points:
  - A pretraining corpus encodes what the model practices.
  - The Pile's 22-source mixture makes domains explicit.
  - Source weights matter for biomedical, legal, code, web, and academic behavior.
- Visual idea: Treemap plus capability tags.
- Layout role and intent: Case study.
- Required images:
  - The Pile treemap; strict evidence asset.
    ![Pile Treemap]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/pile_fig1_treemap.png )

## Slide 15: LLaMA and Llama 2: Public Data Diets Meet Alignment Data
- Key points:
  - LLaMA-style models made public data recipes central to open model reproduction.
  - Llama 2 exposes the transition from pretraining data to SFT and RLHF loops.
  - Alignment data is a continuing stream, not a one-time dataset.
- Visual idea: Public pretraining mixture feeding a chat alignment loop.
- Layout role and intent: Case study bridge.
- Required images:
  - Llama 2 training pipeline; strict evidence asset.
    ![Llama 2 Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/llama2_fig4_training_pipeline.png )

## Slide 16: Llama 2 Safety Data: Alignment Mixtures Are Tunable
- Key points:
  - Safety and helpfulness move with data mixture choices.
  - More safety data is not automatically better without measuring trade-offs.
  - Alignment curation needs explicit evaluation curves.
- Visual idea: Safety/helpfulness trade-off curve with speaker callouts.
- Layout role and intent: Evidence readout.
- Required images:
  - Llama 2 safety scaling figure; strict evidence asset.
    ![Llama 2 Safety]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/llama2_fig15_safety_scaling.png )

## Slide 17: Scaling Laws Made Data a Compute Variable
- Key points:
  - Scaling laws connect loss to model size, data, and compute.
  - Chinchilla shifted attention toward token budgets and compute-optimal training.
  - Data is inside the compute allocation problem, not outside it.
- Visual idea: Model size vs tokens vs compute triangle.
- Layout role and intent: Concept explanation.
- Required images: none.

## Slide 18: Chinchilla: More Data, Smaller Model, Better Compute Use
- Key points:
  - Chinchilla corrected undertrained large-model regimes.
  - Compute-optimal training requires matching parameters and token count.
  - This motivates evaluating data recipes under fixed compute.
- Visual idea: Scaling frontier with highlighted Chinchilla point.
- Layout role and intent: Case study.
- Required images:
  - Chinchilla scaling figure; strict evidence asset.
    ![Chinchilla Scaling]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/chinchilla_fig1_scaling.png )

## Slide 19: Data-Constrained Scaling: What Happens When Unique Tokens Run Out
- Key points:
  - Data scarcity changes the value of repeated epochs.
  - Repetition can work for a while, then marginal value decays.
  - Synthetic data and better selection become natural responses.
- Visual idea: Unique data pool plus repeated-token decay curve.
- Layout role and intent: Scaling bridge.
- Required images: none.

## Slide 20: DCLM: Benchmarking Data Recipes Under Fixed Training
- Key points:
  - DCLM treats data construction as the experimental variable.
  - The model, training recipe, and evaluation are held constant.
  - This becomes a template for credible data claims.
- Visual idea: Candidate pool -> selection recipe -> fixed train -> evaluation.
- Layout role and intent: Benchmark design.
- Required images:
  - DCLM workflow; strict evidence asset.
    ![DCLM Workflow]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/dclm_fig2_workflow.png )

## Slide 21: Data Failures to Keep Visible
- Key points:
  - Memorization is not the same as bias or toxicity.
  - Contamination can inflate evaluation without improving real capability.
  - A curation pipeline needs multiple failure detectors.
- Visual idea: Four failure cards with examples.
- Layout role and intent: Risk taxonomy.
- Required images: none.

## Slide 22: Part 1 Takeaways
- Key points:
  - Data choices are model-design choices.
  - Training stages consume different data objects.
  - Selection and synthesis should be evaluated through downstream behavior.
- Visual idea: Three takeaway cards.
- Layout role and intent: Part summary.
- Required images: none.

## Slide 23: Transition to Selection
- Key points:
  - If raw web data is noisy, the first problem is deciding what to keep.
  - Selection is about quality, uniqueness, coverage, safety, and value.
  - The next section moves from lifecycle framing to curation mechanisms.
- Visual idea: Noisy haystack with selected training needles.
- Layout role and intent: Transition.
- Required images: none.

## Slide 24: Part 2 Overview - Advanced Data Selection and Curation
- Key points:
  - Selection converts noisy candidates into useful training mixtures.
  - Text and multimodal data share the same goals but use different signals.
  - Each method needs an empirical readout.
- Visual idea: Section divider with selection engine.
- Layout role and intent: Part 2 divider.
- Required images: none.

## Slide 25: Selection Is a Sequence of Data Decisions
- Key points:
  - Detect low-quality data, remove duplicates, balance domains, reduce harm.
  - Each decision has false positives and false negatives.
  - Good curation keeps metadata and provenance for later audits.
- Visual idea: Decision chain with audit trail.
- Layout role and intent: Overview.
- Required images: none.

## Slide 26: Four Axes of Curation
- Key points:
  - Quality: does the example teach useful behavior?
  - Deduplication: does the example add new signal?
  - Diversity: does the mixture cover desired domains and languages?
  - Safety: does it reduce harmful or biased behavior?
- Visual idea: 2x2 curation control panel.
- Layout role and intent: Taxonomy.
- Required images: none.

## Slide 27: From Rules to Models to Judges
- Key points:
  - Heuristics are cheap but brittle.
  - Classifiers can learn target-specific quality signals.
  - LLM judges are flexible but require calibration.
- Visual idea: Three-step evolution: rules, classifier, judge.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 28: Web Data Pipeline: Common Crawl Is Not Yet Training Data
- Key points:
  - Common Crawl needs extraction, language identification, filtering, deduplication, and regrouping.
  - Infrastructure choices constrain feasible curation.
  - CCNet is a canonical early pipeline.
- Visual idea: Raw web pages transformed into cleaned shards.
- Layout role and intent: Web corpus setup.
- Required images: none.

## Slide 29: CCNet: Common Crawl to High-Quality Monolingual Data
- Key points:
  - CCNet combines paragraph hashing, language ID, LM filtering, and regrouping.
  - It demonstrates that scale is an engineering and data-science problem.
  - The pipeline supports multilingual corpus construction.
- Visual idea: Original CCNet pipeline redrawn with fewer labels.
- Layout role and intent: Case study.
- Required images:
  - CCNet pipeline; strict evidence asset.
    ![CCNet Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/ccnet_fig1_pipeline.png )

## Slide 30: C4 Auditing: The Cost of a Clean Corpus
- Key points:
  - Filtering removes noise but also shifts representation.
  - Blocklists can disproportionately affect identity-related text.
  - Dataset documentation should describe both retained and removed data.
- Visual idea: Kept/removed comparison with audit questions.
- Layout role and intent: Ethics and audit case.
- Required images:
  - C4 table reused or summarized; strict evidence asset.
    ![C4 Table]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/c4_table1_corpus_stats.png )

## Slide 31: Exact Deduplication and Near-Deduplication
- Key points:
  - Exact duplicates waste compute and increase memorization risk.
  - Near-duplicates create repeated gradients and contamination risk.
  - The duplicate definition must match the task and corpus scale.
- Visual idea: Duplicate clusters at document, paragraph, and substring levels.
- Layout role and intent: Concept explanation.
- Required images: none.

## Slide 32: MinHash and LSH Mechanics
- Key points:
  - Shingles convert text into comparable sets.
  - MinHash approximates Jaccard similarity.
  - LSH makes near-duplicate search feasible at web scale.
- Visual idea: Step-by-step shingle -> signature -> bucket diagram.
- Layout role and intent: Mechanism.
- Required images: none.

## Slide 33: Lee et al.: Dedup Makes Language Models Better
- Key points:
  - Deduplication reduces memorization and improves training efficiency.
  - Cluster-size evidence makes duplication measurable.
  - Dedup is a safety and evaluation control, not only storage cleanup.
- Visual idea: Example near-duplicates plus cluster distribution.
- Layout role and intent: Case study.
- Required images:
  - Lee dedup table/figure; strict evidence asset.
    ![Lee Dedup]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/lee_dedup_table1_fig1.png )

## Slide 34: Semantic Deduplication
- Key points:
  - Textual near-duplicate removal misses semantic redundancy.
  - Embedding and clustering can remove examples that teach the same signal.
  - Semantic pruning must avoid deleting minority topics or rare formulations.
- Visual idea: Embedding clusters with retained exemplars.
- Layout role and intent: Method bridge.
- Required images: none.

## Slide 35: SemDeDup: Data-Efficient Learning at Web Scale
- Key points:
  - SemDeDup clusters embeddings and prunes within semantic clusters.
  - It targets data efficiency rather than string duplication alone.
  - The key question is how much redundancy can be removed without losing coverage.
- Visual idea: Original algorithm crop plus efficiency curve.
- Layout role and intent: Case study.
- Required images:
  - SemDeDup algorithm; strict evidence asset.
    ![SemDeDup]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/semdedup_fig1_algorithm.png )

## Slide 36: Diversity and Domain Balancing
- Key points:
  - A clean corpus can still be narrow.
  - Domain mixture controls what capabilities receive training budget.
  - Biomedical, legal, code, math, and multilingual data require separate coverage checks.
- Visual idea: Mixture board with target capability sliders.
- Layout role and intent: Concept explanation.
- Required images: none.

## Slide 37: FineWeb: Every Processing Step Should Show Lift
- Key points:
  - FineWeb studies extraction, filtering, dedup granularity, and crawl history.
  - Global dedup can hurt depending on crawl and domain behavior.
  - Good curation papers report stepwise downstream effects.
- Visual idea: Stepwise ablation ladder.
- Layout role and intent: Case study.
- Required images:
  - FineWeb processing/ablation figures; strict evidence asset.
    ![FineWeb Steps]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/fineweb_fig9_10_steps_compare.png )

## Slide 38: FineWeb Dedup: When Global MinHash Can Be Worse
- Key points:
  - Dedup scope changes which repeated information remains.
  - Old crawls and new crawls can carry different signal.
  - The right policy is empirical, not obvious from cleanliness.
- Visual idea: Per-crawl vs global dedup comparison.
- Layout role and intent: Evidence readout.
- Required images:
  - FineWeb global MinHash figure; strict evidence asset.
    ![FineWeb MinHash]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/fineweb_fig3_4_global_minhash.png )

## Slide 39: FineWeb-Edu: Quality as a Learned Signal
- Key points:
  - Educational quality can be learned from labeled examples.
  - A quality classifier is a data product with its own bias.
  - The same approach can be adapted to medical, legal, code, or safety data.
- Visual idea: Label examples -> classifier -> selected corpus -> downstream gain.
- Layout role and intent: Method example.
- Required images: none.

## Slide 40: Dolma and OLMo: Reproducibility Is a Data Artifact
- Key points:
  - Dolma exposes corpus composition and source categories.
  - OLMo links data, code, checkpoints, logs, and evaluations.
  - Openness makes data-centric claims inspectable.
- Visual idea: Open modeling stack with corpus table as anchor.
- Layout role and intent: Case study.
- Required images:
  - Dolma corpus table; strict evidence asset.
    ![Dolma Table]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/dolma_table1_corpus.png )

## Slide 41: RedPajama and Open Corpus Replication
- Key points:
  - Replicating a strong model often starts with replicating its data recipe.
  - RedPajama shows the open-source pressure to document data mixtures.
  - Modern open corpora increasingly publish quality signals and metadata.
- Visual idea: LLaMA recipe -> RedPajama replication -> metadata-rich corpus.
- Layout role and intent: Community work example.
- Required images: none.

## Slide 42: DCLM Quality Filtering: Classifier Choice Matters
- Key points:
  - Different filtering classifiers can change downstream CORE and EXTENDED performance.
  - Data quality cannot be judged by plausibility alone.
  - Fixed-compute benchmarks make selection claims comparable.
- Visual idea: Classifier ablation table turned into ranking bars.
- Layout role and intent: Evidence readout.
- Required images:
  - DCLM quality filtering table; strict evidence asset.
    ![DCLM Table]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/dclm_table4_quality_filtering.png )

## Slide 43: Meta-rater and Data Mixing as Optimization
- Key points:
  - Meta-rater scores pretraining data across professionalism, readability, reasoning, and cleanliness, then learns how to combine quality signals.
  - DoReMi-style mixture optimization and Meta-rater share the same lesson: data composition can be learned from proxy evidence.
  - This adds Conghui He's related work directly into the Part 2 data-selection engine.
- Visual idea: Multi-dimensional quality panel feeding a learned mixture/ranking model.
- Layout role and intent: Presenter-related advanced method in data selection.
- Required images: none.

## Slide 44: Data Selection for SFT: Different Object, Same Principle
- Key points:
  - SFT examples are expensive because they encode task format and behavior.
  - Quality, complexity, diversity, and relevance are separate axes.
  - Data volume is often less important than example value.
- Visual idea: SFT example scored on four axes.
- Layout role and intent: Bridge from pretraining selection to post-training selection.
- Required images: none.

## Slide 45: LIMA: Small Alignment Data Is a Hypothesis, Not a Slogan
- Key points:
  - LIMA tests whether a small curated SFT set can align a strong base model.
  - The 1,000 examples are curated, not random.
  - The lesson is about data quality and diversity under a strong pretrained prior.
- Visual idea: 1,000-example curated set as a precision tool.
- Layout role and intent: Case study.
- Required images:
  - LIMA source table; strict evidence asset.
    ![LIMA Sources]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/lima_table1_sources.png )

## Slide 46: LIMA Preference Evidence
- Key points:
  - Human preference comparisons test whether small curated data transfers.
  - Results should be read against base model strength and evaluation protocol.
  - This case motivates selective SFT data construction.
- Visual idea: Preference table simplified into comparison bars.
- Layout role and intent: Evidence readout.
- Required images:
  - LIMA preference figure; strict evidence asset.
    ![LIMA Preference]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/lima_fig1_preferences.png )

## Slide 47: AlpaGasus: Filter Alpaca by Response Quality
- Key points:
  - AlpaGasus uses an LLM grader to score Alpaca-style triples.
  - It keeps fewer examples while improving judged output quality.
  - It is a simple entry point to automatic SFT data selection.
- Visual idea: Alpaca pool -> LLM grader -> selected subset -> training.
- Layout role and intent: Case study.
- Required images:
  - AlpaGasus pipeline; strict evidence asset.
    ![AlpaGasus Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/alpagasus_fig2_pipeline.png )

## Slide 48: AlpaGasus Results: Less Data, More Value
- Key points:
  - Judged response quality can improve with a smaller selected subset.
  - Cost and training time are part of the data-value equation.
  - Accuracy-only filters may miss broader response quality.
- Visual idea: Full vs selected data result comparison.
- Layout role and intent: Evidence readout.
- Required images:
  - AlpaGasus result figure; strict evidence asset.
    ![AlpaGasus Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/alpagasus_fig5_results.png )

## Slide 49: DEITA: Complexity, Quality, and Diversity
- Key points:
  - DEITA scores instruction data by complexity and quality.
  - Diversity-aware selection avoids near-redundant high-score examples.
  - It turns SFT selection into a multi-objective optimization problem.
- Visual idea: Scoring pipeline with three filters.
- Layout role and intent: Case study.
- Required images:
  - DEITA algorithm; strict evidence asset.
    ![DEITA Algorithm]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/deita_algorithm1_pipeline.png )

## Slide 50: DEITA Result Readout
- Key points:
  - Strong results can come from smaller selected SFT and DPO sets.
  - The outcome depends on learned scoring functions and diversity.
  - This is a template for judging post-training data recipes.
- Visual idea: Result table distilled into performance vs data-size plot.
- Layout role and intent: Evidence readout.
- Required images:
  - DEITA result table; strict evidence asset.
    ![DEITA Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/deita_table6_results.png )

## Slide 51: LESS: Target-Conditioned Data Selection
- Key points:
  - LESS selects examples by gradient similarity to target tasks.
  - It is not semantic search; it estimates influence on desired behavior.
  - Target-conditioned selection is useful for specialized models.
- Visual idea: Target gradients retrieve useful training examples.
- Layout role and intent: Case study.
- Required images:
  - LESS workflow; strict evidence asset.
    ![LESS Workflow]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/less_fig1_workflow.png )

## Slide 52: LESS Evidence: Capability-Specific Data Value
- Key points:
  - Selected subsets can beat full-data tuning for target tasks.
  - Data value depends on the validation objective.
  - This motivates data-value evaluation platforms later.
- Visual idea: Full vs selected vs random comparison bars.
- Layout role and intent: Evidence readout.
- Required images:
  - LESS result table; strict evidence asset.
    ![LESS Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/less_table2_results.png )

## Slide 53: LLM-as-a-Judge for Curation
- Key points:
  - LLM judges can score quality, helpfulness, safety, and preference.
  - Judge prompts define the measurement, not just the model.
  - Calibration against humans and bias tests are mandatory.
- Visual idea: Judge rubric with calibration loop.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 54: MT-Bench and Chatbot Arena: Judge Calibration
- Key points:
  - MT-Bench exposes position bias, verbosity bias, and domain failure modes.
  - LLM-as-a-judge can work but cannot be treated as ground truth by default.
  - Data filters based on judges inherit these measurement errors.
- Visual idea: Bias/failure table with warning callouts.
- Layout role and intent: Evidence readout.
- Required images:
  - MT-Bench bias tables; strict evidence asset.
    ![MT-Bench Bias]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/mtbench_tables2_4.png )

## Slide 55: Active Learning and Annotation Efficiency
- Key points:
  - Selection can decide what humans should label next.
  - Active learning maximizes learning per annotation dollar.
  - LLMs can propose, score, and route uncertain examples.
- Visual idea: Model uncertainty loop with human labeling queue.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 56: Toxicity and Bias Filtering
- Key points:
  - Safety filters must separate harmful content from identity mentions.
  - Multilingual and dialect coverage changes risk.
  - Filters should be audited for both removed data and remaining harm.
- Visual idea: Safety filter with false-positive/false-negative zones.
- Layout role and intent: Ethics coverage.
- Required images: none.

## Slide 57: Multilingual and Low-Resource Curation
- Key points:
  - Language identification and quality signals are weaker for low-resource languages.
  - Filtering can remove precisely the text needed for inclusion.
  - Evaluation slices must be defined before aggressive filtering.
- Visual idea: Language coverage map with fragile slices.
- Layout role and intent: Inclusion coverage.
- Required images: none.

## Slide 58: Domain Data: Biomedical, Legal, Code, Math
- Key points:
  - Domain data is not a niche add-on when the target model needs specialized capability.
  - Domain quality criteria differ from generic web cleanliness.
  - Mixture and contamination controls become more important.
- Visual idea: Domain-specific data gates.
- Layout role and intent: Domain coverage.
- Required images: none.

## Slide 59: Multimodal Selection Overview
- Key points:
  - Image-text data adds alignment, image quality, watermark, duplicate, and safety signals.
  - Text filters alone do not solve visual noise.
  - Selection must coordinate visual and language embeddings.
- Visual idea: Multimodal candidate pair with separate visual/text gates.
- Layout role and intent: Subsection overview.
- Required images: none.

## Slide 60: CLIP: Alignment as a Selection Signal
- Key points:
  - Contrastive training provides a practical image-text alignment score.
  - CLIP scores became a building block for web-scale image-text curation.
  - Alignment scores do not capture all visual quality or safety.
- Visual idea: Contrastive training diagram plus score gate.
- Layout role and intent: Case study.
- Required images:
  - CLIP schematic; strict evidence asset.
    ![CLIP Figure]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/clip_fig1_approach.png )

## Slide 61: LAION-5B: CLIP-Filtered Web Image-Text Data
- Key points:
  - LAION turns Common Crawl image-text pairs into a massive open dataset.
  - The pipeline uses download, filtering, CLIP thresholding, and metadata.
  - Open image-text data also exposes NSFW, watermark, and provenance concerns.
- Visual idea: LAION acquisition pipeline with risk badges.
- Layout role and intent: Case study.
- Required images:
  - LAION acquisition pipeline; strict evidence asset.
    ![LAION Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/laion_fig2_acquisition_pipeline.png )

## Slide 62: DataComp: Benchmarking Multimodal Data Recipes
- Key points:
  - DataComp fixes CLIP training while varying the selected data.
  - It turns image-text curation into a controlled benchmark.
  - Data recipe quality can beat unfiltered scale.
- Visual idea: DataComp workflow: select -> train fixed CLIP -> evaluate.
- Layout role and intent: Case study.
- Required images:
  - DataComp workflow; strict evidence asset.
    ![DataComp Workflow]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/datacomp_fig1_workflow.png )

## Slide 63: DataComp Evidence: Better Data Beats More Data
- Key points:
  - Filtering results show that data recipe choices change downstream CLIP performance.
  - Evaluation spans multiple tasks, not one validation set.
  - The same benchmark idea will reappear in OpenDataArena.
- Visual idea: Filter strategy result table simplified into bars.
- Layout role and intent: Evidence readout.
- Required images:
  - DataComp filtering results; strict evidence asset.
    ![DataComp Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/datacomp_table3_filtering_results.png )

## Slide 64: Aesthetic and Visual Quality Filters
- Key points:
  - Low-resolution, blurry, watermarked, or corrupted images teach poor visual priors.
  - Aesthetic scores are useful but culturally and domain biased.
  - Quality filtering must preserve rare but valid visual domains.
- Visual idea: Visual quality filter matrix.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 65: Multimodal Deduplication
- Key points:
  - Images require perceptual hashes or embedding-space near-duplicate search.
  - Captions can be duplicated while images differ, and vice versa.
  - Dedup policy affects diversity and memorization.
- Visual idea: Duplicate pair grid across image and caption axes.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 66: OmniCorpus: Interleaved Web Documents Need Document-Level Selection
- Key points:
  - OmniCorpus builds a 10B-level interleaved image-text corpus from large-scale web documents.
  - Interleaved data requires document-level extraction, filtering, and ordering rather than isolated image-text pairs.
  - This connects Conghui He's multimodal data-engineering line to Part 2 selection and Part 3 document synthesis.
- Visual idea: Web document -> interleaved image/text sequence -> multimodal training sample.
- Layout role and intent: Presenter-related advanced multimodal curation.
- Required images: none.

## Slide 67: Data Selection Playbook
- Key points:
  - Start from a target capability and evaluation suite.
  - Choose filters whose errors you can audit.
  - Keep provenance and metadata so selection can be replayed.
- Visual idea: Practical checklist for attendees.
- Layout role and intent: Practical summary.
- Required images: none.

## Slide 68: Part 2 Case Study Map
- Key points:
  - Web corpora: CCNet, C4, FineWeb, Dolma, RedPajama.
  - Dedup/value: Lee, SemDeDup, LIMA, AlpaGasus, DEITA, LESS.
  - Multimodal: CLIP, LAION, DataComp.
- Visual idea: Literature map with highlighted deep-dive cases.
- Layout role and intent: Recap.
- Required images: none.

## Slide 69: Part 2 Takeaways
- Key points:
  - Selection is multi-objective and evidence-driven.
  - Deduplication, quality, diversity, and safety cannot be collapsed into one score.
  - Data-value estimation sets up closed-loop data engineering.
- Visual idea: Three takeaways plus bridge arrow to synthesis.
- Layout role and intent: Part summary.
- Required images: none.

## Slide 70: Intermission - From Finding Data to Creating Data
- Key points:
  - Selection answers: what should we keep?
  - Synthesis answers: what is missing and how do we generate it?
  - The second half focuses on deliberate data creation.
- Visual idea: Split bridge from selection engine to synthesis factory.
- Layout role and intent: Intermission.
- Required images: none.

## Slide 71: Part 3 Overview - Data Synthesis for High-Quality Gaps
- Key points:
  - Synthesis addresses scarcity, cost, controllability, and capability gaps.
  - Synthetic data is useful only with filters, verifiers, and evaluation.
  - We cover instruction, reasoning, preference, agentic, and multimodal synthesis.
- Visual idea: Section divider with synthesis factory.
- Layout role and intent: Part 3 divider.
- Required images: none.

## Slide 72: Why Synthesize Data?
- Key points:
  - Complex tasks often lack enough human-labeled examples.
  - Strong models can distill behavior into weaker or specialized models.
  - Synthesis allows controlled difficulty, style, domain, and format.
- Visual idea: Gap analysis: missing data types filled by generators.
- Layout role and intent: Motivation.
- Required images: none.

## Slide 73: Synthetic Data Is a Pipeline, Not a Dump
- Key points:
  - Seed, generate, filter, verify, balance, evaluate, and iterate.
  - The generator, prompt, temperature, and filter all define the dataset.
  - Provenance is necessary for reuse and debugging.
- Visual idea: Synthetic data pipeline with metadata at each step.
- Layout role and intent: Pipeline overview.
- Required images: none.

## Slide 74: FLAN and T0: Instruction Tuning Before Chat Models
- Key points:
  - Instruction tuning first emerged as multi-task natural language supervision.
  - Tasks are rewritten into instruction-like prompts.
  - This explains why post-training data is a format intervention.
- Visual idea: Task mixture transformed into prompt templates.
- Layout role and intent: Historical setup.
- Required images: none.

## Slide 75: Self-Instruct: Bootstrapping Instruction Data
- Key points:
  - A model generates new instructions, instances, and outputs from seed tasks.
  - Filtering removes invalid, duplicate, or low-quality generations.
  - It made synthetic SFT data concrete for open research.
- Visual idea: Original self-instruct loop with cleaner callouts.
- Layout role and intent: Case study.
- Required images:
  - Self-Instruct workflow; strict evidence asset.
    ![Self-Instruct]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/self_instruct_fig2_workflow.png )

## Slide 76: Self-Instruct Evidence: Where Useful Data Comes From
- Key points:
  - Statistics show how many generated tasks survive filtering.
  - The filtering stage is as important as generation.
  - Dataset audit gives the audience a template for synthetic SFT reporting.
- Visual idea: Generation counts through filter funnel.
- Layout role and intent: Evidence readout.
- Required images:
  - Self-Instruct statistics table; strict evidence asset.
    ![Self-Instruct Stats]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/self_instruct_table1_2_stats.png )

## Slide 77: Alpaca: Low-Cost Open Instruction Tuning
- Key points:
  - Alpaca showed that Self-Instruct-style data could make LLaMA follow instructions.
  - The community impact came from a simple recipe and open artifacts.
  - It also exposed risks around data provenance and evaluation quality.
- Visual idea: LLaMA base + 52K synthetic examples -> chat behavior.
- Layout role and intent: Community impact example.
- Required images: none.

## Slide 78: WizardLM and Evol-Instruct: Engineering Harder Instructions
- Key points:
  - Evol-Instruct rewrites simple instructions into harder, more constrained variants.
  - Complexity is engineered through explicit operators.
  - Harder data is useful only if it remains correct and diverse.
- Visual idea: Simple prompt evolving through operator steps.
- Layout role and intent: Case study.
- Required images:
  - WizardLM evolution pipeline; strict evidence asset.
    ![WizardLM Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/wizardlm_fig2_pipeline.png )

## Slide 79: Evol-Instruct Operators
- Key points:
  - Add constraints, deepen reasoning, increase specificity, or broaden context.
  - Operators define the target distribution of difficulty.
  - Verification is needed because complexity can create invalid tasks.
- Visual idea: Operator palette with before/after examples.
- Layout role and intent: Mechanism.
- Required images:
  - WizardLM examples; strict evidence asset.
    ![WizardLM Examples]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/wizardlm_fig1_examples.png )

## Slide 80: Magpie: Self-Synthesis from an Aligned Model's Prior
- Key points:
  - Magpie prompts an aligned model with a chat-template prefix and lets it invent user turns.
  - This reduces manual seed engineering.
  - It reframes aligned models as data generators.
- Visual idea: Empty user slot -> model invents instruction -> model answers.
- Layout role and intent: Case study.
- Required images:
  - Magpie pipeline; strict evidence asset.
    ![Magpie Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/magpie_fig1_pipeline.png )

## Slide 81: Magpie Result Readout
- Key points:
  - Synthetic instruction data quality depends on sampling and filtering.
  - Results help compare self-synthesis against seed-based synthesis.
  - The case foreshadows agentic data generation.
- Visual idea: Magpie result table distilled into benchmark bars.
- Layout role and intent: Evidence readout.
- Required images:
  - Magpie results table; strict evidence asset.
    ![Magpie Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/magpie_table1_results.png )

## Slide 82: TinyStories: Synthetic Data as a Controlled Science Experiment
- Key points:
  - TinyStories constrains vocabulary and narrative style.
  - The dataset lets researchers study what small models can learn.
  - Synthetic data can be an experimental instrument, not only a scale substitute.
- Visual idea: Constrained prompt -> generated story -> small model behavior.
- Layout role and intent: Case study.
- Required images:
  - TinyStories example; strict evidence asset.
    ![TinyStories Example]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/tinystories_fig1_example.png )

## Slide 83: Reasoning Data: Traces, Answers, and Verifiers
- Key points:
  - Reasoning data includes intermediate traces, final answers, and verification signals.
  - A trace can teach useful decomposition or harmful rationalization.
  - Verification determines whether synthesis scales safely.
- Visual idea: Reasoning example with trace, answer, verifier.
- Layout role and intent: Subsection overview.
- Required images: none.

## Slide 84: Chain-of-Thought: Reasoning Traces Become a Data Format
- Key points:
  - CoT prompting showed that intermediate reasoning improves performance on hard tasks.
  - Traces changed what synthetic data should contain.
  - The format later shaped reasoning SFT and distillation.
- Visual idea: Standard answer vs step-by-step trace comparison.
- Layout role and intent: Case study.
- Required images:
  - CoT prompt comparison; strict evidence asset.
    ![CoT Figure]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/cot_fig1_prompting.png )

## Slide 85: Chain-of-Thought Evidence
- Key points:
  - Scaling and task difficulty interact with CoT benefits.
  - Reasoning traces are especially useful when the model can follow them.
  - Evaluation must distinguish trace quality from answer accuracy.
- Visual idea: Original result plot with key trend highlighted.
- Layout role and intent: Evidence readout.
- Required images:
  - CoT PaLM results; strict evidence asset.
    ![CoT Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/cot_fig2_palm_results.png )

## Slide 86: Orca: Learn Explanation Traces, Not Just Answers
- Key points:
  - Orca uses rich teacher explanations as the distillation target.
  - It separates imitation of style from learning reasoning behavior.
  - The data object is a response with detailed rationale.
- Visual idea: Teacher explanation trace distilled to student.
- Layout role and intent: Case study.
- Required images:
  - Orca explanation tuning figure; strict evidence asset.
    ![Orca Explanation]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/orca_fig5_explanation_tuning.png )

## Slide 87: Orca in the Instruction-Tuned Model Landscape
- Key points:
  - The original comparison table positions Orca among instruction-tuned models.
  - Teacher type and tuning data are central comparison axes.
  - This helps the audience read model claims as data claims.
- Visual idea: Table excerpt redesigned as model-data matrix.
- Layout role and intent: Evidence readout.
- Required images:
  - Orca overview table; strict evidence asset.
    ![Orca Table]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/orca_table1_overview.png )

## Slide 88: AlphaCode: Verifiers Convert Sampling Into Supervision
- Key points:
  - Code generation uses large-scale sampling plus tests, clustering, and reranking.
  - Test cases act as a verifier and selection mechanism.
  - Code data links training data, benchmark data, and inference-time search.
- Visual idea: Problem -> many programs -> tests -> cluster -> submit.
- Layout role and intent: Case study.
- Required images:
  - AlphaCode result figure; strict evidence asset.
    ![AlphaCode Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/alphacode_fig1_results.png )

## Slide 89: AlphaCode Problem Structure
- Key points:
  - Competitive programming tasks include statements, examples, hidden tests, and constraints.
  - Data is not just code; it includes problem context and executable validation.
  - This makes code data a special case of verifiable synthesis.
- Visual idea: Problem statement anatomy with verifier path.
- Layout role and intent: Mechanism.
- Required images:
  - AlphaCode problem example; strict evidence asset.
    ![AlphaCode Problem]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/alphacode_fig2_problem.png )

## Slide 90: OpenMathInstruct-2: Math SFT as a Recipe Study
- Key points:
  - Math data synthesis depends on question generation, solution augmentation, and filtering.
  - Teacher choice and format change downstream reasoning.
  - Open math data is valuable because it exposes the recipe; it sets up CaCo's code-assisted verification loop.
- Visual idea: Math question-solution generation pipeline.
- Layout role and intent: Case study.
- Required images:
  - OpenMathInstruct pipeline; strict evidence asset.
    ![OpenMath Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/openmath_fig3_pipeline.png )

## Slide 91: CaCo: Code-Assisted Chain-of-Thought Data
- Key points:
  - CaCo uses code as an executable scaffold for generating instruction-CoT reasoning data.
  - It validates reasoning traces through code execution and rule-based filtering before translating back into natural-language instructions and CoTs.
  - This is a strong self-work example for the tutorial's verifier-guided synthesis theme.
- Visual idea: Code-form CoT generator -> execution validation -> filtered traces -> natural-language instruction/CoT data.
- Layout role and intent: Presenter-related case study inside Part 3 reasoning synthesis.
- Required images: none; use generated schematic unless a CaCo paper figure is downloaded later.

## Slide 92: DeepSeek-R1: Reasoning From RL and Rejection Loops
- Key points:
  - RL can elicit reasoning behaviors without only imitating human-written traces.
  - Long trajectories and self-reflection become data signals.
  - Distillation transfers reasoning behavior to smaller models.
- Visual idea: RL loop producing reasoning traces and distilled data.
- Layout role and intent: Case study.
- Required images:
  - DeepSeek-R1 training curve; strict evidence asset.
    ![DeepSeek R1 Curve]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/deepseek_r1_fig1_training.png )

## Slide 93: DeepSeek-R1 Aha Moment
- Key points:
  - Trace examples show self-correction emerging during training.
  - The audience should read this as data evidence, not only model behavior.
  - Good slides should excerpt the trace cleanly instead of dumping the paper table.
- Visual idea: Short trace card with verification loop.
- Layout role and intent: Evidence readout.
- Required images:
  - DeepSeek-R1 aha table; strict evidence asset; crop only essential text.
    ![DeepSeek Aha]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/deepseek_r1_table2_aha.png )

## Slide 94: OpenThoughts: Publish the Reasoning Data Recipe
- Key points:
  - OpenThoughts emphasizes controlled experiments over sources, teachers, filters, and sampling.
  - The contribution is a reproducible recipe, not just a data dump.
  - It is a good community counterpart before introducing our multimodal reasoning-data work.
- Visual idea: Data recipe experiment grid.
- Layout role and intent: Case study.
- Required images:
  - OpenThoughts pipeline; strict evidence asset.
    ![OpenThoughts Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/openthoughts_fig2_pipeline.png )

## Slide 95: MMFineReason: Multimodal Reasoning Data with Selection
- Key points:
  - MMFineReason targets the data gap behind open-source VLM reasoning: STEM diagrams, visual puzzles, games, and complex diagrams.
  - The pipeline combines collection/standardization, long-form visually grounded CoT generation, and reasoning-quality plus difficulty-aware selection.
  - It is a direct overlap of Lijun Wu, Wentao Zhang, and Conghui He's work and fits the tutorial's selection-synthesis-tools thesis.
- Visual idea: Multimodal problem sources -> grounded CoT distillation -> difficulty-aware filtering -> small VLM reasoning models.
- Layout role and intent: Presenter-related case study inside Part 3 multimodal reasoning synthesis.
- Required images: none; use generated schematic unless MMFineReason paper figures are downloaded later.

## Slide 96: Preference and Feedback Data Overview
- Key points:
  - Alignment data is structured: demonstrations, rankings, critiques, rubrics, and judge outputs.
  - Preference data changes the supervision type.
  - Algorithm simplification increases pressure on data quality.
- Visual idea: Alignment data object taxonomy.
- Layout role and intent: Subsection overview.
- Required images: none.

## Slide 97: InstructGPT: The Canonical RLHF Pipeline
- Key points:
  - InstructGPT separates SFT demonstrations, preference rankings, reward modeling, and PPO.
  - Human feedback changes the target from next-token prediction to preferred behavior.
  - The pipeline became the reference template for post-training.
- Visual idea: Three-stage RLHF pipeline.
- Layout role and intent: Case study.
- Required images:
  - InstructGPT RLHF pipeline; strict evidence asset.
    ![InstructGPT Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/instructgpt_fig2_rlhf_pipeline.png )

## Slide 98: DPO: Algorithm Simplicity Makes Data Quality More Visible
- Key points:
  - DPO removes explicit reward modeling and RL from the training loop.
  - The pairwise preference data becomes the central supervision object.
  - Noisy or ambiguous preference pairs directly affect optimization.
- Visual idea: RLHF vs DPO comparison diagram.
- Layout role and intent: Case study.
- Required images:
  - DPO pipeline; strict evidence asset.
    ![DPO Pipeline]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/dpo_fig1_pipeline.png )

## Slide 99: UltraFeedback: Scaled AI Feedback as a Data Factory
- Key points:
  - UltraFeedback samples completions and annotates them with GPT-4 feedback.
  - It creates multi-dimensional preference and critique data.
  - It became a widely used open preference-data source.
- Visual idea: Instruction sampling -> completions -> AI feedback -> selected pairs.
- Layout role and intent: Case study.
- Required images:
  - UltraFeedback process; strict evidence asset.
    ![UltraFeedback Process]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/ultrafeedback_fig1_process.png )

## Slide 100: UltraFeedback Rubrics
- Key points:
  - Feedback dimensions define what the model learns to prefer.
  - Rubrics can encode helpfulness, honesty, instruction following, and safety.
  - AI feedback requires bias and calibration checks.
- Visual idea: Rubric panel plus reward accuracy table.
- Layout role and intent: Evidence readout.
- Required images:
  - UltraFeedback reward/rubric table; strict evidence asset.
    ![UltraFeedback Table]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/ultrafeedback_table2_reward.png )

## Slide 101: GRA: Small-LLM Peer Review for Data Synthesis
- Key points:
  - GRA coordinates smaller LLMs as generator, reviewer, and adjudicator to synthesize data.
  - The point is cost-effective quality control: multiple specialized small models can approximate a larger teacher's data quality.
  - This is a self-work bridge from preference/judge data to agentic synthesis workflows.
- Visual idea: Three-role peer-review loop: generate -> critique -> adjudicate -> final data.
- Layout role and intent: Presenter-related case study in data synthesis.
- Required images: none.

## Slide 102: Agentic Data Synthesis Overview
- Key points:
  - Some examples require planning, tools, browsing, code execution, or multi-step workflows.
  - A single prompt-response pair may not capture the right supervision.
  - Agentic synthesis creates tasks, trajectories, UI actions, environment states, answers, and feedback.
- Visual idea: Agent workflow generating a dataset row with observation, action, state, and verifier fields.
- Layout role and intent: Subsection overview.
- Required images: none.

## Slide 103: AgentInstruct: Synthetic Data as Agent Workflow
- Key points:
  - AgentInstruct generates teaching data from raw sources using agentic flows.
  - The data targets multiple skills, not a single chat behavior.
  - It is a representative frontier example for agent and tool data.
- Visual idea: Raw source -> agent flow -> prompt/response pairs.
- Layout role and intent: Case study.
- Required images:
  - AgentInstruct effect figure; strict evidence asset.
    ![AgentInstruct Effect]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/agentinstruct_fig1_effect.png )

## Slide 104: AgentInstruct Capability Coverage
- Key points:
  - Generated data is organized by capability flow.
  - Capability tables help verify coverage beyond aggregate metrics.
  - This pattern is useful before moving to GUI and web agents, where task coverage and action coverage must both be measured.
- Visual idea: Capability-flow table turned into capability matrix.
- Layout role and intent: Evidence readout.
- Required images:
  - AgentInstruct capability table; strict evidence asset.
    ![AgentInstruct Capabilities]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/agentinstruct_table1_capabilities.png )

## Slide 105: Multimodal Synthesis Overview
- Key points:
  - Multimodal synthesis includes images, captions, VQA, grounding, charts, and documents.
  - The output needs visual correctness and text correctness.
  - Synthetic multimodal reasoning data, as in MMFineReason, requires stronger grounding and difficulty-aware selection than plain text.
- Visual idea: Multimodal synthesis routes map.
- Layout role and intent: Subsection overview.
- Required images: none.

## Slide 106: Text-to-Image for Targeted Visual Data
- Key points:
  - Generators can create images for rare concepts, styles, or controlled attributes.
  - Useful training data needs prompt, image, caption, and quality metadata.
  - Synthetic images can fill gaps but may introduce generator artifacts.
- Visual idea: Prompt controls produce targeted visual examples.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 107: Hard Negatives for Contrastive Learning
- Key points:
  - Synthetic or mined negatives can teach fine-grained visual distinctions.
  - Hard negatives must be plausible but wrong.
  - Poor negative design can teach shortcuts.
- Visual idea: Positive pair vs hard-negative pair grid.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 108: Synthetic Captions for Dense Supervision
- Key points:
  - VLMs can replace weak alt-text with detailed captions.
  - Captions should capture objects, relations, attributes, and context.
  - Caption hallucination requires cross-checking against the image.
- Visual idea: Image with short alt-text vs dense synthetic caption.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 109: Synthetic VQA and Answer-First Generation
- Key points:
  - VQA data can be generated from images, captions, or structured labels.
  - Answer-first generation can reduce hallucinated labels.
  - Evaluation needs both language and visual grounding checks.
- Visual idea: Image -> answer candidates -> question generation -> verification.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 110: Grounded Labels: Boxes, Regions, and Referring Expressions
- Key points:
  - Region-level supervision differs from image-level captions.
  - Boxes, masks, referring expressions, and dense labels have separate error modes.
  - Synthetic grounding data needs geometry-aware validation.
- Visual idea: Image regions linked to labels and questions.
- Layout role and intent: Method overview.
- Required images: none.

## Slide 111: ChartVerse and Programmatic Visual Reasoning Data
- Key points:
  - ChartVerse synthesizes complex chart reasoning data from executable programs and source tables.
  - Answer-first generation and consistency checks reduce hallucinated visual QA labels.
  - This is a strong overlap work across the presenters for multimodal reasoning-data synthesis.
- Visual idea: Table/code -> chart -> question -> verified answer.
- Layout role and intent: Presenter-related multimodal synthesis example.
- Required images: none.

## Slide 112: Interleaved Image-Text and Document Synthesis
- Key points:
  - Real documents mix text, tables, figures, equations, and layout.
  - Synthesis can generate complex documents for parsing and VLM training.
  - Document structure must be part of the label; OmniDocBench later provides the evaluation counterpart.
- Visual idea: Synthetic paper/report page decomposed into regions.
- Layout role and intent: Bridge to MinerU/tools.
- Required images: none.

## Slide 113: Multilingual Synthesis and Aya-Style Coverage
- Key points:
  - Low-resource languages need community contribution, translation, and synthesis.
  - Quality control must be language-specific.
  - Inclusion requires measuring coverage, not just adding examples.
- Visual idea: Multilingual coverage map with human and synthetic flows.
- Layout role and intent: Diversity and inclusion.
- Required images: none.

## Slide 114: GUI and Web Agent Data: Tasks, Trajectories, and Verifiers
- Key points:
  - Mind2Web and Android in the Wild show that agent data is more than text: it includes real websites/apps, instructions, observations, and action traces.
  - WebArena, WebVoyager, WorkArena, OSWorld, and WindowsWorld make the evaluation side executable through task success in reproducible environments.
  - For synthesis, the key data object is a verified trajectory: goal -> observation -> action -> state transition -> success check.
- Visual idea: Two-lane agent-data schematic: web page/browser and GUI/mobile screen, both producing verified trajectories.
- Layout role and intent: Agent data synthesis and evaluation case.
- Required images: none.

## Slide 115: Risks in Synthetic Data
- Key points:
  - Synthetic data can amplify model errors and biases.
  - Self-training loops risk collapse or homogenization.
  - Leakage, contamination, and unlicensed source use must be controlled.
- Visual idea: Risk matrix: bias, collapse, leakage, provenance.
- Layout role and intent: Ethics and risk.
- Required images: none.

## Slide 116: Synthesis Method Selection Matrix
- Key points:
  - Choose seed-based, self-synthesis, verifier-guided, preference, or agentic workflows by need.
  - Match the method to the most reliable validation signal.
  - CaCo is the code-execution branch; MMFineReason is the multimodal grounded-reasoning branch.
- Visual idea: Method matrix with best signal and typical risk.
- Layout role and intent: Practical guide.
- Required images: none.

## Slide 117: Part 3 Case Study Map
- Key points:
  - Instruction: FLAN/T0, Self-Instruct, Alpaca, WizardLM, Magpie.
  - Reasoning/code: CoT, Orca, AlphaCode, OpenMathInstruct, CaCo, DeepSeek-R1, OpenThoughts.
  - Preference/agentic/multimodal: InstructGPT, DPO, UltraFeedback, GRA, AgentInstruct, Mind2Web/WebArena, Android in the Wild/OSWorld, MMFineReason, ChartVerse.
- Visual idea: Literature map with highlighted deep dives.
- Layout role and intent: Recap.
- Required images: none.

## Slide 118: Part 3 Takeaways
- Key points:
  - Synthetic data is useful when it fills a defined capability gap.
  - Generation must be paired with filtering, verification, and provenance.
  - The frontier is moving from prompts to data workflows.
- Visual idea: Three takeaway cards.
- Layout role and intent: Part summary.
- Required images: none.

## Slide 119: Transition to Tools
- Key points:
  - Selection and synthesis methods become useful only when they are executable.
  - Tools make data recipes reproducible, inspectable, and reusable.
  - The final technical section maps methods into an open-source stack.
- Visual idea: Methods flowing into an executable toolchain.
- Layout role and intent: Transition.
- Required images: none.

## Slide 120: Part 4 Overview - Open-Source Tools and Platforms
- Key points:
  - Tools operationalize sourcing, parsing, filtering, synthesis, evaluation, and release.
  - The proposal explicitly names Hugging Face datasets, DataFlow, text-dedup, cleanlab, Easy Datasets, and OpenDataArena.
  - We place presenter projects inside the broader community tool stack.
- Visual idea: Section divider with layered tool stack.
- Layout role and intent: Part 4 divider.
- Required images: none.

## Slide 121: The Practical Tool Stack
- Key points:
  - Dataset interfaces load and transform examples.
  - Quality tools detect errors, duplicates, labels, and harmful content.
  - Pipeline and evaluation platforms turn data work into repeatable workflows.
- Visual idea: Tool stack: load -> clean -> synthesize -> evaluate -> publish.
- Layout role and intent: Overview.
- Required images: none.

## Slide 122: Hugging Face Datasets as the Baseline Interface
- Key points:
  - Datasets gives a common loading, mapping, streaming, and sharing interface.
  - It is often the first operational layer for curation experiments.
  - Good tutorials should show where it fits, not oversell it as a full data engine.
- Visual idea: Dataset object flowing into filters and trainers.
- Layout role and intent: Tool overview.
- Required images: optional screenshot later.

## Slide 123: text-dedup and cleanlab: Practical Quality Controls
- Key points:
  - text-dedup operationalizes exact and fuzzy deduplication.
  - cleanlab helps identify label and data-quality issues.
  - These tools cover recurring operations in real pipelines.
- Visual idea: Two tool cards with input/output examples.
- Layout role and intent: Tool overview.
- Required images: optional screenshots later.

## Slide 124: DataFlow: Executable Data Recipes
- Key points:
  - DataFlow provides a pipeline layer for generation, cleaning, evaluation, and filtering.
  - It is the most natural place to include Wentao Zhang's related work.
  - The tutorial framing: data recipes should be code, not prose.
- Visual idea: DataFlow architecture figure redesigned as pipeline stack.
- Layout role and intent: Presenter-related tool case; moderate emphasis.
- Required images:
  - DataFlow architecture; strict evidence asset.
    ![DataFlow Architecture]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/dataflow_fig1.png )

## Slide 125: DataFlow-Agent: Natural Language to Verified Pipeline
- Key points:
  - DataFlow-Agent maps an intent into a DAG of operators.
  - Verification turns LLM-generated workflows into executable data pipelines.
  - This connects agentic synthesis with reproducible data engineering.
- Visual idea: Intent -> operator synthesis -> DAG -> verification.
- Layout role and intent: Tool case study.
- Required images:
  - DataFlow-Agent figure; strict evidence asset.
    ![DataFlow Agent]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/dataflow_fig6_agent.png )

## Slide 126: MinerU: Document Parsing as Data Intake
- Key points:
  - Many valuable datasets begin as PDFs, documents, tables, formulas, and figures.
  - MinerU converts complex documents into structured training-ready content.
  - This is the intake layer for document and multimodal data pipelines.
- Visual idea: PDF page -> layout regions -> Markdown/JSON.
- Layout role and intent: Presenter-related tool case.
- Required images:
  - MinerU2.5 architecture; strict evidence asset.
    ![MinerU Architecture]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/mineru25_arch.png )

## Slide 127: MinerU Data Curation Pipeline
- Key points:
  - Document parsing quality depends on curated layout, formula, table, and OCR data.
  - MinerU is itself a data-engineering story.
  - This links Conghui He's work to the tutorial's data lifecycle.
- Visual idea: Document-data curation pipeline with model feedback.
- Layout role and intent: Tool case study.
- Required images:
  - MinerU data curation figure; strict evidence asset.
    ![MinerU Data]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/mineru25_data.png )

## Slide 128: OmniDocBench and MinerU2.5-Pro: Difficulty-Aware Document Data
- Key points:
  - OmniDocBench defines diverse PDF parsing evaluation with layout categories and document attributes.
  - Document pages and elements vary sharply in difficulty.
  - Difficulty-aware sampling and data engines make parsing models improve systematically.
  - This is a concrete example of closed-loop data construction.
- Visual idea: OmniDocBench evaluation axes feeding MinerU2.5-Pro difficulty-aware sampling.
- Layout role and intent: Tool case study.
- Required images:
  - MinerU2.5-Pro DDAS or engine figure; strict evidence asset.
    ![MinerU Pro DDAS]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/mineru25pro_ddas.png )

## Slide 129: OpenDataLab, DSDL, and WanJuan: Data Ecosystem Layer
- Key points:
  - OpenDataLab provides infrastructure and community context for open datasets.
  - DSDL standardizes multimodal dataset description, while WanJuan-style corpus work connects open data to large-model training.
  - Position it as ecosystem background rather than a long product pitch.
- Visual idea: Ecosystem map linking datasets, tools, models, and benchmarks.
- Layout role and intent: Tool ecosystem.
- Required images: optional website screenshot later.

## Slide 130: OpenDataArena: Evaluating Data Value
- Key points:
  - OpenDataArena evaluates the value of post-training datasets under controlled conditions.
  - It makes data comparisons visible through leaderboards and lineage.
  - This is the natural platform layer for Lijun Wu's related work.
- Visual idea: Dataset submissions -> controlled runs -> leaderboard/value comparison.
- Layout role and intent: Presenter-related platform case.
- Required images:
  - OpenDataArena process figure; strict evidence asset.
    ![OpenDataArena Process]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/oda_process.png )

## Slide 131: OpenDataArena Leaderboard and Lineage
- Key points:
  - Leaderboards convert data recipes into comparable evidence.
  - Lineage helps explain why a dataset works, not only that it ranks high.
  - Data-value platforms close the loop from selection to evaluation.
- Visual idea: Leaderboard plus lineage graph.
- Layout role and intent: Evidence/tool readout.
- Required images:
  - ODA leaderboard and lineage; strict evidence assets.
    ![ODA Leaderboard]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/oda_leaderboard.png )

## Slide 132: Closing the Data Loop
- Key points:
  - Evaluation results should feed back into data construction.
  - ODA-Math and ODA-Mixture-style cases show data improvement as iteration.
  - The key idea is moving from scoring datasets to building better datasets.
- Visual idea: Evaluation -> diagnosis -> construction -> retraining loop.
- Layout role and intent: Presenter-related case.
- Required images:
  - Closing the Data Loop pipeline; strict evidence asset.
    ![Closing Loop]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/oda_closing_pipeline.png )

## Slide 133: Closing the Data Loop Result Readout
- Key points:
  - Result tables make closed-loop construction measurable.
  - The slide should focus on the pattern, not every number.
  - It ties data-value evaluation to actual model improvement.
- Visual idea: Result table cropped to one clear comparison.
- Layout role and intent: Evidence readout.
- Required images:
  - ODA-Math result table; strict evidence asset.
    ![ODA Results]( /Users/apeters/Documents/acl26_tutorial_deck/assets/figures_curated/oda_closing_results.png )

## Slide 134: How the Three Presenters' Work Overlaps
- Key points:
  - OpenDataLab/DSDL/WanJuan, OmniCorpus, and MinerU: data intake, corpus infrastructure, and document structure.
  - Meta-rater: multi-dimensional pretraining data selection.
  - DataFlow: executable processing, synthesis, filtering, evaluation workflows, and a natural bridge to GUI/web agent data pipelines.
  - CaCo, GRA, MMFineReason, and ChartVerse: verifiable data synthesis across text/code, agents, charts, and multimodal reasoning.
  - OpenDataArena: data value evaluation and closed-loop construction.
- Visual idea: Unified lifecycle stack with project logos in layers.
- Layout role and intent: Balanced self-work synthesis.
- Required images: optional project logos/screenshots later.

## Slide 135: A Reproducible Tutorial Pipeline
- Key points:
  - Ingest with document/data tools.
  - Select and synthesize with executable recipes.
  - Evaluate data value and iterate.
  - Publish data, metadata, and evaluation results.
- Visual idea: End-to-end pipeline from raw documents to released dataset.
- Layout role and intent: Practical integration.
- Required images: none.

## Slide 136: Part 4 Takeaways
- Key points:
  - Tools should preserve provenance, not hide decisions.
  - Pipelines should be executable and replayable.
  - Data-value evaluation turns selection and synthesis into an engineering loop.
- Visual idea: Three takeaway cards.
- Layout role and intent: Part summary.
- Required images: none.

## Slide 137: Part 5 Overview - Conclusion and Q&A
- Key points:
  - Reconnect the tutorial to the data-centric thesis.
  - Summarize selection, synthesis, and tools as one stack.
  - Open the floor for questions and use cases.
- Visual idea: Closing divider with lifecycle loop completed.
- Layout role and intent: Conclusion divider.
- Required images: none.

## Slide 138: Five Takeaways for Attendees
- Key points:
  - Define the target capability before building data.
  - Measure data decisions under controlled evaluation.
  - Treat synthetic data as a pipeline with verification.
  - Preserve provenance and lineage.
  - Iterate from data value back to data construction.
- Visual idea: Five numbered principles.
- Layout role and intent: Final summary.
- Required images: none.

## Slide 139: Decision Matrix for Building an LLM Dataset
- Key points:
  - If data exists but is noisy: select and curate.
  - If data is missing: synthesize with verifiers.
  - If data value is unclear: run controlled evaluations.
  - If the pipeline is ad hoc: move it into tools.
- Visual idea: 2x2 decision matrix.
- Layout role and intent: Practical closing.
- Required images: none.

## Slide 140: The Future Role: AI Data Curator
- Key points:
  - The curator designs data strategy, not only cleans files.
  - The job combines evaluation, synthesis, tooling, and ethics.
  - Better models will increasingly come from better data loops.
- Visual idea: Human/agent curator supervising a data flywheel.
- Layout role and intent: Forward-looking perspective.
- Required images: none.

## Slide 141: Suggested Reading Map
- Key points:
  - Foundations and pretraining: GPT-3, T5/C4, The Pile, LLaMA/Llama 2, Chinchilla, Dolma/OLMo, DCLM.
  - Selection: CCNet, Documenting C4, Lee dedup, SemDeDup, FineWeb, Meta-rater, LIMA, AlpaGasus, DEITA, LESS, CLIP/LAION/DataComp, OmniCorpus.
  - Synthesis/tools/agents: InstructGPT, Self-Instruct, WizardLM, Magpie, CoT, Orca, AlphaCode, OpenMathInstruct, CaCo, GRA, DeepSeek-R1, OpenThoughts, UltraFeedback, DPO, AgentInstruct, Mind2Web, WebArena, WebVoyager, Android in the Wild, OSWorld, MMFineReason, ChartVerse, OmniDocBench.
- Visual idea: Three-column reading map with icons.
- Layout role and intent: Reference guide.
- Required images: none.

## Slide 142: Q&A
- Key points:
  - Bring questions about data selection, synthesis, tooling, and deployment constraints.
  - Invite audience use cases: domain data, low-resource languages, multimodal documents, alignment data.
  - Point attendees to released slides, code, and reading list after the tutorial.
- Visual idea: Minimal closing slide with lifecycle loop and contact/links placeholders.
- Layout role and intent: Q&A.
- Required images: none.
