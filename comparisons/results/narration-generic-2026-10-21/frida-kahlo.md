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

Code: `0587f1236339bb8eeb471c0d734ff73a9398d54e`

Title: How Did Frida Kahlo Begin Painting from Bed?

Thumbnail text: MIRROR ABOVE THE BED

Packaging promise: {"audience_promise": "How a young woman trapped in a hospital bed with a mirror and a borrowed easel became an artist, and whether the world would see her as one.", "central_question": "", "fact_ids": ["f16", "f15", "f80", "f31", "f38"], "opening_approach": "Open on the easel built for lying down, with the mirror above it and her face in it. Cut back to the bus crash that put her there.", "title_direction": "The Mirror Above the Bed", "thumbnail_direction": "A painter's view from a bed: a canvas on a tilted easel and a face reflected in the mirror above it."}

Words: 788; target: 1020; text calls: 8

Final review status: needs_attention

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 41647 | 1012 | 0.0934 |
| story_pick | claude-sonnet-5-5 | 2 | 61721 | 3962 | 0.1631 |
| writer | claude-sonnet-5-5 | 2 | 73338 | 3146 | 0.1781 |
| metadata | gpt-6-luna | 1 | 16267 | 410 | 0.0018 |
| poster | gpt-6-luna | 1 | 15875 | 1548 | 0.0024 |
| screenplay | gpt-6-luna | 1 | 5709 | 5539 | 0.0033 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

Flat in bed, she hung a mirror above her easel and painted her own face.

### Name reveal

This is Frida Kahlo, and this is how she became a painter.

### Scene 1: The Mirror and the Easel

Picture the bed first. Three months after the accident, Frida Kahlo began to paint. She needed a way to do it lying down. Her mother provided a specially made easel, so she could paint in bed. Her father lent her some of his oil paints. Then she had a mirror placed above the easel, so that she could see herself. From where she lay, her own face became her subject. Painting became a way for her to explore questions of identity and existence. But first, what had put her in that bed?

### Scene 2: The Bus on September 17

Go back to 17 September 1925. Frida and her boyfriend, Gómez Arias, were on their way home from school. Then a streetcar crashed into the side of the wooden bus and dragged it a few feet. Gómez Arias suffered only minor injuries. Frida was impaled by an iron handrail that went through her pelvis. Her pelvic bone was fractured. The rail had punctured her abdomen and uterus. Her spine was broken in three places. Her right leg was broken in eleven places, and her right foot was crushed and dislocated. Her collarbone was broken, and her shoulder was dislocated. That was the body that lay down to paint.

### Scene 3: Wife of the Great Artist

Years later, she married the painter Diego Rivera. They had met when she was a student. She was 22 when they married, and he was 42. Her work first appeared in an exhibition when Frieda and Diego Rivera was shown in a San Francisco show of women artists. Yet she still presented herself publicly as simply his spouse, not as an artist, even as she took part in an exhibition for the first time. The painting is attributed with these words: "Here you see us, me Frieda Kahlo, with my dearest husband Diego Rivera." The biographer Hayden Herrera reads it as Kahlo depicting herself as the wife of the great artist. So how would she speak of herself next?

### Scene 4: Detroit

In April 1932 they went to Detroit, where Rivera had murals to paint. By then she was bolder with the press. Journalists were impressed by her English. On arriving, she said she was the greater artist of the two. Her words: "Of course he does well for a little boy, but it is I who am the big artist." Her health was another matter. In Detroit she had numerous problems tied to a failed pregnancy. Still, she experimented with etching and frescos, and her paintings began to show a stronger narrative style.

### Scene 5: Betrayal and Work

Back in Mexico City in 1934, Kahlo made no new paintings. The next year she made only two, because of health complications. Then came a harder blow. Rivera had been unfaithful before, but now he began an affair with her younger sister, Cristina. It deeply hurt Kahlo. In early 1935 she discovered it. She moved into an apartment in central Mexico City and considered divorcing him. Later that year she was reconciled with Rivera and Cristina, and moved back to San Ángel. Then, in 1937 and 1938, after a divorce and a reconciliation with Rivera, her career became extremely productive.

### Scene 6: A Ribbon Around a Bomb

In early 1938, the National Autonomous University of Mexico exhibited some of her paintings. She was still unsure about her work. That summer came her first significant sale. The film star and art collector Edward G. Robinson bought four paintings at two hundred dollars each. Then, in April 1938, the French Surrealist André Breton visited Rivera. Surrealism was an art movement known for dreamlike images. Breton was impressed by Kahlo. He immediately claimed her as a surrealist. He called her work "a ribbon around a bomb". Years later, Time magazine quoted her answer: "They thought I was a Surrealist, but I wasn't. I never painted dreams. I painted my own reality."

### Scene 7: The Solo Show

After leaving the hospital, Kahlo was mostly confined to La Casa Azul, her home. She got around with a wheelchair and crutches. In April 1953, the photographer Lola Alvarez Bravo understood that Kahlo did not have long to live. So she staged Kahlo's first solo exhibition in Mexico, at the Galería Arte Contemporaneo. Four months later, in August, gangrene led to the amputation of Kahlo's right leg at the knee. Time magazine quoted her words that April: "I am not sick. I am broken. But I am happy to be alive as long as I can paint."

