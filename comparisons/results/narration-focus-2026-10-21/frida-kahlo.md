# Narration comparison: Frida Kahlo

Same source, evidence ledger and target word budget; independently generated outlines. One sample per revision. Model variation remains. This does not measure viewer engagement.

Evidence SHA-256: `9b6ab7627b89c2ebfc93a711aeb4f843fb3657399161e725c0249acc09f7475b`

Check the opening against its title, the cause/action/consequence of each turn, flashback departures and returns, paragraph repetition, ending focus, and attribution and tone where controversy appears. Review notes are model observations, not a quality score or proof of correctness.

## Before

Code: `44477190d86b7db8b3d30975e532c73a1bdaaeeb`

Title: How Did Frida Kahlo Turn a Bedside Mirror Into a Studio?

Thumbnail text: THE MIRROR ABOVE THE BED

Packaging promise: {"audience_promise": "How a bus accident left a bedridden teenager with a mirror and an easel, and how she turned that into painting she refused to give up.", "central_question": "Can a woman broken by pain and heartbreak keep painting her own reality until the world sees her as an artist?", "fact_ids": ["f12", "f13", "f15", "f16", "f161"], "opening_approach": "Open on a girl in a bed, a mirror fixed above a specially made easel, then return to the bus in 1925.", "title_direction": "The Mirror Above the Bed: Frida Kahlo", "thumbnail_direction": "A face seen in a mirror above a bed-easel, with a paintbrush in hand."}

Words: 774; target: 1020; text calls: 8

Final review status: not recorded in this revision

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 39023 | 1202 | 0.0901 |
| story_pick | claude-sonnet-5-5 | 2 | 59816 | 2765 | 0.1473 |
| writer | claude-sonnet-5-5 | 2 | 71630 | 2856 | 0.1718 |
| metadata | gpt-6-luna | 1 | 15358 | 283 | 0.0017 |
| poster | gpt-6-luna | 1 | 14972 | 1371 | 0.0022 |
| screenplay | gpt-6-luna | 1 | 5113 | 4786 | 0.0029 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

A crash put a girl in bed, so she hung a mirror above her easel.

### Name reveal

This is Frida Kahlo, and that mirror started her life as a painter.

### Scene 1: The Bus Crash

Go back to 17 September 1925. Frida and her boyfriend, Gómez Arias, are on their way home from school. They board one bus. Then they get off to look for an umbrella she has left behind. They board another bus. The crash comes after that. An iron handrail goes through her pelvis. Gómez Arias suffers only minor injuries. Her spine is broken in three places. Her right leg is broken in eleven. Her right foot is crushed and dislocated. Her collarbone is broken, her shoulder dislocated. She is eighteen, and she cannot leave her bed.

### Scene 2: Painting in Bed

The crash left her in lifelong pain. But she did not stay still in it. Confined to bed for three months, Frida began to paint. Her mother provided a specially made easel, one that let her paint lying down. Her father lent her some of his oil paints. Then she had a mirror placed above the easel, so that she could see herself. A bed, an easel, a mirror. That was the whole studio. The face she looked up at was the one she painted.

### Scene 3: Rivera's Wife, Painter

Years later she married the painter Diego Rivera. She was twenty-two when they married. He was forty-two. In San Francisco she painted a double portrait of the two of them from their wedding photograph. She also painted the horticulturist Luther Burbank as part hybrid, human and plant. At the time, she still presented herself publicly as simply Rivera's spouse rather than as an artist. Yet that double portrait hung in an exhibition at the Palace of the Legion of Honor, her first. And she spoke of herself differently. "Of course he does well for a little boy, but it is I who am the big artist."

### Scene 4: Detroit and Betrayal

The years after the wedding brought new strain. On moving to Detroit with Rivera, she suffered numerous health problems related to a failed pregnancy. Then came a harder blow. Rivera had been unfaithful to her before. Now he began an affair with her younger sister, Cristina. It deeply hurt Frida. She found out in early 1935. She moved to an apartment in central Mexico City and considered divorcing him. She did not simply endure it. She left. Later that year, she was reconciled with Rivera and Cristina, and moved back to San Ángel.

### Scene 5: Seen at Last

