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

Code: `56cb532b6c3444ec9f7968914811d4d6b4c3dbfa`

Title: Marie Curie and the Shed Where Radium Was Found

Thumbnail text: THE LEAKY SHED BEHIND RADIUM

Packaging promise: {"audience_promise": "Watch how Marie Curie measured a mysterious ray in a leaky shed and pursued it until it led to a new element.", "central_question": "Can Marie Curie find out what is making the ore more active than pure uranium?", "fact_ids": ["f45", "f56", "f51", "f3"], "opening_approach": "Open on an electrometer in a poorly ventilated converted shed. A needle shows that the air around a mineral sample is conducting electricity, and pitchblende is stronger than the uranium in it.", "title_direction": "The Shed Where Radium Was Found", "thumbnail_direction": "Marie Curie at a bench in a dim shed with a faint glowing tube and an electrometer."}

Words: 655; target: 900; text calls: 7

Final review status: needs_attention

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 35615 | 1152 | 0.0828 |
| story_pick | claude-sonnet-5-5 | 1 | 30134 | 1612 | 0.0764 |
| writer | claude-sonnet-5-5 | 2 | 70596 | 2202 | 0.1632 |
| metadata | gpt-6-luna | 1 | 12140 | 279 | 0.0014 |
| poster | gpt-6-luna | 1 | 11856 | 1587 | 0.0020 |
| screenplay | gpt-6-luna | 1 | 4994 | 4065 | 0.0025 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

In a leaky former dissecting room, a needle kept swinging farther than it should.

### Name reveal

This is Marie Curie, and that needle began her search.

### Scene 1: A Student in Paris

Go back to late 1891. She leaves Poland for France. In Paris she stays briefly with her sister and brother-in-law, then rents a garret near the university in the Latin Quarter. She enrolls to study physics, chemistry and mathematics. By day she studies. In the evenings she tutors, and barely earns her keep. In 1893 she is awarded a degree in physics, and she begins work in an industrial laboratory belonging to Gabriel Lippmann. But a degree is not yet a place of her own to work.

### Scene 2: Meeting Pierre

She is looking for a larger laboratory space. Józef Wierusz-Kowalski, a Polish physicist, hears of it, and he introduces her to Pierre Curie. Pierre has no large laboratory. But he finds some space for her, and she begins work. Later she plans her marriage to Pierre, in July 1895. Offered a wedding dress, she answers, as Eve Curie Labouisse recorded: "please let it be practical and dark so that I can put it on afterwards to go to the laboratory."

### Scene 3: Uranium Rays

X-rays have just been discovered. Then Henri Becquerel finds that uranium salts give off rays too, rays that seem to arise from the uranium itself. Curie decides to look into them for a thesis. She uses a new technique, and a tool borrowed from home: her husband's electrometer, a device that measures electric charge. It shows her that uranium rays make the air around a sample conduct electricity. So she can measure the rays. Her first result is simple. The activity of uranium compounds depends only on how much uranium is in them. So will every uranium mineral obey?

### Scene 4: Pitchblende Is Stronger

She does not test uranium alone. Her systematic studies include two uranium minerals, pitchblende and torbernite, which is also called chalcolite. The rule from her first result says an ore should read no stronger than the uranium it holds. Then she checks the electrometer. Pitchblende is four times as active as uranium itself. Chalcolite is twice as active. Both minerals read stronger than the uranium in them. She had measured the rays by how well they made air conduct electricity, and the readings were plain. She hypothesizes that the radiation is not the outcome of some interaction of molecules. It must come from the atom itself. That hypothesis was an important step in disproving the assumption that atoms were indivisible.

### Scene 5: The Converted Shed

Where does she chase it? The Curies have no dedicated laboratory. Most of their research happens in a converted shed beside ESPCI, once a medical school dissecting room. It is poorly ventilated, and not even waterproof. ESPCI does not sponsor her work. Her money comes from metallurgical and mining companies, and from organisations and governments. She carries test tubes of radioactive material in her pocket, and keeps them in her desk drawer, unaware of what that exposure could do. She remarks on the faint light they give off in the dark. Nobody yet knew what radiation could do to a body. What would the shed give up?

### Scene 6: Polonium and Radium

What follows is a period of intense research into radioactivity. Curie and her husband, Pierre, determine that thorium is also radioactive. Then they discover two more radioactive elements, polonium and radium. The first element they discover, she names polonium, after her native country. In 1911, she wins the Nobel Prize in Chemistry. It is for the discovery of radium and polonium, by the isolation of radium and the study of the nature and compounds of this remarkable element. The prize citation names the isolation of radium. That is the answer to the odd readings in the shed.

### Closing

