# Narration comparison: Bert Trautmann

Same source, evidence ledger and target word budget; independently generated outlines. One sample per revision. Model variation remains. This does not measure viewer engagement.

Evidence SHA-256: `90efece8ad30c5ad7fa7ee0c204e94fa59e2ad05afbe9fba8d32b3d7502f3356`

Check the opening against its title, the cause/action/consequence of each turn, flashback departures and returns, paragraph repetition, ending focus, and attribution and tone where controversy appears. Review notes are model observations, not a quality score or proof of correctness.

## Before

Code: `44477190d86b7db8b3d30975e532c73a1bdaaeeb`

Title: Bert Trautmann: The Broken Neck He Played Through at Wembley

Thumbnail text: HE STAYED IN GOAL

Packaging promise: {"audience_promise": "How a former German paratrooper, met with protests in England, won over crowds and then played the closing minutes of an FA Cup final with a broken neck.", "central_question": "Can a German former paratrooper, met with protests in England, earn his place in the crowd's eyes?", "fact_ids": ["f11", "f58", "f66", "f89", "f175", "f98", "f138", "f139"], "opening_approach": "Cold open on Wembley in 1956: Trautmann dazed after the collision, refusing to leave his goal. Then go back to explain how he came to be there.", "title_direction": "The Man Who Played On With a Broken Neck", "thumbnail_direction": "Trautmann in goal at Wembley, head tilted, hand at his neck, with a crowd behind him."}

Words: 777; target: 960; text calls: 8

Final review status: not recorded in this revision

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 44767 | 1280 | 0.1023 |
| story_pick | claude-sonnet-5-5 | 2 | 62422 | 3235 | 0.1572 |
| writer | claude-sonnet-5-5 | 2 | 75022 | 3291 | 0.1830 |
| metadata | gpt-6-luna | 1 | 18395 | 294 | 0.0020 |
| poster | gpt-6-luna | 1 | 17985 | 1533 | 0.0026 |
| screenplay | gpt-6-luna | 1 | 5226 | 4929 | 0.0030 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

Knocked out in a cup final, a goalkeeper refused to leave his goal.

### Name reveal

This is Bert Trautmann, once a German paratrooper, now City's goalkeeper at Wembley.

### Scene 1: Wembley, 1956

Wembley, the 1956 FA Cup final. Manchester City against Birmingham City. Birmingham attacked hard in those last minutes. In the seventy-fifth minute, Trautmann dived at an incoming ball. Birmingham's Peter Murphy came in, and his right knee struck Trautmann's neck. Trautmann was knocked unconscious. The referee stopped play at once. Captain Roy Paul was certain he could not finish the match. He wanted Roy Little in goal instead. Trautmann was dazed and unsteady on his feet. He insisted on keeping his goal. The game was still on, and he was still standing in front of it.

### Scene 2: A Soldier Taken Prisoner

To see how he got there, go back to the war. Trautmann was first sent to occupied Poland, then fought on the Eastern Front for three years. He earned five medals, including an Iron Cross. In 1945 he was captured by two Allied soldiers and fled, fearing he was about to be executed. He jumped a fence and landed at a British soldier's feet. The soldier said, "Hello Fritz, fancy a cup of tea?" The authorities classed him as a category C prisoner, meaning they regarded him as a Nazi. Soon he was downgraded to B, non-Nazi. He worked on local farms, then stayed at a camp in Lancashire until 1948. What would he do when it closed?

### Scene 3: Staying in England

He had played outfield in the camp matches. Then, against Haydock Park, he was injured playing centre-half. He swapped places with the goalkeeper, Günther Lühr. From that day he was a goalkeeper. When the camp was about to close, he was offered repatriation. He declined and stayed in England, working on a farm, then on bomb disposal. In the 1948 to 49 season his reputation grew, and so did the crowds. A record nine thousand came to the Mahon Cup final. A professional club was about to notice.

### Scene 4: Protests at Maine Road

On 7 October 1949, Manchester City signed him as an amateur. He turned professional soon after. The club had signed a former Axis paratrooper, and protests followed. Twenty thousand people attended a demonstration. Inside, captain Eric Westwood, a Normandy veteran, privately doubted the signing. Publicly he announced, "There's no war in this dressing room." Before Trautmann's first home game, Manchester's community rabbi, Alexander Altmann, wrote an open letter to the Manchester Evening Chronicle. He asked City fans and the Jewish community to treat Trautmann with respect. How would the crowd answer?

### Scene 5: Fulham and the Ovation

