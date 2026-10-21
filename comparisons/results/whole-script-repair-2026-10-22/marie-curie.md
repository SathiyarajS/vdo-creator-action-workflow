# Editorial assessment

The newer script starts with the electrometer and the actual measurement, giving the audience a concrete question. The previous repeated Nobel introduction is absent. However, the writer draft repeats the atomic hypothesis several times within scene 2.

The reviewer supplied a coherent complete-scene edit removing that repetition. The original `31dddd4` guard incorrectly rejected it because the edit kept “hypothesized” but removed another sentence containing “might.” The follow-up recognizes hypothesis language without allowing a hypothesis to become a proven fact. Replaying the saved response offline commits the scene 2 and scene 6 changes together; scene 2 contains “She hypothesized” once. That replay is not another generated script or a second model review.

Editorial concerns remain: the proposed scene 6 phrase “Her work habits were casual about the materials” adds a debatable judgment, and thumbnail wording “AIR CONDUCTS URANIUM'S RAYS” is unclear about air conducting electricity. The reviewer did not reliably resolve either. A successful transaction is not editorial approval.

---

# Narration comparison: Marie Curie

Same source, evidence ledger and target word budget; independently generated outlines. One sample per revision. Model variation remains. This does not measure viewer engagement.

Evidence SHA-256: `eda99f993ac29c1c15a9fd21e7dd932f32fb51637d2e820402e12c4b3e210246`

Check the opening against its title, the cause/action/consequence of each turn, flashback departures and returns, paragraph repetition, ending focus, and attribution and tone where controversy appears. Review notes are model observations, not a quality score or proof of correctness.

## Before

Code: `0587f1236339bb8eeb471c0d734ff73a9398d54e`

Title: Marie Curie and the Shed Where Radiation Met the Atom

Thumbnail text: AIR CONDUCTS NEAR URANIUM

Packaging promise: {"audience_promise": "Watch how Marie Curie tested uranium with an electrometer in a leaky shed and found that radiation came from the atom itself.", "central_question": "Can Marie Curie prove that radiation comes from the atom itself, and win the laboratory her work deserves?", "fact_ids": ["f45", "f46", "f47", "f51", "f56"], "opening_approach": "Open on the electrometer in the converted shed as the air around a uranium sample begins to conduct electricity, then ask what that reading means.", "title_direction": "The Shed Where the Atom Cracked", "thumbnail_direction": "Marie Curie at a battered electrometer in a dim shed, with a faint glow from a sample in the dark."}

Words: 676; target: 900; text calls: 8

Final review status: needs_attention

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 38132 | 1395 | 0.0902 |
| story_pick | claude-sonnet-5-5 | 2 | 62477 | 3663 | 0.1616 |
| writer | claude-sonnet-5-5 | 2 | 71708 | 2806 | 0.1715 |
| metadata | gpt-6-luna | 1 | 13057 | 330 | 0.0015 |
| poster | gpt-6-luna | 1 | 12659 | 1400 | 0.0020 |
| screenplay | gpt-6-luna | 1 | 5212 | 4302 | 0.0027 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

In a leaky shed, her husband's instrument showed air conducting electricity near uranium.

### Name reveal

This is Marie Curie, and that reading began her search for where radiation comes from.

### Scene 1: A Measurable Mystery

Marie Curie was looking for a thesis subject. Henri Becquerel had found that uranium gave off rays, and she decided to look into them. She used an innovative technique to investigate her samples. The instrument was her husband Pierre's electrometer, a device for measuring electric charge. With it she found that uranium rays made the air around a sample conduct electricity. That gave her something she could measure and compare. Her first result was simple. The activity of uranium compounds depended only on how much uranium they held. So where was the radiation coming from?

### Scene 2: The Atom Itself

Her measurements pointed one way. The radiation did not seem to come from molecules acting on each other. She hypothesized that it must come from the atom itself. That was the idea she settled on. The reading on the electrometer was no longer only a number. It now said something about what matter is made of. People then assumed that atoms were indivisible, that nothing could happen inside one. Her hypothesis became an important step in disproving that assumption. It was only a hypothesis. It still needed evidence, and it needed a place to find it.

### Scene 3: The Leaking Shed

