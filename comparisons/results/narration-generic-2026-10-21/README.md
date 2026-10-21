# PR #12: fresh narration comparison

**Verdict: clearer story direction, but not consistently better finished narration. Keep PR #12 as a draft.** The latest revision improves several openings and endpoints, but important qualifications and chronology still fail to survive planning and review. The normal final review also introduces some avoidable repetition and awkward wording. These are editorial findings from four samples, not measured engagement gains.

## What was compared

- Main: `44477190d86b7db8b3d30975e532c73a1bdaaeeb`.
- Latest PR #12: `0587f1236339bb8eeb471c0d734ff73a9398d54e`.
- Earlier PR sample, used as a secondary reference: `56cb532b6c3444ec9f7968914811d4d6b4c3dbfa`.
- [Fresh comparison run](https://github.com/SathiyarajS/vdo-creator-action-workflow/actions/runs/39677762437): all four generation jobs succeeded on 2026-10-21 UTC.
- Four fresh candidates; saved main baselines reused without modification. Each pair has identical source and evidence digests, subject and target word budget. Outlines were independently generated.
- Same recorded stage/model/call combinations in each main/latest pair: eight text calls per script, including exactly one final review. No extra review pass or selected reroll.
- No audio, images, rendered videos or audience tests were generated. This comparison cannot establish delivery quality, retention or CTR.

The head also passes [full repository CI](https://github.com/SathiyarajS/video-creator/actions/runs/39677688128): **1,208 tests**. The small `0587f12` follow-up restores two prompt phrases expected by regression tests. Green workflow/CI checks mean successful execution and passing software tests; they do not mean the narration is factually or editorially approved.

## Results by subject

| Subject | Improvement over saved main | Remaining problem or regression | Assessment |
|---|---|---|---|
| [Bert Trautmann](bert-trautmann.md) | Finishes the promised final-and-diagnosis story instead of appending his son's death and later honours. The injury and no-substitute constraint are immediate. | Omits the later B/non-Nazi reclassification already present in the ledger and main script. Omits the injury that caused the goalkeeper switch. The reviewer inserts spoken production commentary. | Better focus; weaker completeness around a sensitive claim. |
| [Marie Curie](marie-curie.md) | Opens with the measurement and explains the electrometer immediately. The story no longer sells wartime X-ray vans while spending most of its time elsewhere. The personal question is practical. | The shed location is attached to a specific measurement without sufficient support. The discovery method is compressed. The reviewer introduces adjacent Nobel repetition and makes the title less clear. | Stronger opening and promise; review still prevents a clean win. |
| [Frida Kahlo](frida-kahlo.md) | Opens with the easel, mirror and parents' help. The closing asks about adapting how one works, and omits the baseline's suicide/diary ending. | The lengthy injury inventory returns. The script inherits an incorrect divorce chronology, adds unsupported timing precision, and wanders beyond its chosen exhibition endpoint. | Better entry into the story, but the full script is mixed. |
| [Eugene V. Debs](eugene-debs.md) | Keeps the Pullman-to-socialism thread instead of adding the later wartime prosecution and election. Gives the company's stated wage-cut reason as well as the workers' response. | Still delays the promised boycott for two background scenes. Preserves a trial claim conflicting with another ledger entry, repeats the injunction setup, and states a political interpretation in the narrator's voice. | Better scope; important accuracy and neutrality issues remain. |

## Concrete examples

### Trautmann: preserve qualifications, not just the accusation

The latest narration says the authorities classed him as a category C prisoner and regarded him as a Nazi. The frozen ledger also contains `f41`, his later B/non-Nazi reclassification. Main included it; both sampled PR revisions omit it. That omission changes the balance of the account. A general instruction to preserve qualifying outcomes has not reliably enforced this dependency.

The goalkeeper switch similarly uses `f44` but leaves out the injury in `f43`, weakening cause and action. The final review changes a passage to include **“the source describes Trautmann as the hero”**. This is awkward production language, not useful named attribution. The personal question about remaining in a role when leaving would be easier also sits uncomfortably next to playing with a serious injury; an inspiring ending should not turn that dangerous act into an imitation prompt.

Compared with the earlier PR sample, this is not a decisive improvement. The endpoint remains better than main, but the missing qualification persists.

### Curie: the experiment arrives sooner, but the review damages the finish

Main opened around widowhood and mobile X-ray work; the earlier PR still spent its first two scenes on student and marriage background. The latest first scene explains the electrometer, uranium rays and air conductivity. That is a concrete improvement in delivering the discovery promise.

The final scene now contains consecutive sentences:

> In 1911 she received a second Nobel Prize. In 1911 she won the Chemistry prize for the discovery of those two elements.

The first sentence is a recorded final-review replacement. The review should inspect the resulting paragraph, not only whether the replacement is individually supported.

The reviewer also changes **“How Did Marie Curie Trace Radiation to the Atom Itself?”** to **“Marie Curie and the Shed Where Radiation Met the Atom.”** My editorial judgment is that the revised title is less concrete. The shed-based opening still carries a location inference the review itself questions. Neither title has been tested with viewers.

The ending question, **“What small thing in your own life could you start measuring carefully?”**, is an example of accessible inspiration based on a method. It works better than adding a generic persistence slogan.

### Kahlo: a useful practical opening, followed by avoidable drift

The new first scene immediately shows how a specially made easel, borrowed paints and a mirror enabled painting from bed. That meets the title's promise and makes support visible.

However, the next scene lists extensive injuries; this is more prolonged than the earlier PR's shorter account. The latest script also says the productive years of 1937–1938 followed a divorce and reconciliation. The inherited ledger entry `f26` is unreliable here: the [Frida Kahlo Museum chronology](https://www.museofridakahlo.org.mx/frida/?lang=en) places the divorce in 1939 and remarriage in 1940. The saved main sample avoided this particular false chronology; both PR samples repeat it.

The opening's **“Three months after the accident”** turns a duration of confinement into a precise start date. The reviewer flags that distinction but leaves the wording unchanged. Scene 3's review edit also repeats the first-exhibition information already in the preceding sentence.

The plan chooses the 1953 exhibition as the endpoint, but the script adds the later amputation before returning to an April quotation. The practical closing question is stronger than main's suffering-heavy conclusion, but that alone does not make the whole narration stronger. The earlier PR's environment-adaptation question was at least as effective.

### Debs: narrower scope does not resolve evidence conflicts

The latest script retains **“They were later tried and convicted of conspiracy to halt the free flow of mail.”** This follows ledger entry `f140`, while `f129` describes the conspiracy charge being dropped after a juror became ill. The [University of Minnesota's Clarence Darrow collection](https://librarycollections.law.umn.edu/darrow/trials_details.php?id=10) distinguishes the contempt conviction from the separate criminal trial ending in a mistrial after a juror's illness. The script needs to distinguish those proceedings rather than choose a convenient ledger sentence.

The latest version no longer contains the earlier PR's adjacent duplicated sick-juror sentence, but it omits that branch of the evidence entirely. Therefore its absence is not proof that the contradiction was resolved.

The line **“But the military was not impartial”** remains an unattributed judgment. Describing the troops' actions and effects, and attributing contested interpretations, would preserve the conflict without making the narrator an advocate. Conversely, explaining that the company cited falling revenue is a useful addition of relevant context. Neutrality should preserve documented actions and outcomes, not manufacture equal credibility for every claim.

The two background scenes before the boycott are a regression relative to the earlier PR's one-scene delay. The final review notices the opening problem but does not repair it.

## Length and recorded text cost

| Subject | Main words | Earlier PR words | Latest PR words | Target | Main estimated USD | Latest estimated USD |
|---|---:|---:|---:|---:|---:|---:|
| Bert Trautmann | 777 | 709 | 752 | 960 | 0.4500 | 0.4371 |
| Marie Curie | 726 | 655 | 676 | 900 | 0.4484 | 0.4294 |
| Frida Kahlo | 774 | 681 | 788 | 1020 | 0.4159 | 0.4421 |
| Eugene V. Debs | 948 | 914 | 865 | 1170 | 0.4539 | 0.4424 |
| **Total** | **3,225** | **2,959** | **3,081** | **4,050** | **1.7682** | **1.7510** |

These are pipeline rate-table estimates for recorded text stages, not invoices or full-video costs. Only the latest candidates incurred generation calls in this run; saved baselines were reused. Latest text cost is approximately 1% below the saved main total, which is ordinary sample variation rather than evidence of a general saving. Models and recorded main/latest call counts match. The older Curie sample recorded seven calls rather than eight, so its lower cost should not be interpreted as a like-for-like saving.

Latest scripts reach approximately 74–78% of their requested word counts. More words are not inherently better: restore necessary methods, transitions and qualifications instead of adding padding to reach a quota. Audio duration was not measured.

## What should change next

1. **Enforce evidence dependencies before drafting.** Resolve conflicting dates/outcomes and carry necessary qualifying or causal facts alongside selected claims. Ambiguous claims should be qualified, omitted or held for review rather than silently treated as settled. This is generic across fields; no person-name exceptions are needed.
2. **Make the existing review prioritize material errors.** Give chronology, trial/outcome distinctions, missing qualifications, opening continuity and unsupported links priority over stylistic edits. Re-check the whole affected paragraph for repetition and new implications after applying changes. Retain unresolved warnings.
3. **Check the promised story and its endpoint against the completed script.** Open on the promised action or question, include enough method to make the outcome understandable, and remove material that does not advance the chosen thread. Review the actual final title and thumbnail text together; avoid rewriting acceptable packaging merely to sound more dramatic.

Keep the current models while fixing these stage contracts. The present comparison does not isolate model quality. If a reviewer still misses a small set of known errors after those changes, test a stronger review configuration separately on the same saved scripts.

All four latest candidates remain `needs_attention`. That status is a warning, not a numerical quality score; the specific issues above are the reason to keep this PR in draft. One sample per subject/revision is insufficient to establish consistent improvements across hundreds of personalities. No merge or publication was performed.

## Reproducibility

[metrics.json](metrics.json) records commit IDs, source/evidence hashes, stage/model/call usage, budgets and per-sample metrics. The linked subject reports contain complete main/latest narrations and their recorded review findings. The [previous report](https://github.com/SathiyarajS/vdo-creator-action-workflow/tree/783a0862ac9dd065552c37e965eae50688901655/comparisons/results/narration-focus-2026-10-21) preserves the earlier PR comparison. Historical spot checks above were used for assessment only; frozen input evidence was not altered during generation.