Then the work poured out. In 1937 and 1938 she painted more than in all her eight previous years of marriage. My Nurse and I. What the Water Gave Me. In the summer of 1938 came her first significant sale, to the film star and collector Edward G. Robinson. Then André Breton, the French Surrealist, was impressed. He claimed her as a surrealist, and called her work "a ribbon around a bomb." She would say otherwise. "They thought I was a Surrealist, but I wasn't. I never painted dreams. I painted my own reality."

### Scene 6: The Last Exhibition

After a hospital stay, she was mostly confined to La Casa Azul, her home. She got around with a wheelchair and crutches. Her world had narrowed to a house. Yet she still painted, and the painting changed. Her brushstrokes, once delicate and careful, grew hastier. Her colors turned more brash. The style became more intense and feverish. She wrote that she must struggle with all her strength so the little her health allowed her to do would also benefit the Revolution, the only real reason to live. The photographer Lola Alvarez Bravo understood that Frida did not have long to live. So she staged Frida's first solo exhibition in Mexico, at the Galería Arte Contemporaneo, in April 1953. Lola Alvarez Bravo staged it because time was short.

### Scene 7: Leg, Diary, Farewell

Around then, Time magazine quoted her. "I am not sick. I am broken. But I am happy to be alive as long as I can paint." In August 1953, gangrene led to the amputation of her right leg at the knee. It was amputated. Then Rivera began yet another affair. She attempted suicide by overdose. In her diary she wrote about the amputation, and then she wrote this. "But never in my life have I suffered more." Those words stand as she wrote them. In July 1954, she wrote the last words in her diary. "I hope the exit is joyful and I hope never to return."

### Closing