That place was not much. The Curies had no dedicated laboratory. Most of their research was carried out in a converted shed next to ESPCI, the school where Pierre taught. The shed had once been a medical school dissecting room. It was poorly ventilated and not even waterproof. ESPCI did not sponsor her research. Instead she received subsidies from metallurgical and mining companies, and from various organisations and governments. They also worked with radioactive substances without any protection. They were unaware of the harmful effects of radiation exposure. In that shed, she kept comparing minerals.

### Scene 4: Stronger Than Uranium

Her studies were systematic, and they included two uranium minerals. One was pitchblende. The other was torbernite, also known as chalcolite. Then the electrometer gave her an odd answer. Pitchblende was four times as active as uranium itself. Chalcolite was twice as active. A mineral should not outdo the uranium inside it. What followed was a period of intense research into radioactivity. It showed that thorium is radioactive too. And Marie and Pierre Curie discovered two more radioactive elements, polonium and radium.

### Scene 5: Recognition and a Promise

In December 1903 came the Nobel Prize in Physics. The committee had first meant to honour only Pierre and Henri Becquerel. Magnus Gösta Mittag-Leffler, a committee member and advocate for women scientists, alerted Pierre. After Pierre's complaint, Marie's name was added. The prize money let the Curies hire their first laboratory assistant. Then the University of Geneva offered Pierre a position. Galvanised by that, the University of Paris gave him a professorship and the chair of physics. Still, the Curies had no proper laboratory. Pierre complained again, and the university relented. It agreed to furnish a new one. It would not be ready until 1906.

### Scene 6: Pierre's Chair

On 19 April 1906, Pierre Curie died in a road accident. Curie was devastated by her husband's death. The new laboratory the university had promised was due that same year. Less than a month later, on 13 May, the physics department of the University of Paris made a decision. It would keep the chair created for Pierre, and offer it to Marie. She accepted it. She hoped to create a world-class laboratory as a tribute to her husband.

### Scene 7: Second Prize, Own Laboratory

In 1911 she received a second Nobel Prize. In 1911 she won the Chemistry prize for the discovery of those two elements. It named the isolation of radium and the study of the nature and compounds of this remarkable element. And the place she had hoped for took shape. The Curie laboratory, directed by Maria Skłodowska-Curie, was dedicated to physics and chemistry research.

### Closing

She had proposed that radiation comes from the atom, and the Curie laboratory she directed was dedicated to physics and chemistry research. What small thing in your own life could you start measuring carefully?

### Final review and generation warnings

