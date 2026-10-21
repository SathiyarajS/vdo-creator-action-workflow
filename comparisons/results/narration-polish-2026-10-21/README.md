# Narration polish: four-field comparison

The changes improved some causal explanations and made complete-passage corrections possible, but these samples do **not** show a consistent overall writing improvement across fields. Bert is the clearest gain. Curie is mixed; Kahlo's ending regressed; Debs retains chronology and packaging problems. Passing software tests does not establish factual or editorial correctness.

## What was changed

- Protect essential context in story selection and scene budgets: what happened, what the person did, and what changed as a result.
- Let the story determine the structure. Require an understandable departure and return when using a flashback; avoid compulsory childhood summaries.
- Let the existing final reviewer replace a complete passage, including adjoining repetitions. Validate cited scene evidence, sentence boundaries, quotations, qualifications, numbers, and bounded scope before applying it.
- Prefer concrete events to repeated audience instructions such as “imagine.” Review the closing separately; do not portray unrelated bereavement as the price of an achievement.
- Invalidate stale visual plans when narration changes. Check that visual planning preserves the final narration and its assigned evidence, and that its beats cover the same words.

These are generic rules, without personality-specific branches. The montage, name reveal, and music-ending alignment were preserved. The visual checks establish consistency of the handoff, not the accuracy of a rendered image. This comparison did not generate images, speech, videos, or Shorts.

Code: [b3b6098](https://github.com/SathiyarajS/video-creator/commit/b3b6098d329f98b888abc20909ebd972f842754f). Comparison workflow: [cf2299f](https://github.com/SathiyarajS/vdo-creator-action-workflow/commit/cf2299fac84f5059022e37347fff2f528ea5e129).

## Results

| Subject | Before → final words | Improvement observed | Remaining problem | Assessment |
|---|---:|---|---|---|
| [Bert Trautmann](bert-trautmann.md) | 806 → 818 | Injury at centre-half explains the goalkeeper swap; Fulham saves explain the applause. The final reviewer removed duplicated crowd abuse and separated his son's death from the cost of playing on. | The neck question is already answered by the title; the flashback return could be clearer. The new title is more technical and less immediately readable. The closing repeats the tragedy and ends on a generic persistence question. | Better causal narrative, weaker packaging and unfinished ending. |
| [Marie Curie](marie-curie.md) | 783 → 734 | The electrometer and mineral measurements explain the investigative method. Less childhood exposition and no repeated “hundreds” line. The final closing preserves uncertainty about radiation and her death. | The discovery result is not explicitly completed. The X-ray-car title promises a story that arrives only in scene 6. “A few months later” still makes an unjustified time connection in the ending. The reviewer did not repair that connection. | Mixed; not an overall winner. |
| [Frida Kahlo](frida-kahlo.md) | 771 → 869 | The final reviewer clarified an awkward marriage sentence and removed an overstatement about recognition occurring only after death. | More injury detail and a longer ending. Scene 7 jumps beyond her death to 1955, then scene 8 returns to her 1954 diary without orientation. “The leg is next” sensationalizes the transition; “painted ... to stay alive” supplies a motive. These survived review. | Weaker focus than the baseline. |
| [Eugene V. Debs](eugene-debs.md) | 981 → 1,040 | The pay cuts supply the strike's immediate context. Political criticism and Debs's own views are generally attributed. The name reveal now connects him to the prison-campaign title. | The title's prison campaign arrives late. The editorial/arrest sequence and the courtroom statement's placement need chronology checking. The exact 1920 vote count differs between versions despite the same ledger. Thumbnail copy “FROM STRIKE TO PRESIDENT” can imply that he became president. | Mixed, with unresolved factual and packaging concerns. |

These are editorial assessments of the saved outputs, not measured retention or CTR results. The final reviewer missed important issues and produced some debatable notes. Its empty `unsupported` list is not evidence that a script is fully supported.

## Comparison method and provenance

Each pair used the same biography source snapshot, evidence ledger, and target word budget. Their SHA-256 digests were verified after download. The outlines were independently chosen, so the comparison includes model variation and different story selection. It is one sample per revision and person, not a controlled viewer experiment.

1. Baseline revision: `6f45a11722e4ebfa6d73c214bbee20c03566d250`.
2. Initial candidate generation: `276da761e8c1994f9758a431f3fd7206ddd331c5` in [generation run 39613945538](https://github.com/SathiyarajS/vdo-creator-action-workflow/actions/runs/39613945538). All four cases succeeded.
3. After inspecting those results, the final review was adjusted to request complete passages, include the closing, and match exact passages across paragraph whitespace. Saved candidate scripts received one additional review at `b3b6098d329f98b888abc20909ebd972f842754f` in [review run 39616257694](https://github.com/SathiyarajS/vdo-creator-action-workflow/actions/runs/39616257694). All four cases succeeded. This did not regenerate their outlines, narration, titles, or thumbnail copy from scratch.

Bert's baseline was reused from an earlier reviewed sample; its original generation and review provenance are retained in [metrics.json](metrics.json). The other three baselines were generated in the first suite. The final candidate therefore received an additional validation review beyond its original generation. This is useful for checking the new editor, but cannot establish how consistently a fresh production run will perform with exactly one review.

The linked subject files contain the actual before and final-after scripts without manual corrections. Each also includes its final automated review record. The workflow artifacts retain the full JSON inputs, outputs, source snapshots, and usage for 14 days. Source and evidence hashes, usage, and revision IDs are preserved here in `metrics.json`.

The source snapshots are held fixed for comparability; matching digests do not independently corroborate the underlying historical claims. For example, the conflicting Debs vote totals need source reconciliation rather than a prose-only rewrite.

## Validation and cost

[Final code CI](https://github.com/SathiyarajS/video-creator/actions/runs/39615964062) passed **1,179 tests**. The tests cover essential-fact preservation, passage boundaries and rejected edits, quotation/qualification guards, paragraph-break matching, closing corrections, stale-plan invalidation, and both visual-planning handoffs.

No model upgrade or extra routine review stage was introduced. Both generated variants used eight non-research text calls per case in these samples. Prompt/output tokens still changed:

| Subject | Baseline text generation | Initial candidate text generation | Additional validation review |
|---|---:|---:|---:|
| Bert Trautmann | $0.2736 | $0.2898 | $0.0701 |
| Marie Curie | $0.2613 | $0.2792 | $0.0650 |
| Frida Kahlo | $0.2584 | $0.2933 | $0.0704 |
| Eugene V. Debs | $0.2968 | $0.3213 | $0.0782 |

These are estimates from the pipeline rate table, not invoices. Generation columns exclude research/ledger calls because the candidate reused the baseline ledger. Bert's baseline column uses its saved original generation usage. The mean rose from about $0.273 to $0.296 per script, approximately $0.023 or 8.6%. The four extra validation reviews together cost an estimated $0.284 and are separate from that comparison. No image, speech, rendering, or upload cost was incurred by this suite.

## What the comparison supports next

Keep the causal-context protection, passage editor, closing guard, and immutable narration-to-visual handoff. The evidence here does not justify claiming that all new narrations are better or that engagement will increase.

The next useful work is upstream selection and consistency: make the selected title's promise govern the opening, ensure a scientific mechanism reaches its result, reconcile conflicting ledger claims, and check the event sequence across scene boundaries. Ending selection needs a stronger filter so later dates and biographical facts do not accumulate merely because they are available. Those issues should be evaluated on fresh one-review samples before attributing gains to the new production path.
