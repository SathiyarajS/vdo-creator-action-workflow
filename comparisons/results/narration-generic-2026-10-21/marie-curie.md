# Narration comparison: Marie Curie

Same source, evidence ledger and target word budget; independently generated outlines. One sample per revision. Model variation remains. This does not measure viewer engagement.

Evidence SHA-256: `eda99f993ac29c1c15a9fd21e7dd932f32fb51637d2e820402e12c4b3e210246`

Check the opening against its title, the cause/action/consequence of each turn, flashback departures and returns, paragraph repetition, ending focus, and attribution and tone where controversy appears. Review notes are model observations, not a quality score or proof of correctness.

## Before

Code: `44477190d86b7db8b3d30975e532c73a1bdaaeeb`

Title: Marie Curie: The X-Ray Vans She Sent to the Front

Thumbnail text: X-RAYS TO THE FRONT

Packaging promise: {"audience_promise": "How Marie Curie turned a leaking shed laboratory and her own radium into X-ray vans that reached the front lines of World War I, while the radiation she worked with is believed to have damaged her health.", "central_question": "Can Marie Curie turn the radioactivity she uncovered in a leaking shed into something that saves lives?", "fact_ids": ["f52", "f45", "f56", "f66", "f69", "f72", "f74", "f77", "f105", "f103"], "opening_approach": "Open on her desk drawer with test tubes of glowing radioactive material, then move back to the shed where she measured them.", "title_direction": "The Little Curies: Marie Curie's War Vans", "thumbnail_direction": "Marie Curie beside a converted X-ray vehicle, with a faint blue glow from a test tube in her hand."}

Words: 726; target: 900; text calls: 8

Final review status: not recorded in this revision

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 43543 | 1572 | 0.1028 |
| story_pick | claude-sonnet-5-5 | 2 | 60992 | 3284 | 0.1548 |
| writer | claude-sonnet-5-5 | 2 | 79081 | 2493 | 0.1831 |
| metadata | gpt-6-luna | 1 | 17693 | 439 | 0.0020 |
| poster | gpt-6-luna | 1 | 17239 | 1595 | 0.0025 |
| screenplay | gpt-6-luna | 1 | 5295 | 5190 | 0.0031 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

A widow took her husband's post, then drove X-ray vans toward the war.

### Name reveal

This is Marie Curie, and those vans were called the Little Curies.

### Scene 1: The Glowing Drawer

She carried test tubes of radioactive material in her pocket. She stored them in her desk drawer. And she remarked on the faint light they gave off in the dark. The harm that continued, unprotected work with these substances could do was not yet known. The glow was plain to see. The danger was not.

### Scene 2: Arriving in Paris

It began in Paris, in late 1891. Maria, soon called Marie there, stayed briefly with her sister and brother-in-law. Then she rented a garret near the university and enrolled in physics, chemistry and mathematics. Her resources were meagre. In cold winters she wore all the clothes she had. She focused so hard on her studies that she sometimes forgot to eat. Years later, offered a wedding dress, she asked for one practical and dark, so she could wear it afterwards to the laboratory.

### Scene 3: Measuring Uranium Rays

Then came uranium rays. Influenced by two recent discoveries, she chose them as a possible subject for her thesis. Using her husband's electrometer, she found that the rays made the air around a sample conduct electricity. She hypothesized that the radiation came from the atom itself, not from molecules interacting. Then she compared minerals. Pitchblende was four times as active as uranium. Chalcolite was twice as active.

### Scene 4: The Shed

The Curies had no dedicated laboratory. Most of their research happened in a converted shed beside ESPCI, the Paris school where Pierre taught. It had once been a medical school dissecting room. It was poorly ventilated and not even waterproof. ESPCI did not sponsor her research. Subsidies came from metallurgical and mining companies, and from various organisations and governments.

### Scene 5: A Prize Almost Missed

In December 1903 the Nobel Prize in Physics went to Pierre, Marie and Henri Becquerel. But the committee had first meant to honour only Pierre and Becquerel. A committee member, the Swedish mathematician Magnus Gösta Mittag-Leffler, alerted Pierre. After Pierre complained, Marie's name was added. The Curies did not go to Stockholm. They were too busy, and Pierre, who disliked ceremonies, was feeling increasingly ill. The prize money let them hire their first laboratory assistant.

### Scene 6: After Pierre

On 19 April 1906, Pierre Curie died in a road accident. Marie was devastated. Her husband was gone, and the work they had shared now stood on her alone. Within weeks, the physics department of the University of Paris made a decision. On 13 May it chose to keep the chair that had been created for Pierre, and to offer it to her. She accepted. She hoped to create a world-class laboratory as a tribute to her husband.

### Scene 7: Little Curies

Then war came, and Curie saw a need. Field radiological centres were needed near the front lines. Battlefield surgeons could use them, and some amputations could be avoided when limbs could in fact be saved. So she studied. Quickly, she learned radiology, anatomy and automotive mechanics. She procured X-ray equipment, vehicles and auxiliary generators. She developed mobile radiography units, which came to be called petites Curies, the Little Curies. A military doctor helped her at first, and so did her 17-year-old daughter Irène. In the first year of the war, Curie directed the installation of 20 mobile radiological vehicles and another 200 radiological units at field hospitals. The radium came from her own one-gram supply.

### Scene 8: The Last Year

Soon after the war began, she tried to donate her gold Nobel medals to the war effort. The French National Bank refused them. Busy with the wartime work, she carried out very little scientific research. During the war she also served as a radiologist in field hospitals, where she was exposed to X-rays from unshielded equipment. On 4 July 1934, she died, aged 66, of aplastic anaemia believed to come from long-term radiation exposure. In 1995 her body was exhumed. The French radiation protection office concluded she could not have been exposed to lethal levels of radium. It said radium is a risk only if ingested, and speculated that her illness was more likely due to her wartime radiography.