```json
{
  "review": {
    "reported": [],
    "deleted": [],
    "early_answers": [],
    "unsupported": [],
    "flow_fixed": [
      {
        "scene": 6,
        "sentence": "Marie was devastated by her husband's death.",
        "replacement": "Curie was devastated by her husband's death.",
        "fact_ids": [
          "f67"
        ],
        "kind": "passage",
        "reason": "Use the source wording and keep the name consistent."
      },
      {
        "scene": 7,
        "sentence": "Years of work on radium and polonium brought a second Nobel Prize.",
        "replacement": "In 1911 she received a second Nobel Prize.",
        "fact_ids": [
          "f3"
        ],
        "kind": "passage",
        "reason": "Removes the unsupported 'years of work' causal framing and the repetition with the next sentence."
      }
    ],
    "skipped": [
      "package thumbnail refused: thumbnail must have two legible lines"
    ],
    "factual_review_status": "concerns_reported",
    "review_status": "needs_attention",
    "packaging_fixed": [
      {
        "field": "title",
        "before": "How Did Marie Curie Trace Radiation to the Atom Itself?",
        "after": "Marie Curie and the Shed Where Radiation Met the Atom",
        "fact_ids": [
          "f45",
          "f47",
          "f51"
        ]
      },
      {
        "field": "description",
        "before": "Her results suggested that radiation came from the atom itself, challenging the assumption that atoms were indivisible.",
        "after": "She hypothesized that radiation came from the atom itself, an important step in disproving the assumption that atoms were indivisible.",
        "fact_ids": [
          "f47",
          "f48"
        ]
      },
      {
        "field": "description",
        "before": "Her work later earned her the 1911 Nobel Prize in Chemistry, and she directed a laboratory devoted to physics and chemistry research.",
        "after": "In 1911 she won the Nobel Prize in Chemistry, and the Curie laboratory she directed was dedicated to physics and chemistry research.",
        "fact_ids": [
          "f3",
          "f138"
        ]
      },
      {
        "field": "description",
        "before": "What everyday thing could you start measuring carefully, to see whether it means something different than you assumed?",
        "after": "What small thing in your own life could you start measuring carefully?",
        "fact_ids": [
          "f45"
        ]
      }
    ],
    "rejected_edits": [
      {
        "field": "thumbnail",
        "before": "AIR CONDUCTS NEAR URANIUM",
        "after": "A SHED, A READING\nTHE ATOM?",
        "fact_ids": [
          "f45",
          "f47",
          "f51"
        ],
        "area": "packaging",
        "reason": "thumbnail must have two legible lines"
      }
    ],
    "changed_scenes": [
      6,
      7
    ],
    "opening_fixed": {
      "from": "In a leaky shed, a borrowed instrument showed air conducting electricity near uranium.",
      "to": "In a leaky shed, her husband's instrument showed air conducting electricity near uranium."
    },
    "reveal_fixed": {
      "from": "This is Marie Curie.",
      "to": "This is Marie Curie, and that reading began her search for where radiation comes from."
    },
    "review_notes": [
      {
        "area": "chronology",
        "scene": 3,
        "quote": "That place was not much.",
        "fact_ids": [
          "f51",
          "f52"
        ],
        "issue": "The shed is described as the Curies' later workplace (after 1897), while scene 1 and the hook place the first electrometer work there; the source does not state where the first measurements were made."
      },
      {
        "area": "packaging",
        "scene": 1,
        "quote": "Marie Curie was looking for a thesis subject.",
        "fact_ids": [
          "f43"
        ],
        "issue": "The first scene gives background before the shed, so the promised shed setting appears only in scene 3."
      }
    ],
    "superseded_notes": [],
    "closing": {
      "from": "What everyday thing could you start measuring carefully, to see whether it means something different than you assumed?",
      "to": "What small thing in your own life could you start measuring carefully?"
    },
    "closing_review": {
      "skipped": [],
      "flow_fixed": [
        {
          "scene": 1,
          "sentence": "She had traced radiation to the atom, and the laboratory the Curies never had was finally hers to direct, dedicated to physics and chemistry research.",
          "replacement": "She had proposed that radiation comes from the atom, and the Curie laboratory she directed was dedicated to physics and chemistry research.",
          "fact_ids": [
            "f47",
            "f138"
          ],
          "kind": "passage",
          "reason": "She hypothesized the atomic origin rather than proving it, and the sources do not say the laboratory was the one the Curies never had."
        }
      ]
    },
    "factual_concerns": [
      {
        "scene": 1,
        "quote": "The activity of uranium compounds depended only on how much uranium they held.",
        "fact_ids": [
          "f46"
        ],
        "issue": "Supported, but scene 1 headline micro-payoff overstates a general quantity relationship; keep wording as sourced.",
        "status": "unresolved"
      },
      {
        "scene": 3,
        "quote": "In that shed, she kept comparing minerals.",
        "fact_ids": [
          "f55"
        ],
        "issue": "Links the shed to the mineral studies; the source does not state where those comparisons were made.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": [],
    "pending_corrections": [
      "package thumbnail refused: thumbnail must have two legible lines"
    ]
  },
  "warnings": [
    "scene 1: connective 'and' is not but/therefore",
    "scene 2: connective 'so' is not but/therefore",
    "scene 4: connective 'then' is not but/therefore",
    "scene 6: connective 'afterward' is not but/therefore",
    "scene 7: connective 'finally' is not but/therefore",
    "payoff at scene 2 of 7 is too early; the thumbnail promise should land in the final third",
    "Thumbnail payoff occurs before the final third",
    "Screenplay structure settled in code: scene 4 capability -> human_meaning",
    "Screenplay structure settled in code: scene 7 consequence -> resistance",
    "Screenplay structure settled in code: one hook fact kept",
    "Source part 3: part 3: dropped 1 fact(s) without a valid source_id",
    "Coverage: 4 fact(s) recovered from 20 sentence(s) that yielded none",
    "Writer re-asked scene 2: 36 words against a target of 140: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 3: 72 words against a target of 105: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 4: 60 words against a target of 92: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 5: 77 words against a target of 118: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 6: 48 words against a target of 118: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 7: 49 words against a target of 66: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Unapplied final-review correction: package thumbnail refused: thumbnail must have two legible lines",
    "Unresolved factual concern: Supported, but scene 1 headline micro-payoff overstates a general quantity relationship; keep wording as sourced.",
    "Unresolved factual concern: Links the shed to the mineral studies; the source does not state where those comparisons were made.",
    "Passage fixed in scene 6: \"Marie was devastated by her husband's death.\" -> \"Curie was devastated by her husband's death.\"",
    "Passage fixed in scene 7: 'Years of work on radium and polonium brought a second Nobel Prize.' -> 'In 1911 she received a second Nobel Prize.'"
  ]
}
```