Her measurements of one odd reading led to the discovery of polonium and radium, and her hypothesis was an important step in disproving the belief that atoms were indivisible. Have you ever followed a surprising result to see where it led?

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
        "sentence": "Years later, in 1911, she wins the Nobel Prize in Chemistry.",
        "replacement": "In 1911, she wins the Nobel Prize in Chemistry.",
        "fact_ids": [
          "f3"
        ],
        "kind": "passage",
        "reason": "The interval 'years later' is not supported by the evidence for this scene; the source gives only the 1911 date."
      },
      {
        "scene": 6,
        "sentence": "The prize names the isolation of radium.",
        "replacement": "The prize citation names the isolation of radium.",
        "fact_ids": [
          "f3"
        ],
        "kind": "passage",
        "reason": "Clarifies that the quote comes from the prize citation, without adding claims."
      },
      {
        "scene": 5,
        "sentence": "She carries test tubes of radioactive material in her pocket, and keeps them in her desk drawer.",
        "replacement": "She carries test tubes of radioactive material in her pocket, and keeps them in her desk drawer, unaware of what that exposure could do.",
        "fact_ids": [
          "f105",
          "f52"
        ],
        "kind": "passage",
        "reason": "Keeps the documented conduct while stating the sourced unawareness of the risks, rather than leaving it as a loose aside."
      }
    ],
    "skipped": [
      "opening choice refused: Hook exceeds hard limit of 15 spoken words (16 words)"
    ],
    "factual_review_status": "concerns_reported",
    "review_status": "needs_attention",
    "packaging_fixed": [
      {
        "field": "title",
        "before": "Why Was Pitchblende More Active Than Uranium? — Marie Curie",
        "after": "Marie Curie and the Shed Where Radium Was Found",
        "fact_ids": [
          "f51",
          "f52",
          "f3"
        ]
      },
      {
        "field": "thumbnail",
        "before": "ORE OUTREADS URANIUM",
        "after": "THE LEAKY SHED\nBEHIND RADIUM",
        "fact_ids": [
          "f52",
          "f3"
        ]
      }
    ],
    "changed_scenes": [
      5,
      6
    ],
    "review_notes": [
      {
        "area": "chronology",
        "scene": 2,
        "quote": "Later she plans her marriage to Pierre, in July 1895.",
        "fact_ids": [
          "f154"
        ],
        "issue": "The wedding dress quote is dated to 1895, which is earlier than the scene 3 and scene 4 research; the order across scenes should be clear."
      },
      {
        "area": "opening",
        "scene": 5,
        "quote": "In a leaky former dissecting room, a needle kept swinging farther than it should.",
        "fact_ids": [
          "f51",
          "f52",
          "f56"
        ],
        "issue": "The hook fact set does not directly support the needle swinging in the shed; the shed and the electrometer measurements are not explicitly tied together in the sources."
      }
    ],
    "superseded_notes": [],
    "closing": {
      "from": "When did a result you didn't expect last change what you thought was possible?",
      "to": "Have you ever followed a surprising result to see where it led?"
    },
    "closing_review": {
      "skipped": [],
      "flow_fixed": [
        {
          "scene": 1,
          "sentence": "Careful measurement of one odd reading led Curie to new elements, and it helped overturn the belief that atoms could not be divided.",
          "replacement": "Her measurements of one odd reading led to the discovery of polonium and radium, and her hypothesis was an important step in disproving the belief that atoms were indivisible.",
          "fact_ids": [
            "f3",
            "f48"
          ],
          "kind": "passage",
          "reason": "Avoids an overstated causal claim ('helped overturn') and keeps to the documented 'important step'."
        }
      ]
    },
    "factual_concerns": [
      {
        "scene": 4,
        "quote": "She had measured the rays by how well they made air conduct electricity, and the readings were plain.",
        "fact_ids": [
          "f45",
          "f56"
        ],
        "issue": "'the readings were plain' is a narrator embellishment not found in the sources.",
        "status": "unresolved"
      },
      {
        "scene": 6,
        "quote": "That is the answer to the odd readings in the shed.",
        "fact_ids": [
          "f3",
          "f152"
        ],
        "issue": "The sources do not explicitly state that radium explained the pitchblende readings; this is a narrator inference.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": [],
    "pending_corrections": [
      "opening choice refused: Hook exceeds hard limit of 15 spoken words (16 words)"
    ]
  },
  "warnings": [
    "Screenplay structure settled in code: scene 3 capability -> human_meaning",
    "Screenplay structure settled in code: one hook fact kept",
    "Source part 3: part 3: dropped 1 fact(s) without a valid source_id",
    "Coverage: 4 fact(s) recovered from 20 sentence(s) that yielded none",
    "Writer re-asked scene 4: peak_line is not copied exactly from the narration; 84 words against a target of 164: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 6: 60 words against a target of 128: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Payoff scene has no usable peak line; the film keeps its plain payoff",
    "Unapplied final-review correction: opening choice refused: Hook exceeds hard limit of 15 spoken words (16 words)",
    "Unresolved factual concern: 'the readings were plain' is a narrator embellishment not found in the sources.",
    "Unresolved factual concern: The sources do not explicitly state that radium explained the pitchblende readings; this is a narrator inference.",
    "Passage fixed in scene 6: 'Years later, in 1911, she wins the Nobel Prize in Chemistry.' -> 'In 1911, she wins the Nobel Prize in Chemistry.'",
    "Passage fixed in scene 6: 'The prize names the isolation of radium.' -> 'The prize citation names the isolation of radium.'",
    "Passage fixed in scene 5: 'She carries test tubes of radioactive material in her pocket, and keeps them in her desk drawer.' -> 'She carries test tubes of radioactive material in her pocket, and keeps them in her desk drawer, unaware of what that exposure could do.'"
  ]
}
```