### Closing

She turned a physicist's knowledge into vehicles and units that put X-rays near wounded soldiers, using her own radium. Its hazards were not yet understood, and the cause of her illness remains uncertain. When you act on what you know, how do you weigh the risks you cannot yet see?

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
        "scene": 1,
        "sentence": "She and Pierre did not know the harm that continued, unprotected work with these substances could do.",
        "replacement": "The harm that continued, unprotected work with these substances could do was not yet known.",
        "fact_ids": [
          "f105",
          "f53"
        ],
        "kind": "passage",
        "reason": "f53 says the Curies were unaware of the harm from their work in the shed, while the scene is built on f105, which is not tied to Pierre. The edit keeps the unawareness without adding a claim about Pierre."
      },
      {
        "scene": 8,
        "sentence": "As a radiologist in field hospitals, she was exposed to X-rays from unshielded equipment.",
        "replacement": "During the war she also served as a radiologist in field hospitals, where she was exposed to X-rays from unshielded equipment.",
        "fact_ids": [
          "f106"
        ],
        "kind": "passage",
        "reason": "The join to the earlier scenes needs an explicit return to the war after the donation and the research detail."
      },
      {
        "scene": 8,
        "sentence": "It said radium is a risk only if ingested, and speculated that her wartime radiography was the likelier cause.",
        "replacement": "It said radium is a risk only if ingested, and speculated that her illness was more likely due to her wartime radiography.",
        "fact_ids": [
          "f108"
        ],
        "kind": "passage",
        "reason": "The source says the office speculated about the illness; the original wording left unclear what 'cause' referred to."
      }
    ],
    "skipped": [
      "passage scene 7 refused: missing or out-of-scene evidence",
      "package description refused: original text does not match",
      "package description refused: original text does not match"
    ],
    "factual_review_status": "concerns_reported",
    "changed_scenes": [
      1,
      8
    ],
    "review_notes": [
      {
        "area": "packaging",
        "scene": 7,
        "quote": "The radium came from her own one-gram supply.",
        "fact_ids": [
          "f77"
        ],
        "issue": "In the source, the radium supply is tied to the 1915 radium-emanation needles, not to the X-ray vans, so the packaging promise and the hook about vans from her own radium overstate the link."
      },
      {
        "area": "opening",
        "scene": 1,
        "quote": "A widow took her husband's post, then drove X-ray vans toward the war.",
        "fact_ids": [
          "f69",
          "f72"
        ],
        "issue": "Sources do not say she drove the vans, and 'took her husband's post' jumps over several years. The hook also does not match the first scene's drawer and test tubes."
      },
      {
        "area": "chronology",
        "scene": 1,
        "quote": "She carried test tubes of radioactive material in her pocket.",
        "fact_ids": [
          "f105"
        ],
        "issue": "The source does not date the pocket and drawer detail, and it appears in the opening scene before the 1891 scene."
      }
    ],
    "superseded_notes": [],
    "closing_review": {
      "skipped": [
        "passage scene 1 refused: missing or out-of-scene evidence"
      ],
      "flow_fixed": []
    },
    "factual_concerns": [
      {
        "scene": 7,
        "quote": "Battlefield surgeons could use them, and some amputations could be avoided when limbs could in fact be saved.",
        "fact_ids": [
          "f71"
        ],
        "issue": "Source gives this as her recognised need; the narration states it as established fact.",
        "status": "unresolved"
      },
      {
        "scene": 8,
        "quote": "Busy with the wartime work, she carried out very little scientific research.",
        "fact_ids": [
          "f79"
        ],
        "issue": "Minor; this is sourced but it is a detour from the closing thread.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": []
  },
  "warnings": [
    "Screenplay structure settled in code: scene 2 constraint -> choice",
    "Screenplay structure settled in code: one hook fact kept",
    "Screenplay structure settled in code: f107 dropped for the fact cap",
    "Screenplay structure settled in code: scene 8 facts restored to the chosen story",
    "Screenplay structure settled in code: intensity raised to the film's curve (5: 5->7)",
    "Screenplay: scene 2: no punch beat; the last beat lands",
    "Screenplay: scene 4: no punch beat; the last beat lands",
    "Screenplay: scene 5: no punch beat; the last beat lands",
    "Source part 3: part 3: dropped 1 fact(s) without a valid source_id",
    "Coverage: 4 fact(s) recovered from 20 sentence(s) that yielded none",
    "Writer re-asked scene 7: peak_line is not copied exactly from the narration",
    "Writer re-asked scene 6: 53 words against a target of 107: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Unresolved factual concern: Source gives this as her recognised need; the narration states it as established fact.",
    "Unresolved factual concern: Minor; this is sourced but it is a detour from the closing thread.",
    "Passage fixed in scene 1: 'She and Pierre did not know the harm that continued, unprotected work with these substances could do.' -> 'The harm that continued, unprotected work with these substances could do was not yet known.'",
    "Passage fixed in scene 8: 'As a radiologist in field hospitals, she was exposed to X-rays from unshielded equipment.' -> 'During the war she also served as a radiologist in field hospitals, where she was exposed to X-rays from unshielded equipment.'",
    "Passage fixed in scene 8: 'It said radium is a risk only if ingested, and speculated that her wartime radiography was the likelier cause.' -> 'It said radium is a risk only if ingested, and speculated that her illness was more likely due to her wartime radiography.'",
    "Outro has 50 words; preferred 28–44"
  ]
}
```

## After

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