### Closing

The easel made for a bed became the start of a body of work. In her own words, it was her reality, and she kept painting it. What would you keep making if your circumstances forced you to change how you work?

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
        "sentence": "Yet she still presented herself publicly as simply his spouse, not as an artist.",
        "replacement": "Yet she still presented herself publicly as simply his spouse, not as an artist, even as she took part in an exhibition for the first time.",
        "fact_ids": [
          "f21"
        ],
        "kind": "passage",
        "reason": "Joins the exhibition and her self-presentation as the source states them together."
      }
    ],
    "skipped": [],
    "factual_review_status": "concerns_reported",
    "review_status": "needs_attention",
    "packaging_fixed": [
      {
        "field": "description",
        "before": "Years later, while still publicly regarded as Diego Rivera’s spouse, she showed her work and began to assert herself as an artist.",
        "after": "Years later, while still presenting herself publicly as Diego Rivera’s spouse, she exhibited her work for the first time, and in 1932 told reporters she was the greater artist.",
        "fact_ids": [
          "f21",
          "f79",
          "f80"
        ]
      }
    ],
    "changed_scenes": [
      3
    ],
    "review_notes": [
      {
        "area": "chronology",
        "scene": 6,
        "quote": "Years later, Time magazine quoted her answer: \"They thought I was a Surrealist, but I wasn't.",
        "fact_ids": [
          "f160"
        ],
        "issue": "The quote is from 1953, so 'Years later' is acceptable. Scene 7 then returns to April 1953, so the 1953 Time quote appears twice for different quotes."
      },
      {
        "area": "packaging",
        "scene": 1,
        "quote": "Three months after the accident, Frida Kahlo began to paint.",
        "fact_ids": [
          "f13"
        ],
        "issue": "The source says she was confined to bed for three months and began to paint, not that she began exactly three months after the accident."
      },
      {
        "area": "progression",
        "scene": 7,
        "quote": "After leaving the hospital, Kahlo was mostly confined to La Casa Azul, her home.",
        "fact_ids": [
          "f96"
        ],
        "issue": "The hospital stay was in 1950 but is not stated, and the scene says she was gravely ill; the closing consequence omits the August 1953 amputation's relevance."
      }
    ],
    "superseded_notes": [],
    "factual_concerns": [
      {
        "scene": 4,
        "quote": "Journalists were impressed by her English.",
        "fact_ids": [
          "f79"
        ],
        "issue": "The source says her fluency in English impressed journalists; the narration is acceptable but merges with an 'On arriving' claim that is unsourced as to timing precision.",
        "status": "unresolved"
      },
      {
        "scene": 3,
        "quote": "So she staged Kahlo's first solo exhibition in Mexico, at the Galería Arte Contemporaneo.",
        "fact_ids": [
          "f38"
        ],
        "issue": "This sentence is in scene 7, not scene 3; the 'So' causal link follows the source ('thus') but the claim that she understood Kahlo had little time is Bravo's perception, not established fact.",
        "status": "unresolved"
      },
      {
        "scene": 4,
        "quote": "Still, she experimented with etching and frescos, and her paintings began to show a stronger narrative style.",
        "fact_ids": [
          "f24"
        ],
        "issue": "'Still' implies she experimented despite health problems, but the source gives no such link.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": [],
    "pending_corrections": []
  },
  "warnings": [
    "scene 2: connective 'because' is not but/therefore",
    "scene 3: connective 'later' is not but/therefore",
    "scene 4: connective 'in detroit' is not but/therefore",
    "scene 5: connective 'after returning' is not but/therefore",
    "scene 6: connective 'then' is not but/therefore",
    "scene 7: connective 'years later' is not but/therefore",
    "Screenplay structure settled in code: one hook fact kept",
    "Source part 2: The source sentence describing Kahlo's injuries (s91) is not included in SOURCE; therefore those specific injuries are not extracted.",
    "Coverage: 3 fact(s) recovered from 7 sentence(s) that yielded none",
    "Scene 6: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Scene 7: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Writer re-asked scene 6: peak_line has 21 words; it must be 5 to 14; 108 words against a target of 160: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 1: 74 words against a target of 111: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 2: 92 words against a target of 124: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 5: 86 words against a target of 136: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 7: 88 words against a target of 124: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Unresolved factual concern: The source says her fluency in English impressed journalists; the narration is acceptable but merges with an 'On arriving' claim that is unsourced as to timing precision.",
    "Unresolved factual concern: This sentence is in scene 7, not scene 3; the 'So' causal link follows the source ('thus') but the claim that she understood Kahlo had little time is Bravo's perception, not established fact.",
    "Unresolved factual concern: 'Still' implies she experimented despite health problems, but the source gives no such link.",
    "Passage fixed in scene 3: 'Yet she still presented herself publicly as simply his spouse, not as an artist.' -> 'Yet she still presented herself publicly as simply his spouse, not as an artist, even as she took part in an exhibition for the first time.'"
  ]
}
```
