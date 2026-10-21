# PR 12: whole-script repair and evidence dependencies

The repair mechanics are improved, but the four fresh narrations still have mixed editorial quality. Keep PR 12 as a draft. These text samples do not measure audience engagement, retention or CTR.

## Why a whole-script review produced repetition

The old reviewer saw the entire film but returned independent one-to-four-sentence patches. Code applied them sequentially. A rewritten passage could absorb a neighbouring sentence's meaning while leaving that sentence in place. Word-overlap checks did not reliably catch the same event retold with different wording. Detailed evidence was also restricted to selected facts, which hid omitted qualifications elsewhere in the ledger.

The production reviewer now returns complete replacement scenes in one whole-film review. Narration, opening, reveal, closing and packaging changes are staged together, checked against the evidence and assembled body, and applied together only when their validations pass. A rejected proposal leaves the original draft intact and preserves the proposed edits and unresolved warnings. This can also hold back an otherwise useful correction when another edit is invalid; it avoids publishing an inconsistent partial repair.

The existing planning call now identifies dependencies and conflicts before writing. Missing linked causes, outcomes or qualifications are allocated and protected. Review sees unselected ledger receipts and can explicitly restore a small amount of missing context. Selection checks the first scene against its declared central event, while the writer and reviewer retain the promised endpoint. The model can still choose an unhelpful focus or miss a dependency; these checks do not establish historical truth.

Production rules and regression fixtures are generic. There are no person-name exceptions. Models are unchanged and there is still one normal final-review call. The planning schema correction uses the existing bounded retry rather than adding a new stage.

## Comparison provenance

- Saved baseline: PR 12 at `0587f1236339bb8eeb471c0d734ff73a9398d54e` from [run 39677762437](https://github.com/SathiyarajS/vdo-creator-action-workflow/actions/runs/39677762437).
- Fresh generation: `31dddd4c13c4e0d1438eec2d72782d43901348a4` in [successful run 39682082440](https://github.com/SathiyarajS/vdo-creator-action-workflow/actions/runs/39682082440).
- All four pairs use identical subject, source and fact-ledger SHA-256 digests and target word budgets. Outlines were generated independently. Both sides used the same stage/model routing and exactly one normal final review. The Kahlo sample used one fewer planning call.
- Final implementation: `97b43557dfd2e720182cb3c7f0f2ad9547dd8470`. Follow-up fixes were tested offline, including replays of recorded Curie and Debs reviewer edits. The four generated scripts below remain the original `31dddd4` results, with no replay edits silently substituted.
- No new research, images, TTS, videos, publication or model upgrade was performed for this comparison. Saved baseline generation costs were not incurred again.

## Results

| Sample | Improvement observed | Remaining concern | Recorded review and follow-up |
|---|---|---|---|
| [Bert Trautmann](bert-trautmann.md) | Clearer final-match setup; practical goalkeeping method; injury transition repaired | Later non-Nazi reclassification and cause of the goalkeeper switch still omitted; broader ending | Transaction committed; factual warnings remain |
| [Marie Curie](marie-curie.md) | Immediate measurement and scientific question | Writer repeats the hypothesis; proposed review adds a debatable work-habit judgment; unclear thumbnail wording | Raw transaction rejected; hypothesis-guard correction lets the recorded repetition fix commit offline |
| [Frida Kahlo](frida-kahlo.md) | More practical creativity and family assistance; recovery-duration wording improved | Chronology, repeated setup and unsupported late-life reconstruction remain | Incomplete scene replacement rejected; schema omission now participates in the existing planning retry, tested offline |
| [Eugene V. Debs](eugene-debs.md) | Distinguishes dropped conspiracy charge from injunction conviction | Delayed opening, narrator judgments and legal chronology remain | Raw transaction rejected on an unchanged sentence; offline replay ignores that no-op and commits the actual orientation edit |

All four generation reports remain `needs_attention`. A committed transaction only means the edit bundle passed its checks. It is not a factual or editorial approval. Review notes can also include false alarms or statements that a passage is already supported; their count is not a defect score.

For controversies, the required approach remains documented conduct, attributed judgments and relevant qualifying outcomes. The new evidence visibility and dependency handling support that approach, but these samples show that the model does not yet apply it reliably. Do not erase criticism, invent a balancing view, or present a source's judgment as an uncontested narrator fact.

## Recorded usage

| Sample | Earlier words | Fresh words | Earlier estimated USD | Fresh estimated USD | Earlier/fresh text calls |
|---|---:|---:|---:|---:|---:|
| Trautmann | 752 | 750 | 0.4371 | 0.4845 | 8 / 8 |
| Curie | 676 | 748 | 0.4294 | 0.4669 | 8 / 8 |
| Kahlo | 788 | 715 | 0.4421 | 0.3571 | 8 / 7 |
| Debs | 865 | 841 | 0.4424 | 0.4980 | 8 / 8 |
| Total | 3,081 | 3,054 | 1.7510 | 1.8066 | 32 / 31 |

These are recorded text-stage estimates using the pipeline's rate table, not an invoice or a per-video price guarantee. The fresh total is about 3.2% higher. The four final-review calls total $0.4402 versus $0.3694 previously, about 19.2% higher, because the evidence context is broader. Kahlo's lower total is affected by the missing planning assessment and one fewer call; it is not evidence of a repeatable saving. The schema fix may cause that omission to use the already allowed retry. Offline replays made no model calls.

## Validation and limits

206 focused tests passed, including 17 new regressions in this update. The full repository suite passed at the initial generation revision (1,221 tests) and at the hypothesis follow-up. Final-head [CI at `97b4355`](https://github.com/SathiyarajS/video-creator/actions/runs/39684216258) passed: Ran 1225 tests in 190.229s. Its result is also recorded in `implementation.json`.

The recorded Curie replay accepts the complete-scene repetition fix while retaining “hypothesized.” A synthetic regression still rejects replacing a hypothesis with a proved fact. The recorded Debs replay ignores an exact unchanged sentence and preserves its unresolved concerns. The Kahlo partial replacement remains rejected. The complete-scene and assembled-script checks catch mechanical regressions; they cannot reliably detect every paraphrased repetition, omitted fact, causal inference or source error.

The next editorial decision should be based on these remaining evidence and attribution failures, not a model upgrade or a claim that engagement has improved. No additional paid generation was run after the two deterministic/schema follow-ups. PR 12 remains unmerged.