Away from home, the abuse went on. It hurt his concentration in some early games. In December 1949 he conceded seven goals at Derby County. At Fulham, the Luftwaffe's damage to the city made him a target of hatred. The crowd yelled "Kraut" and "Nazi". City were struggling and expected a heavy defeat. A string of saves from Trautmann kept it to 1–0. At the final whistle, he received a standing ovation. Both sets of players applauded him off the pitch.

### Scene 6: Playing On

He played out the remaining minutes in great pain. City's defenders did what they could. Whenever the ball came near, they cleared it well upfield, or into the stand. Trautmann later admitted he spent the last part of the match in a kind of fog. City won. As the players left the field, the crowd sang "For he's a jolly good fellow" in tribute to his bravery. Then came the royal box. Prince Philip gave him his winner's medal, and remarked on how crooked his neck looked. It still hurt. Three days later, he got a second opinion at Manchester Royal Infirmary. An X-ray revealed he had dislocated five vertebrae, the second of which was cracked in two. The third vertebra had wedged against the second. That stopped further damage which could have cost him his life.

### Scene 7: The Cost and the Question

His convalescence took several months and kept him out of a large part of the next season. Then came something worse. A few months after the final, his firstborn son, John, was killed in a car accident. He was five years old. Nothing in the facts joins that loss to the match. It simply happened in the same year. Decades later, in 2004, Trautmann was appointed an honorary OBE for his work in Anglo-German relations. He received it at the British Embassy in Berlin. The next night, at a concert, he met the Queen. She said, "Ah, Herr Trautmann. Have you still got that pain in your neck?"

### Closing

