# Narration focus comparison — 21 October 2026

The changes produce more focused endings and give practical action more space, but this is **not a clean overall quality win**. All four generated candidates still need editorial attention. Keep [video-creator PR #12](https://github.com/SathiyarajS/video-creator/pull/12) unmerged while reviewing the examples below.

The strongest positive example is Frida's treatment of the easel, mirror and family help, followed by a closing question about adapting one's surroundings. The main unresolved problems are delayed openings, chronology, repetition and scripts that fall well short of the requested length.

## What was compared

- Baseline generation: `44477190d86b7db8b3d30975e532c73a1bdaaeeb`.
- Candidate generation: `56cb532b6c3444ec9f7968914811d4d6b4c3dbfa`.
- Final PR revision: `bd016b657846c506afa3cfb8f5794b444500b608`.
- [Successful four-subject workflow](https://github.com/SathiyarajS/vdo-creator-action-workflow/actions/runs/39650902606).

Each candidate reuses its baseline's exact source, fact ledger and target word budget. Digests, subjects and budgets were checked locally after downloading all four artifacts. Model names are unchanged, and each sample records exactly one ordinary final-review call. The baseline scripts were reused from earlier runs; this run generated four new candidates, with independently selected outlines. It did not generate voice, images or videos, or publish to YouTube.

These are single editorial samples, not a retention experiment. Software tests do not establish historical accuracy, inspiring delivery or audience engagement. Reviewer notes are fallible observations, not scores. In particular, the frozen evidence can itself contain errors or conflicting chronology.

| Subject and full scripts | Before words | After words | Target | Text calls before → after | Editorial finding |
|---|---:|---:|---:|---:|---|
| [Bert Trautmann](bert-trautmann.md) | 777 | 709 | 960 | 8 → 8 | More coherent endpoint; flashback return and fair historical context still need attention. |
| [Marie Curie](marie-curie.md) | 726 | 655 | 900 | 8 → 7 | Discovery becomes the central story; two background scenes still delay the promised experiment. |
| [Frida Kahlo](frida-kahlo.md) | 774 | 681 | 1020 | 8 → 8 | More practical creativity and support; repetition and timeline problems remain. |
| [Eugene V. Debs](eugene-debs.md) | 948 | 914 | 1170 | 8 → 8 | A clearer Pullman-to-socialism thread; legal claims and final-review edits still need care. |

Word counts include the hook, reveal, body and closing. All candidates are shorter than both their baselines and their targets; they reach approximately 67–78% of the requested word budgets. Cutting unrelated biography is useful, but it should leave room to develop decisions and methods rather than merely shorten the film.

## Reading the results

**Bert:** The new ending stops after the match and diagnosis instead of adding the son's death and the 2004 honour. The hook and first scene now develop the same collision. The practical throwing technique and other people's support remain. However, scene 6 still does not explicitly return to Wembley, and the account of his prisoner classification omits a later qualification present in the evidence. The closing question about continuing when stopping is easier also risks making the injury itself the inspirational lesson; acceptance and the people who helped him offer a better focus.

**Curie:** The film now follows measurement, anomalous mineral readings, the shed and discovery, with a matching title and endpoint. This is a useful shift away from an X-ray-van promise followed by a whole-life biography and death. It still opens the body with Paris and meeting Pierre. The hook combines the shed and a swinging needle without directly supporting that combination in the cited evidence. The reviewer proposed another hook, but it exceeded the word limit and was correctly reported as an unapplied correction. The discovery's explanation also needs a source check; narration should not treat an inferred connection as a verified one.

**Frida:** The shorter crash account leads into her mother's adapted easel, her father's paints and the mirror. The ending question asks what the listener could change around them to keep making things they care about. The film ends with painting and an exhibition rather than extending through amputation and suicide. However, the two Mexico City return sentences repeat each other. April and summer 1938 are presented out of order, and a jump to later surgery lacks a clear date. The divorce/reconciliation claim in scene 5 is inherited from fact `f26`; it needs independent verification rather than being trusted simply because it appears in the ledger. The phrase “one account says” remains vague attribution.

**Debs:** The new version stays with Pullman, the first jail term, reading and his political change, instead of continuing into a second imprisonment and the later presidential campaign. The obituary attribution is more specific than the baseline's production-style “source says.” However, the opening still starts with institutional background. Scene 4 says the conspiracy case ended in conviction, while scene 5 says the charge was dropped: that internal contradiction needs resolution. Interpretive claims about the government's motives need attribution. A partially applied pair of reviewer edits also duplicated the juror/charge information; the follow-up safeguard described below now rejects that edit pattern.

## Follow-up fixes and verification

The final PR includes deterministic safeguards added after these four generations:

1. When final review selects or corrects a hook, audio timing cannot restore an older alternative. A focused shortening rewrite starts from the reviewed hook.
2. A proposed review edit is rejected if it absorbs most of the neighbouring sentence's information and leaves that sentence in place. Replaying the two recorded Debs scene-5 proposals on their original text preserved the original scene and flagged both proposals. See [offline-repair-replay.json](offline-repair-replay.json). This is a bounded offline replay, not a regenerated script or new model review.
3. Comparison reports distinguish saved usage from calls incurred in the current run. The script text and generation SHAs in the linked reports remain unchanged; only the report wording about costs was corrected.

Python compilation, 194 initial targeted checks and the full 1,204-test suite passed on the generation revision. The final-review safeguards pass 78 focused tests, including 18 new regression tests in the PR. Final revision CI status is recorded in the PR and the linked [CI run](https://github.com/SathiyarajS/video-creator/actions/runs/39652601594).

## What the next editorial iteration should address

The priority is to validate opening alignment and a dated event sequence before drafting, then use the saved word budget to explain concrete choices, methods and consequences. The existing final review should propose complete multi-sentence corrections when edits depend on one another. Unresolved factual or chronology concerns need resolution before publication; making them visible is an improvement, not a substitute for resolving them.

The complete generated scripts and review records are preserved in the four linked Markdown files. [metrics.json](metrics.json) records hashes, revisions, calls and usage. Cost figures are pipeline estimates, not invoices; reused baseline calls were not incurred again in this run. The raw workflow artifacts contain the evidence and expire after the workflow's 14-day retention period.