From a bed, with a borrowed easel and a mirror, she painted her own reality and made the world look. The pain never left her, and the cost stayed unresolved. What would you keep making if pain limited you?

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
        "scene": 3,
        "sentence": "She still presented herself publicly as simply Rivera's wife.",
        "replacement": "At the time, she still presented herself publicly as simply Rivera's spouse rather than as an artist.",
        "fact_ids": [
          "f21"
        ],
        "kind": "passage",
        "reason": "Keeps the sourced qualification and ties it to the first exhibition."
      },
      {
        "scene": 6,
        "sentence": "Then a photographer, Lola Alvarez Bravo, understood that Frida did not have long to live.",
        "replacement": "The photographer Lola Alvarez Bravo understood that Frida did not have long to live.",
        "fact_ids": [
          "f38"
        ],
        "kind": "passage",
        "reason": "Removes an unverified 'then' between the confinement and the exhibition."
      },
      {
        "scene": 7,
        "sentence": "Four months later, in August 1953, gangrene took her right leg at the knee.",
        "replacement": "In August 1953, gangrene led to the amputation of her right leg at the knee.",
        "fact_ids": [
          "f99"
        ],
        "kind": "passage",
        "reason": "The 'four months later' interval is not supported; Time quote is dated 27 April 1953."
      }
    ],
    "skipped": [
      "passage scene 7 refused: replacement repeats neighbouring narration",
      "package description refused: original text does not match"
    ],
    "factual_review_status": "concerns_reported",
    "packaging_fixed": [
      {
        "field": "thumbnail",
        "before": "HER FACE HER SUBJECT",
        "after": "THE MIRROR ABOVE THE BED",
        "fact_ids": [
          "f16"
        ]
      }
    ],
    "changed_scenes": [
      3,
      6,
      7
    ],
    "review_notes": [
      {
        "area": "chronology",
        "scene": 3,
        "quote": "Years later she married the painter Diego Rivera.",
        "fact_ids": [
          "f136"
        ],
        "issue": "The wedding in 1929 was four years after the 1925 accident; the 'years later' interval is vague but acceptable. Scene 3 also places the Detroit quote before the exhibition, but the quote dates to Detroit, 1932."
      }
    ],
    "superseded_notes": [],
    "closing": {
      "from": "What would you keep making if your body set the limits?",
      "to": "What would you keep making if pain limited you?"
    },
    "closing_review": {
      "skipped": [
        "passage scene 1 refused: missing or out-of-scene evidence"
      ],
      "flow_fixed": []
    },
    "factual_concerns": [
      {
        "scene": 6,
        "quote": "Lola Alvarez Bravo staged it because time was short.",
        "fact_ids": [
          "f38"
        ],
        "issue": "Repeats the previous sentence's claim.",
        "status": "unresolved"
      },
      {
        "scene": 6,
        "quote": "Her world had narrowed to a house.",
        "fact_ids": [
          "f96"
        ],
        "issue": "Embellishment of 'mostly confined'.",
        "status": "unresolved"
      },
      {
        "scene": 7,
        "quote": "Those words stand as she wrote them.",
        "fact_ids": [
          "f105"
        ],
        "issue": "Empty aside; also the diary quote omits that it was written in February 1954.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": []
  },
  "warnings": [
    "Screenplay structure settled in code: scene 6 consequence -> recognition",
    "Screenplay structure settled in code: one hook fact kept",
    "Screenplay structure settled in code: intensity raised to the film's curve (5: 7->8)",
    "Source part 2: The source sentence describing Kahlo's injuries (s91) is not included in SOURCE; therefore those specific injuries are not extracted.",
    "Coverage: 3 fact(s) recovered from 7 sentence(s) that yielded none",
    "Scene 7: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Writer re-asked scene 2: 62 words against a target of 115: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 4: 70 words against a target of 115: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 6: 86 words against a target of 160: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 7: 87 words against a target of 154: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Unresolved factual concern: Repeats the previous sentence's claim.",
    "Unresolved factual concern: Embellishment of 'mostly confined'.",
    "Unresolved factual concern: Empty aside; also the diary quote omits that it was written in February 1954.",
    "Passage fixed in scene 3: \"She still presented herself publicly as simply Rivera's wife.\" -> \"At the time, she still presented herself publicly as simply Rivera's spouse rather than as an artist.\"",
    "Passage fixed in scene 6: 'Then a photographer, Lola Alvarez Bravo, understood that Frida did not have long to live.' -> 'The photographer Lola Alvarez Bravo understood that Frida did not have long to live.'",
    "Passage fixed in scene 7: 'Four months later, in August 1953, gangrene took her right leg at the knee.' -> 'In August 1953, gangrene led to the amputation of her right leg at the knee.'"
  ]
}
```

## After

Code: `56cb532b6c3444ec9f7968914811d4d6b4c3dbfa`

Title: Frida Kahlo: The Mirror Above Her Bed

Thumbnail text: PAINTING FROM BED MIRROR ABOVE

Packaging promise: {"audience_promise": "How a bus accident, a bed, an easel and a mirror started Frida Kahlo's painting, and how she became an artist others recognised.", "central_question": "Will the girl who began painting in bed after a bus accident be seen as an artist in her own right?", "fact_ids": ["f12", "f13", "f15", "f16", "f31", "f38"], "opening_approach": "Open on a young woman in a plaster-bound bed in 1925, with a mirror fixed above a specially made easel, then show the first brushstroke.", "title_direction": "The Mirror Above the Bed", "thumbnail_direction": "A painter's view from bed: an easel and a mirror reflecting a young woman's face."}

Words: 681; target: 1020; text calls: 8

Final review status: needs_attention

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 37015 | 1343 | 0.0875 |
| story_pick | claude-sonnet-5-5 | 2 | 61052 | 3745 | 0.1596 |
| writer | claude-sonnet-5-5 | 2 | 67349 | 2762 | 0.1623 |
| metadata | gpt-6-luna | 1 | 13629 | 269 | 0.0015 |
| poster | gpt-6-luna | 1 | 13293 | 1572 | 0.0021 |
| screenplay | gpt-6-luna | 1 | 5095 | 4159 | 0.0026 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

After a bus crash, she lay in bed with an easel and a mirror.

### Name reveal

This is Frida Kahlo, and this is how her painting began.

### Scene 1: The Bus Accident

On 17 September 1925, Frida Kahlo and her boyfriend, Gómez Arias, were on their way home from school. An ordinary trip. Then the bus crash. Gómez Arias suffered only minor injuries. Frida was impaled by an iron handrail that went through her pelvis. She was eighteen. The accident left her in lifelong pain. And it took her out of her days entirely. She was confined to bed for three months. Lying there, she began to paint.

### Scene 2: Easel and Mirror

Painting in bed was a practical problem. Her mother solved part of it. She provided a specially made easel, built so that Frida could work lying down. Her father lent her some of his oil paints. Then Frida added one thing more. She had a mirror placed above the easel, so that she could see herself. From the bed, her own face was now in view. Painting became a way for her to explore questions of identity and existence. Later she explained why she kept returning to herself. She said: "I paint self-portraits because I am so often alone, because I am the person I know best."

### Scene 3: Wife of the Muralist

Years later, in 1930, she moved to San Francisco with her husband, the muralist Diego Rivera. In San Francisco she painted portraits of new acquaintances. One was a double portrait based on her wedding photograph. Another showed the horticulturist Luther Burbank as a hybrid of human and plant. She also drew on Mexican folk art, with its fantasy, naivety and fascination with violence and death. Her double portrait was included in an exhibition, her first. Yet she still presented herself publicly as simply Rivera's spouse, not as an artist. By the time they reached Detroit, she had grown bolder with the press. Journalists were impressed by her English. And on arrival she said she was the greater artist of the two of them.

### Scene 4: Detroit and Silence

In Detroit, things were harder. After moving there with Rivera, Frida had numerous health problems, related to a failed pregnancy. Still, she experimented. She tried etching and frescos, and her paintings began to show a stronger narrative style. But when she returned to Mexico City, her work almost stopped. When she returned to Mexico City in 1934, she made no new paintings. In the following year, she made only two. Health complications had nearly stopped her work.

### Scene 5: The Productive Years

Then the silence broke. In 1937 and 1938, her career was extremely productive. It followed her divorce from Rivera, and then their reconciliation. She painted more than she had done in all her eight previous years of marriage, one account says. My Nurse and I. Memory, the Heart. Four Inhabitants of Mexico. What the Water Gave Me. In the summer of 1938, she made her first significant sale, to the film star and art collector Edward G. Robinson. He bought four paintings. Another admirer was more striking still. The French Surrealist André Breton visited that April. He was impressed by Kahlo. He immediately claimed her as a surrealist, and described her work as "a ribbon around a bomb".

### Scene 6: Painting While Broken

Even as Kahlo gained recognition in Mexico, her health was declining rapidly. An attempted surgery to support her spine failed. After she was discharged, she was mostly confined to La Casa Azul, using a wheelchair and crutches to get around. Photographer Lola Alvarez Bravo understood that Kahlo did not have long to live. So in April 1953, she staged Kahlo's first solo exhibition in Mexico, at the Galería Arte Contemporaneo. Kahlo was given her own show at last. Time quoted her that month. She said: "I am not sick. I am broken. But I am happy to be alive as long as I can paint."

### Closing

From a bed, with an easel her mother provided and a mirror above it, Frida Kahlo began to paint. In 1953 she said she was happy to be alive as long as she could paint. What would you change about your surroundings to keep making the things you care about?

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
        "scene": 3,
        "sentence": "Years later, she was married to the muralist Diego Rivera.",
        "replacement": "Years later, in 1930, she moved to San Francisco with her husband, the muralist Diego Rivera.",
        "fact_ids": [
          "f20"
        ],
        "kind": "passage",
        "reason": "Scene 3 opens with a vague time jump; the source places the portraits in San Francisco. The year and move are sourced from the fact context (s18, s20, s21), and the wording is kept within f20."
      },
      {
        "scene": 3,
        "sentence": "Her double portrait was then included in an exhibition, her first.",
        "replacement": "Her double portrait was included in an exhibition, her first.",
        "fact_ids": [
          "f21"
        ],
        "kind": "passage",
        "reason": "The source gives no order between the exhibition and the other portraits or folk art, so 'then' is removed."
      },
      {
        "scene": 3,
        "sentence": "By Detroit, though, she had grown bolder with the press.",
        "replacement": "By the time they reached Detroit, she had grown bolder with the press.",
        "fact_ids": [
          "f79"
        ],
        "kind": "passage",
        "reason": "Clarifies the chronology without adding new facts."
      },
      {
        "scene": 4,
        "sentence": "Then came Detroit.",
        "replacement": "In Detroit, things were harder.",
        "fact_ids": [
          "f22"
        ],
        "kind": "passage",
        "reason": "Scene 3 already ends in Detroit, so 'Then came Detroit' repeats the setting and implies a new sequence."
      },
      {
        "scene": 4,
        "sentence": "But the experiments did not last through her illness.",
        "replacement": "But when she returned to Mexico City, her work almost stopped.",
        "fact_ids": [
          "f25"
        ],
        "kind": "passage",
        "reason": "The source says only that health complications limited her painting. 'Did not last through her illness' is an inference."
      }
    ],
    "skipped": [],
    "factual_review_status": "concerns_reported",
    "review_status": "needs_attention",
    "packaging_fixed": [
      {
        "field": "thumbnail",
        "before": "PAINTING FROM BED",
        "after": "PAINTING FROM BED\nMIRROR ABOVE",
        "fact_ids": [
          "f13",
          "f16"
        ]
      }
    ],
    "changed_scenes": [
      3,
      4
    ],
    "review_notes": [
      {
        "area": "chronology",
        "scene": 5,
        "quote": "The French Surrealist André Breton visited that April.",
        "fact_ids": [
          "f31"
        ],
        "issue": "Breton's April 1938 visit comes before the summer 1938 Robinson sale, so the scene order does not follow event order."
      },
      {
        "area": "chronology",
        "scene": 6,
        "quote": "Even as Kahlo gained recognition in Mexico, her health was declining rapidly.",
        "fact_ids": [
          "f32",
          "f96"
        ],
        "issue": "The failed spinal surgery is sourced to 1950 elsewhere, so the 1938 recognition and the later decline are not the same period."
      },
      {
        "area": "chronology",
        "scene": 3,
        "quote": "She also drew on Mexican folk art, with its fantasy, naivety and fascination with violence and death.",
        "fact_ids": [
          "f42"
        ],
        "issue": "The source places the folk-art influence 'towards the end of the decade' (the 1920s), not in San Francisco, so its placement here is imprecise."
      }
    ],
    "superseded_notes": [],
    "closing": {
      "from": "What would you change about your surroundings to keep making the things you care about?",
      "to": "What would you change about your surroundings to keep making the things you care about?"
    },
    "closing_review": {
      "skipped": [],
      "flow_fixed": [
        {
          "scene": 1,
          "sentence": "From a bed, with an easel her mother provided and a mirror above it, Frida Kahlo made painting her own, and it kept going through her pain.",
          "replacement": "From a bed, with an easel her mother provided and a mirror above it, Frida Kahlo began to paint. In 1953 she said she was happy to be alive as long as she could paint.",
          "fact_ids": [
            "f15",
            "f16",
            "f161"
          ],
          "kind": "passage",
          "reason": "Anchors the closing in documented events and her own quoted words rather than a narrator summary."
        }
      ]
    },
    "factual_concerns": [
      {
        "scene": 6,
        "quote": "Kahlo was given her own show at last.",
        "fact_ids": [
          "f38"
        ],
        "issue": "'At last' adds an editorial inference not found in the source.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": [
      {
        "scene": 4,
        "quote": "But the experiments did not last through her illness.",
        "fact_ids": [
          "f24",
          "f25"
        ],
        "issue": "The source does not say the experiments ended because of illness; it says only that she made no new paintings in 1934 and two the next year due to health complications.",
        "status": "text_changed_recheck_needed"
      }
    ],
    "pending_corrections": []
  },
  "warnings": [
    "Screenplay structure settled in code: scene 4 constraint -> human_meaning",
    "Screenplay structure settled in code: scene 5 capability -> recognition",
    "Screenplay structure settled in code: one hook fact kept",
    "Source part 2: The source sentence describing Kahlo's injuries (s91) is not included in SOURCE; therefore those specific injuries are not extracted.",
    "Coverage: 3 fact(s) recovered from 7 sentence(s) that yielded none",
    "Scene 2: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Scene 5: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Scene 6: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Writer re-asked scene 6: peak_line is not copied exactly from the narration; 84 words against a target of 187: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 1: 69 words against a target of 132: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 2: 99 words against a target of 148: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 4: 58 words against a target of 116: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 5: 81 words against a target of 148: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Unresolved factual concern: 'At last' adds an editorial inference not found in the source.",
    "Passage fixed in scene 3: 'Years later, she was married to the muralist Diego Rivera.' -> 'Years later, in 1930, she moved to San Francisco with her husband, the muralist Diego Rivera.'",
    "Passage fixed in scene 3: 'Her double portrait was then included in an exhibition, her first.' -> 'Her double portrait was included in an exhibition, her first.'",
    "Passage fixed in scene 3: 'By Detroit, though, she had grown bolder with the press.' -> 'By the time they reached Detroit, she had grown bolder with the press.'",
    "Passage fixed in scene 4: 'Then came Detroit.' -> 'In Detroit, things were harder.'",
    "Passage fixed in scene 4: 'But the experiments did not last through her illness.' -> 'But when she returned to Mexico City, her work almost stopped.'",
    "Outro has 50 words; preferred 28–44"
  ]
}
```