## After

Code: `31dddd4c13c4e0d1438eec2d72782d43901348a4`

Title: Marie Curie: Why Was Pitchblende More Active Than Uranium?

Thumbnail text: AIR CONDUCTS URANIUM'S RAYS

Packaging promise: {"audience_promise": "Watch a young physicist turn one odd measurement of uranium into the discovery of new elements, in a leaky shed with an electrometer.", "central_question": "Why was a mineral more radioactive than pure uranium, and could Marie Curie find out what was hidden in it?", "fact_ids": ["f43", "f45", "f46", "f47", "f51", "f52", "f56", "f3"], "opening_approach": "Open on the electrometer measuring a uranium sample, showing the air around it conducting electricity, before any background.", "title_direction": "The Shed Where Radium Was Found", "thumbnail_direction": "A woman at a bench in a dim wooden shed, with a faint glow from small tubes in the dark."}

Words: 748; target: 900; text calls: 8

Final review status: needs_attention

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 47689 | 1263 | 0.1080 |
| story_pick | claude-sonnet-5-5 | 2 | 68109 | 4656 | 0.1828 |
| writer | claude-sonnet-5-5 | 2 | 70941 | 2838 | 0.1703 |
| metadata | gpt-6-luna | 1 | 12009 | 283 | 0.0013 |
| poster | gpt-6-luna | 1 | 11605 | 1529 | 0.0019 |
| screenplay | gpt-6-luna | 1 | 5244 | 4206 | 0.0026 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

Near a uranium sample, the air began to conduct electricity. She measured it.

### Name reveal

This is Marie Curie, and that measurement began the search for radium.

### Scene 1: The Electrometer

Marie Curie had a sample of uranium and her husband's electrometer, a sensitive device for measuring electric charge. Pierre and his brother had developed a version of it years before. She set the sample near it and found that uranium's rays made the surrounding air conduct electricity. Henri Becquerel had recently found that uranium gave off rays on its own. Influenced by that and by the discovery of X-rays, she decided to take uranium rays as a possible field for her thesis. And she used an innovative technique to investigate her samples. What would the measurements show about where that activity came from?

### Scene 2: Coming From the Atom

The technique gave her a first result. The activity of the uranium compounds depended only on the quantity of uranium present. Nothing else changed it. So she looked at what that could mean. Radiation might come from some interaction between molecules. She hypothesized it did not. She hypothesized that the radiation must come from the atom itself. She hypothesized that the radiation was not the outcome of some interaction of molecules but must come from the atom itself. That hypothesis was an important step in disproving the assumption that atoms were indivisible. A measurement of air and electric charge had led her to a question about what an atom is.

### Scene 3: The Shed

Life went on around the measurements. To support her family, Marie began teaching at the École normale supérieure. The research itself had no proper home. The Curies did not have a dedicated laboratory. Most of their work was carried out in a converted shed next to ESPCI, the Paris school where Pierre taught. The shed had once been a medical school dissecting room. It was poorly ventilated and not even waterproof. ESPCI did not sponsor her research. But she found support elsewhere, receiving subsidies from metallurgical and mining companies, and from various organisations and governments. And there was something none of them knew. The Curies were unaware of the harmful effects of radiation exposure, and they kept working with radioactive substances without protection. Next, her measurements would leave uranium behind.

### Scene 4: Stronger Than Uranium