At Wembley, the crowd sang in tribute to his bravery. Decades later, the Queen asked whether he still had that pain in his neck. What would you have done in his place?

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
        "scene": 7,
        "sentence": "The neck cost him months. His convalescence kept him out of a large part of the next season.",
        "replacement": "His convalescence took several months and kept him out of a large part of the next season.",
        "fact_ids": [
          "f100"
        ],
        "kind": "passage",
        "reason": "Removes the repeated claim that the injury cost him months."
      },
      {
        "scene": 2,
        "sentence": "Trautmann was sent to occupied Poland, then fought on the Eastern Front for three years.",
        "replacement": "Trautmann was first sent to occupied Poland, then fought on the Eastern Front for three years.",
        "fact_ids": [
          "f4"
        ],
        "kind": "passage",
        "reason": "Matches the source order of events."
      },
      {
        "scene": 2,
        "sentence": "In 1945 he was captured, and escaped, and jumped a fence, and landed at a British soldier's feet.",
        "replacement": "In 1945 he was captured by two Allied soldiers and fled, fearing he was about to be executed. He jumped a fence and landed at a British soldier's feet.",
        "fact_ids": [
          "f37"
        ],
        "kind": "passage",
        "reason": "Gives the sourced circumstances of the escape and replaces the garbled sentence."
      }
    ],
    "skipped": [
      "package thumbnail refused: thumbnail must have two legible lines",
      "package description refused: original text does not match",
      "package description refused: original text does not match"
    ],
    "factual_review_status": "concerns_reported",
    "changed_scenes": [
      2,
      7
    ],
    "review_notes": [
      {
        "area": "chronology",
        "scene": 7,
        "quote": "A few months after the final, his firstborn son, John, was killed in a car accident.",
        "fact_ids": [
          "f145"
        ],
        "issue": "The narration keeps the 'a few months' interval from the source. The scene order places the loss after the convalescence line, though the sources do not fix their relative order."
      }
    ],
    "superseded_notes": [
      {
        "area": "packaging",
        "scene": 4,
        "quote": "won over crowds",
        "fact_ids": [
          "f11",
          "f66"
        ],
        "issue": "The description says his performances 'gradually won over crowds'. The Fulham ovation is documented, but 'won over crowds' is broader than that evidence."
      }
    ],
    "closing": {
      "from": "When you commit to something, who pays for staying with it, and how long?",
      "to": "What would you have done in his place?"
    },
    "closing_review": {
      "skipped": [],
      "flow_fixed": [
        {
          "scene": 1,
          "sentence": "A crowd that came to jeer a former enemy ended up singing for him. The injury he carried out of Wembley stayed with him, remembered even by a queen.",
          "replacement": "At Wembley, the crowd sang in tribute to his bravery. Decades later, the Queen asked whether he still had that pain in his neck.",
          "fact_ids": [
            "f178",
            "f139"
          ],
          "kind": "passage",
          "reason": "The original implies the Wembley crowd came to jeer him, which is unsupported. The fix keeps the documented tribute and the Queen's question."
        }
      ]
    },
    "factual_concerns": [
      {
        "scene": 5,
        "quote": "At Fulham, the Luftwaffe's damage to the city made him a target of hatred.",
        "fact_ids": [
          "f64"
        ],
        "issue": "The source gives this as context for the crowd's hostility. The line should not read as an explanation or justification for it.",
        "status": "unresolved"
      },
      {
        "scene": 2,
        "quote": "He earned five medals, including an Iron Cross.",
        "fact_ids": [
          "f4"
        ],
        "issue": "Minor. The source says the medals were for his actions on the Eastern Front and names an Iron Cross First Class.",
        "status": "unresolved"
      },
      {
        "scene": 6,
        "quote": "City's defenders did what they could.",
        "fact_ids": [
          "f176"
        ],
        "issue": "Empty aside. The source says only that they tried to clear the ball upfield or into the stand.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": []
  },
  "warnings": [
    "Screenplay structure settled in code: scene 6 consequence -> recognition",
    "Screenplay structure settled in code: one hook fact kept",
    "Screenplay structure settled in code: intensity raised to the film's curve (3: 5->6)",
    "Screenplay: scene 2: no punch beat; the last beat lands",
    "Screenplay: scene 3: no punch beat; the last beat lands",
    "Screenplay: scene 4: no punch beat; the last beat lands",
    "Source part 1: Source part 1 ends with Trautmann fleeing after capture; the later account of what happened to him is not included in this part.",
    "Coverage: 25 fact(s) recovered from 18 sentence(s) that yielded none",
    "Writer re-asked hook: hook has 17 words (15 at most)",
    "Writer re-asked scene 1: 77 words against a target of 118: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 6: 99 words against a target of 150: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 7: 76 words against a target of 130: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "scene 7: the scene ends on a question, but its planned ending is \"cut\" (kept after one re-ask)",
    "Unresolved factual concern: The source gives this as context for the crowd's hostility. The line should not read as an explanation or justification for it.",
    "Unresolved factual concern: Minor. The source says the medals were for his actions on the Eastern Front and names an Iron Cross First Class.",
    "Unresolved factual concern: Empty aside. The source says only that they tried to clear the ball upfield or into the stand.",
    "Passage fixed in scene 7: 'The neck cost him months. His convalescence kept him out of a large part of the next season.' -> 'His convalescence took several months and kept him out of a large part of the next season.'",
    "Passage fixed in scene 2: 'Trautmann was sent to occupied Poland, then fought on the Eastern Front for three years.' -> 'Trautmann was first sent to occupied Poland, then fought on the Eastern Front for three years.'",
    "Passage fixed in scene 2: \"In 1945 he was captured, and escaped, and jumped a fence, and landed at a British soldier's feet.\" -> \"In 1945 he was captured by two Allied soldiers and fled, fearing he was about to be executed. He jumped a fence and landed at a British soldier's feet.\""
  ]
}
```

## After

Code: `56cb532b6c3444ec9f7968914811d4d6b4c3dbfa`

Title: How Did Bert Trautmann Play On With a Broken Neck?

Thumbnail text: HE STAYED IN GOAL

Packaging promise: {"audience_promise": "How a German ex-paratrooper, protested by 20,000 people in Manchester, came to play on with a broken neck in the 1956 FA Cup final.", "central_question": "Will the German former paratrooper that Manchester City fans protested against be accepted in their goal?", "fact_ids": ["f11", "f58", "f66", "f89", "f175", "f179"], "opening_approach": "Open on the 75th minute at Wembley: the dive at Peter Murphy's feet, then the captain wanting a replacement and Trautmann insisting on staying, before going back to 1949 and the protests.", "title_direction": "The Goalkeeper Who Played On", "thumbnail_direction": "Trautmann in goal at Wembley with his head tilted, holding his neck, with a crowd behind him."}

Words: 709; target: 960; text calls: 8

Final review status: needs_attention

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 41684 | 1127 | 0.0946 |
| story_pick | claude-sonnet-5-5 | 2 | 63631 | 3671 | 0.1640 |
| writer | claude-sonnet-5-5 | 2 | 72431 | 3180 | 0.1767 |
| metadata | gpt-6-luna | 1 | 15979 | 480 | 0.0018 |
| poster | gpt-6-luna | 1 | 15603 | 1355 | 0.0022 |
| screenplay | gpt-6-luna | 1 | 5311 | 4684 | 0.0029 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

Knocked out at Wembley, the goalkeeper told his captain he was staying.

### Name reveal

This is Bert Trautmann, a former German paratrooper, in the 1956 FA Cup final.

### Scene 1: A Wembley Collision

The 75th minute at Wembley. Birmingham are attacking hard, and Trautmann dives at an incoming ball.

Birmingham's Peter Murphy is coming the other way. His right knee hits Trautmann in the neck.

Trautmann is knocked unconscious. The referee stops play at once.

City's captain, Roy Paul, is certain he cannot finish the match. He wants Roy Little in goal instead.

But Trautmann is dazed. He is unsteady on his feet. And he insists on keeping his goal.

### Scene 2: Prisoner to Goalkeeper

To see how he got here, go back to the war. He was sent to occupied Poland, then fought three years on the Eastern Front, earning five medals, including an Iron Cross.

He was captured by the British. As a volunteer soldier, he was classed a category C prisoner, which meant the authorities regarded him as a Nazi.

In a prisoner-of-war camp in Lancashire, he swapped positions with goalkeeper Günther Lühr. From that day he played in goal.

When the camp was due to close, he was offered repatriation. He declined. He stayed in England, working on a farm in Milnthorpe, then on bomb disposal in Huyton.

### Scene 3: Signing and Protest

On 7 October 1949, Trautmann signed for Manchester City, first as an amateur, then as a professional shortly after.

Some City fans were unhappy that the club had signed a former member of the German Army. Then it grew. Protests followed, and twenty thousand people attended a demonstration.

Season ticket holders threatened a boycott. Groups in Manchester and around the country bombarded the club with protest letters.

Then came a different kind of letter. Before Trautmann's first home game, Alexander Altmann, the community rabbi of Manchester, wrote an open letter to the Manchester Evening Chronicle. He appealed to City fans, and to the Jewish community, to treat Trautmann with respect.

Inside the club, the captain, Eric Westwood, a Normandy veteran, privately had doubts about the signing. In public, he welcomed the new goalkeeper and announced, "There's no war in this dressing room".

### Scene 4: Fulham Changes Minds

Trautmann made his first-team debut on 19 November, against Bolton Wanderers. After a competent display in his first home match, the protests began to shrink. Fans were discovering his talent.

Then City travelled to Fulham, in London. Several leading sportswriters were there to watch him for the first time.

The Luftwaffe had damaged that city, and the crowd directed hatred at the former paratrooper. They yelled "Kraut". They yelled "Nazi".

City were struggling in the league. A heavy defeat was widely expected. Instead, a string of saves from Trautmann kept the final score to a narrow 1–0 loss.

At the final whistle, the crowd gave him a standing ovation. Both sets of players applauded him off the pitch.

### Scene 5: Throws and Finals

City were relegated that season, then returned to the top flight at their first attempt. In the following years Trautmann played all but five of the club's next 250 league matches.

He also did something different. Goalkeepers then usually kicked the ball far downfield. Influenced by Hungary's Gyula Grosics, Trautmann threw it to a wing-half, typically Ken Barnes or John McTavish, to start attacks.

In 1955 City reached the FA Cup final and lost 3–1. Trautmann got a runners-up medal.

The next year, shortly before another final, he became the first goalkeeper to win the Footballer of the Year award.

### Scene 6: Fifteen Minutes in Fog

No substitutes were allowed in those days. So Trautmann carried on.

For the last fifteen minutes he defended his goal. He made a crucial interception to deny Murphy once more.

He admitted later that he spent the last part of the match "in a kind of fog".

When it ended, Roy Paul led the team up the steps to the royal box to collect City's third FA Cup. As the players left the field, the crowd sang "For he's a jolly good fellow" to Trautmann.

Three days later, an examination found he had broken a bone in his neck.

### Closing

A man once protested by twenty thousand became the goalkeeper a Wembley crowd sang to, and three days later an examination showed he had broken his neck. Have you ever kept going when it would have been easier to stop?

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
        "sentence": "Inside the club, the captain, Eric Westwood, a Normandy veteran, had his own doubts about the signing. He kept them private.",
        "replacement": "Inside the club, the captain, Eric Westwood, a Normandy veteran, privately had doubts about the signing.",
        "fact_ids": [
          "f58"
        ],
        "kind": "passage",
        "reason": "Removes the repeated claim and tightens the sentence."
      },
      {
        "scene": 4,
        "sentence": "The Luftwaffe had damaged that city, and the crowd made a target of the former paratrooper.",
        "replacement": "The Luftwaffe had damaged that city, and the crowd directed hatred at the former paratrooper.",
        "fact_ids": [
          "f64"
        ],
        "kind": "passage",
        "reason": "Stays closer to the source wording."
      },
      {
        "scene": 5,
        "sentence": "City returned to the top flight at their first attempt.",
        "replacement": "City were relegated that season, then returned to the top flight at their first attempt.",
        "fact_ids": [
          "f68"
        ],
        "kind": "passage",
        "reason": "The sentence skips the relegation, which makes the sequence unclear."
      }
    ],
    "skipped": [],
    "factual_review_status": "concerns_reported",
    "review_status": "needs_attention",
    "packaging_fixed": [
      {
        "field": "thumbnail",
        "before": "HE STAYED IN GOAL",
        "after": "HE STAYED\nIN GOAL",
        "fact_ids": [
          "f175"
        ]
      },
      {
        "field": "description",
        "before": "Over time, his performances began to change how crowds responded to him.",
        "after": "Over time, his performances changed how crowds responded to him, beginning with a Fulham crowd that applauded him in 1950.",
        "fact_ids": [
          "f66"
        ]
      },
      {
        "field": "description",
        "before": "When did you last keep going through something hard, and what did it quietly cost you?",
        "after": "Have you ever kept going when it would have been easier to stop?",
        "fact_ids": [
          "f175"
        ]
      }
    ],
    "changed_scenes": [
      3,
      4,
      5
    ],
    "review_notes": [
      {
        "area": "chronology",
        "scene": 6,
        "quote": "Three days later, an examination found he had broken a bone in his neck.",
        "fact_ids": [
          "f179"
        ],
        "issue": "Scene 6 has no explicit return from the 1949 flashback to Wembley. Scene 5 ends before the final, and the 'No substitutes' opening does not mark the return."
      },
      {
        "area": "packaging",
        "scene": 1,
        "quote": "The 75th minute at Wembley.",
        "fact_ids": [
          "f89"
        ],
        "issue": "The title says he played on with a broken neck, but the narration never says the injury was known during the match. The body supports only that it was found three days later."
      }
    ],
    "superseded_notes": [],
    "closing": {
      "from": "When did you last keep going through something hard, and what did it quietly cost you?",
      "to": "Have you ever kept going when it would have been easier to stop?"
    },
    "closing_review": {
      "skipped": [],
      "flow_fixed": [
        {
          "scene": 1,
          "sentence": "A man once protested by twenty thousand became the goalkeeper a Wembley crowd sang to, and he paid for it with a broken neck he did not yet know about.",
          "replacement": "A man once protested by twenty thousand became the goalkeeper a Wembley crowd sang to, and three days later an examination showed he had broken his neck.",
          "fact_ids": [
            "f11",
            "f178",
            "f179"
          ],
          "kind": "passage",
          "reason": "Removes the implication that the broken neck was the price of acceptance; keeps the documented result."
        }
      ]
    },
    "factual_concerns": [
      {
        "scene": 2,
        "quote": "which meant the authorities regarded him as a Nazi",
        "fact_ids": [
          "f6"
        ],
        "issue": "This is the classification as the source reports it, but the narration omits that he was soon downgraded to non-Nazi \"B\" status (source s50); the omission leaves the classification looking final.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": [],
    "pending_corrections": []
  },
  "warnings": [
    "Screenplay structure settled in code: one hook fact kept",
    "Source part 1: Source part 1 ends with Trautmann fleeing after capture; the later account of what happened to him is not included in this part.",
    "Coverage: 25 fact(s) recovered from 18 sentence(s) that yielded none",
    "Writer re-asked scene 6: peak_line has 20 words; it must be 5 to 14; 77 words against a target of 176: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 1: 71 words against a target of 121: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 3: 128 words against a target of 176: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Writer re-asked scene 4: 90 words against a target of 121: develop its moments -- what was at stake, what was done, what it cost -- from the facts, never by padding",
    "Unresolved factual concern: This is the classification as the source reports it, but the narration omits that he was soon downgraded to non-Nazi \"B\" status (source s50); the omission leaves the classification looking final.",
    "Passage fixed in scene 3: 'Inside the club, the captain, Eric Westwood, a Normandy veteran, had his own doubts about the signing. He kept them private.' -> 'Inside the club, the captain, Eric Westwood, a Normandy veteran, privately had doubts about the signing.'",
    "Passage fixed in scene 4: 'The Luftwaffe had damaged that city, and the crowd made a target of the former paratrooper.' -> 'The Luftwaffe had damaged that city, and the crowd directed hatred at the former paratrooper.'",
    "Passage fixed in scene 5: 'City returned to the top flight at their first attempt.' -> 'City were relegated that season, then returned to the top flight at their first attempt.'"
  ]
}
```