She worked systematically, and her studies included two uranium minerals. One was pitchblende. The other was torbernite, also known as chalcolite. She put each one to the electrometer and compared it with uranium itself. The numbers were not what uranium alone should give. Her electrometer showed that pitchblende was four times as active as uranium itself. Chalcolite was twice as active. Both minerals contain uranium, yet both gave off more than uranium did. What was in them?

### Scene 5: Two New Elements

Pierre and Marie Curie followed that question into a period of intense research into radioactivity. They determined that thorium is also radioactive. And they discovered two additional radioactive elements, polonium and radium. Marie named the first element they discovered polonium, after her native country. Recognition came in December 1903. The Royal Swedish Academy of Sciences awarded the Nobel Prize in Physics to Pierre, Marie and Henri Becquerel. But at first the committee had meant to honour only Pierre and Becquerel. A committee member, the Swedish mathematician Magnus Gösta Mittag-Leffler, who advocated for women scientists, alerted Pierre. After Pierre's complaint, Marie's name was added to the nomination. So she shared the prize with her husband, for their joint researches on the radioactivity phenomena Becquerel had discovered. The award money let the Curies hire their first laboratory assistant. Finding radium was one step. Holding it in hand was another.

### Scene 6: Isolating Radium

Discovery and isolation were separate steps. In 1911 Marie won the Nobel Prize in Chemistry. It named the discovery of radium and polonium, by the isolation of radium and the study of the nature and compounds of this remarkable element. By then the work had left its mark on her daily habits. She had carried test tubes containing radioactive isotopes in her pocket. She stored them in her desk drawer. She remarked on the faint light the substances gave off in the dark. The damaging effects of ionising radiation were not known at the time of her work. And the contamination remains. Her papers from the 1890s are considered too dangerous to handle.

### Closing

Her measurements led from uranium to radium, and to the idea that radiation comes from inside the atom. Her papers from that time are still too radioactive to handle. When did a result surprise you enough to make you rethink what you assumed?

### Final review and generation warnings

```json
{
  "review": {
    "reported": [],
    "deleted": [],
    "early_answers": [],
    "unsupported": [],
    "flow_fixed": [],
    "skipped": [
      "scene revision 2 refused: uncertainty or attribution removed"
    ],
    "factual_review_status": "concerns_reported",
    "review_status": "needs_attention",
    "rejected_edits": [
      {
        "scene": 2,
        "before": "The technique gave her a first result. The activity of the uranium compounds depended only on the quantity of uranium present. Nothing else changed it. So she looked at what that could mean. Radiation might come from some interaction between molecules. She hypothesized it did not. She hypothesized that the radiation must come from the atom itself. She hypothesized that the radiation was not the outcome of some interaction of molecules but must come from the atom itself. That hypothesis was an important step in disproving the assumption that atoms were indivisible. A measurement of air and electric charge had led her to a question about what an atom is.",
        "after": "The technique gave her a first result. The activity of the uranium compounds depended only on the quantity of uranium present. So she looked at what that could mean. She hypothesized that the radiation was not the outcome of some interaction of molecules but must come from the atom itself. That hypothesis was an important step in disproving the assumption that atoms were indivisible. A measurement of air and electric charge had led her to a question about what an atom is.",
        "fact_ids": [
          "f46",
          "f47",
          "f48"
        ],
        "area": "narration",
        "reason": "uncertainty or attribution removed"
      }
    ],
    "changed_scenes": [],
    "review_notes": [
      {
        "area": "evidence",
        "issue": "The discovery of polonium and radium is given without a date, while the 1911 prize cites isolation of radium.",
        "fact_ids": [
          "f152",
          "f3"
        ]
      },
      {
        "area": "review",
        "issue": "The whole proposed revision was rejected. Original narration, opening, closing and package remain unchanged; proposed fixes and concerns require follow-up."
      }
    ],
    "superseded_notes": [
      {
        "area": "packaging",
        "scene": 1,
        "quote": "AIR CONDUCTS URANIUM'S RAYS",
        "fact_ids": [
          "f45"
        ],
        "issue": "The thumbnail is accurate but the shed image and the promise of discovering new elements are not shown; the discovery date and radium isolation interval remain unresolved."
      }
    ],
    "factual_concerns": [
      {
        "scene": 5,
        "quote": "Pierre and Marie Curie followed that question into a period of intense research into radioactivity.",
        "fact_ids": [
          "f152",
          "f56"
        ],
        "issue": "Sources do not directly link the pitchblende anomaly to the discovery of polonium and radium; the link is implied.",
        "status": "unresolved"
      },
      {
        "scene": 1,
        "quote": "What would the measurements show about where that activity came from?",
        "fact_ids": [
          "f45"
        ],
        "issue": "Rhetorical framing; fine but the scene's thesis choice and uranium sample are sourced separately.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": [],
    "evidence_issues": [
      {
        "fact_ids": [
          "f152",
          "f3"
        ],
        "issue": "The discovery of polonium and radium is given without a date, while the 1911 prize cites isolation of radium.",
        "instruction": "Treat discovery and isolation as separate steps and give no date or interval for the discovery.",
        "status": "unresolved"
      }
    ],
    "pending_corrections": [
      "scene revision 2 refused: uncertainty or attribution removed"
    ],
    "transaction_status": "rejected_original_retained",
    "proposed_changes": {
      "flow_fixed": [
        {
          "scene": 6,
          "sentence": "Discovery and isolation were separate steps. In 1911 Marie won the Nobel Prize in Chemistry. It named the discovery of radium and polonium, by the isolation of radium and the study of the nature and compounds of this remarkable element. By then the work had left its mark on her daily habits. She had carried test tubes containing radioactive isotopes in her pocket. She stored them in her desk drawer. She remarked on the faint light the substances gave off in the dark. The damaging effects of ionising radiation were not known at the time of her work. And the contamination remains. Her papers from the 1890s are considered too dangerous to handle.",
          "replacement": "Discovery and isolation were separate steps. In 1911 Marie won the Nobel Prize in Chemistry. It named the discovery of radium and polonium, by the isolation of radium and the study of the nature and compounds of this remarkable element. Her work habits were casual about the materials. She had carried test tubes containing radioactive isotopes in her pocket. She stored them in her desk drawer. She remarked on the faint light the substances gave off in the dark. The damaging effects of ionising radiation were not known at the time of her work. And the contamination remains. Her papers from the 1890s are considered too dangerous to handle.",
          "fact_ids": [
            "f3",
            "f105",
            "f114"
          ],
          "kind": "complete_scene",
          "evidence_additions": [],
          "reason": "Removes the unsupported implication about timing ('By then') and the 'mark on her habits' framing."
        }
      ],
      "packaging_fixed": [],
      "optional_cuts": [],
      "deleted": [],
      "early_answers": []
    },
    "packaging_fixed": [],
    "optional_cuts": []
  },
  "warnings": [
    "scene 1: connective 'from that measurement' is not but/therefore",
    "scene 2: connective 'the measurements lead further' is not but/therefore",
    "scene 3: connective 'the research takes place' is not but/therefore",
    "scene 4: connective 'beyond uranium' is not but/therefore",
    "scene 5: connective 'the search yields' is not but/therefore",
    "scene 6: connective 'the work continues' is not but/therefore",
    "payoff at scene 2 of 6 is too early; the thumbnail promise should land in the final third",
    "Thumbnail payoff occurs before the final third",
    "Screenplay structure settled in code: scene 4 capability -> choice",
    "Screenplay structure settled in code: scene 5 consequence -> recognition",
    "Screenplay structure settled in code: one hook fact kept",
    "Unresolved evidence issue: The discovery of polonium and radium is given without a date, while the 1911 prize cites isolation of radium.",
    "Source part 3: part 3: dropped 1 fact(s) without a valid source_id",
    "Coverage: 4 fact(s) recovered from 20 sentence(s) that yielded none",
    "Writer re-asked scene 2: peak_line is not copied exactly from the narration; 31 words against a target of 164: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 3: 89 words against a target of 140: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 4: 38 words against a target of 78: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 5: 88 words against a target of 172: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 6: 79 words against a target of 110: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Payoff scene has no usable peak line; the film keeps its plain payoff",
    "Unapplied final-review correction: scene revision 2 refused: uncertainty or attribution removed",
    "Unresolved factual concern: Sources do not directly link the pitchblende anomaly to the discovery of polonium and radium; the link is implied.",
    "Unresolved factual concern: Rhetorical framing; fine but the scene's thesis choice and uranium sample are sourced separately."
  ]
}
```

