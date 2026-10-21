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

Code: `0587f1236339bb8eeb471c0d734ff73a9398d54e`

Title: Bert Trautmann Played the FA Cup Final With a Broken Neck

Thumbnail text: PLAYED ON BROKEN NECK

Packaging promise: {"audience_promise": "How a German ex-paratrooper and former prisoner of war faced a hostile English crowd, ending with the 1956 FA Cup final played on a broken neck.", "central_question": "Can a German ex-paratrooper win over the English crowds who hate him?", "fact_ids": ["f53", "f11", "f58", "f60", "f66", "f175", "f98"], "opening_approach": "Open on the 1956 Wembley final at the 75th minute: Trautmann dives at Murphy's feet and is knocked out. Then move back to how he came to be in that goal.", "title_direction": "The Goalkeeper Who Played On With a Broken Neck", "thumbnail_direction": "Trautmann in the Wembley goalmouth, head tilted at a crooked angle, in a muddy 1956 jersey."}

Words: 752; target: 960; text calls: 8

Final review status: needs_attention

| Stage | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| repair | claude-sonnet-5-5 | 1 | 41629 | 1217 | 0.0954 |
| story_pick | claude-sonnet-5-5 | 2 | 63879 | 3629 | 0.1640 |
| writer | claude-sonnet-5-5 | 2 | 71262 | 2824 | 0.1708 |
| metadata | gpt-6-luna | 1 | 15668 | 363 | 0.0017 |
| poster | gpt-6-luna | 1 | 15258 | 1454 | 0.0023 |
| screenplay | gpt-6-luna | 1 | 5335 | 4746 | 0.0029 |

Costs use the pipeline rate table, not an invoice. Usage describes the recorded calls for each sample. Reused samples retain their original usage; those calls are not incurred again by this comparison. Compare like stages; initial research may be excluded or appear on only one side.

### Montage hook

Dazed and unsteady, the goalkeeper refused to leave his goal, with no substitute allowed.

### Name reveal

This is Bert Trautmann, once a German paratrooper, now Manchester City's goalkeeper.

### Scene 1: Wembley, 75th Minute

Back at Wembley, the final is in its closing stretch. A City attack breaks down, and the ball runs loose toward Murphy. Trautmann dives at his feet to win it. He gets there, but in the collision Murphy's right knee hits his neck with a forceful blow. Trautmann is knocked unconscious. The referee stops play at once. There is a rule that matters now: no substitutes are permitted. If Trautmann cannot get up and continue, Manchester City will have to see out the game with ten men.

### Scene 2: Prisoner in Lancashire

To see how he got into that goal, go back to the war. Trautmann was sent to occupied Poland, then fought on the Eastern Front for three years, earning five medals, including an Iron Cross. Captured by the British, he was a volunteer soldier, so the authorities classed him a category C prisoner. That meant they regarded him as a Nazi. In camp in England, he swapped positions with goalkeeper Günther Lühr, and from that day he played in goal. When the camp's closure came close, he was offered repatriation. He declined and stayed, working on a farm in Milnthorpe, then on bomb disposal in Huyton.

### Scene 3: Signing for City

Manchester City was the first club to offer him a contract. On 7 October 1949, Trautmann signed as an amateur, and he turned professional shortly after. The club played in the First Division, the highest level of football in the country. But some City fans were unhappy that it had signed a former member of the German Army. Season ticket holders threatened a boycott. Various groups, in Manchester and around the country, bombarded the club with protest letters. Then the opposition moved beyond letters. The club's decision to sign a former Axis paratrooper sparked protests, and 20,000 people attended a demonstration.

### Scene 4: No War Here

He was also replacing Frank Swift, recently retired, one of the greatest keepers in the club's history. Captain Eric Westwood, a Normandy veteran, privately had doubts. Publicly he announced, "There's no war in this dressing room." Before Trautmann's first home game, Manchester's community rabbi, Alexander Altmann, wrote an open letter to the Manchester Evening Chronicle. He appealed to City fans and the Jewish community to treat Trautmann with respect. Away from home, the abuse went on. It hurt his concentration in some early games. In December 1949 he conceded seven goals at Derby County.

### Scene 5: Fulham Stands

In January 1950, City played Fulham. It was Trautmann's first visit to London. Because of the damage the Luftwaffe had done to the city, the crowd made the former paratrooper a target. They yelled "Kraut" and "Nazi". City were struggling in the league and widely expected to lose heavily. But a string of saves from Trautmann kept it to a narrow 1–0 defeat. At the final whistle, he received a standing ovation, and both sets of players applauded him off the pitch.

### Scene 6: Trautmann Final

Wembley waits. The captain, Roy Paul, is certain Trautmann is not fit to finish the match. He wants Roy Little to go in goal instead. Trautmann is dazed and unsteady on his feet. Even so, he insists on keeping his goal. He stays. For the remaining minutes he defends his net, and he makes a crucial interception to deny Murphy once more. Manchester City hold on for the victory, and the source describes Trautmann as the hero because of his spectacular saves in the last minutes of the match.

### Scene 7: The X-Ray

Trautmann would later admit he spent the last part of the match in a kind of fog. His neck went on hurting. Prince Philip remarked on its crooked state as he handed him his winner's medal. That evening Trautmann attended the banquet, though he could not move his head. The pain did not recede, so the next day he went to St George's Hospital. There he was told he merely had a crick in his neck, and that it would go away. Three days later, he got a second opinion from a doctor at Manchester Royal Infirmary. An X-ray revealed he had dislocated five vertebrae. The second was cracked in two. The third vertebra had wedged against the second, preventing further damage that could have cost Trautmann his life.

### Closing

He kept goal on a broken neck in a final that made him a hero, in the same country whose crowds had once jeered him. What role have you stayed in when walking away would have been easier?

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
        "sentence": "Then the opposition took to the streets.",
        "replacement": "Then the opposition moved beyond letters.",
        "fact_ids": [
          "f11"
        ],
        "kind": "passage",
        "reason": "The streets claim is unsupported; the source says only that protests were sparked and 20,000 attended a demonstration."
      },
      {
        "scene": 6,
        "sentence": "Manchester City hold on for the victory, and Trautmann is the hero, because of his spectacular saves in the last minutes of the match.",
        "replacement": "Manchester City hold on for the victory, and the source describes Trautmann as the hero because of his spectacular saves in the last minutes of the match.",
        "fact_ids": [
          "f92"
        ],
        "kind": "passage",
        "reason": "Keeps the sourced claim about his saves and the victory clear."
      }
    ],
    "skipped": [],
    "factual_review_status": "concerns_reported",
    "review_status": "needs_attention",
    "packaging_fixed": [
      {
        "field": "thumbnail",
        "before": "HE STAYED IN GOAL",
        "after": "PLAYED ON\nBROKEN NECK",
        "fact_ids": [
          "f175",
          "f98"
        ]
      },
      {
        "field": "description",
        "before": "When Manchester City signed the former German paratrooper, the decision provoked protests, while abuse followed him on the pitch.",
        "after": "When Manchester City signed the former German paratrooper, the decision provoked protests and a demonstration attended by 20,000 people, while abuse followed him at away matches.",
        "fact_ids": [
          "f11",
          "f61"
        ]
      },
      {
        "field": "description",
        "before": "His story asks how a former prisoner of war became a hero to the crowds who once jeered him.",
        "after": "His story asks whether a former prisoner of war could win over the crowds who once jeered him.",
        "fact_ids": [
          "f66",
          "f92"
        ]
      }
    ],
    "changed_scenes": [
      3,
      6
    ],
    "review_notes": [
      {
        "area": "chronology",
        "scene": 2,
        "quote": "Trautmann was sent to occupied Poland, then fought on the Eastern Front for three years, earning five medals, including an Iron Cross.",
        "fact_ids": [
          "f4"
        ],
        "issue": "Scene 3 follows scene 2 without bridging the 1948 release, St Helens Town and the Manchester City interest. The sequence is abrupt but not factually wrong."
      },
      {
        "area": "packaging",
        "scene": 1,
        "quote": "Back at Wembley, the final is in its closing stretch.",
        "fact_ids": [
          "f171"
        ],
        "issue": "This says 'Back' although the hook only implied Wembley. The 75th minute is not named in the narration."
      }
    ],
    "superseded_notes": [],
    "closing": {
      "from": "What role have you stayed in when walking away would have been easier?",
      "to": "What role have you stayed in when walking away would have been easier?"
    },
    "closing_review": {
      "skipped": [
        "passage scene 1 refused: missing or out-of-scene evidence"
      ],
      "flow_fixed": [],
      "rejected_edits": [
        {
          "scene": 1,
          "before": "He kept goal on a broken neck in a final that made him a hero, in the same country whose crowds had once jeered him.",
          "after": "He kept goal on a broken neck, and the X-ray days later showed five dislocated vertebrae, one cracked in two, with a wedged vertebra preventing worse damage.",
          "fact_ids": [
            "f98",
            "f99"
          ],
          "area": "narration",
          "reason": "missing or out-of-scene evidence"
        }
      ]
    },
    "factual_concerns": [
      {
        "scene": 5,
        "quote": "Because of the damage the Luftwaffe had done to the city, the crowd made the former paratrooper a target.",
        "fact_ids": [
          "f64"
        ],
        "issue": "The source attributes the hatred to the Luftwaffe damage, but this is a narrator causal claim about crowd motives.",
        "status": "unresolved"
      },
      {
        "scene": 6,
        "quote": "Wembley waits.",
        "fact_ids": [
          "f174"
        ],
        "issue": "This is a filler aside and not sourced.",
        "status": "unresolved"
      }
    ],
    "changed_factual_concerns": [
      {
        "scene": 3,
        "quote": "Then the opposition took to the streets.",
        "fact_ids": [
          "f11"
        ],
        "issue": "The source supports protests and a 20,000-person demonstration, not the streets framing.",
        "status": "text_changed_recheck_needed"
      }
    ],
    "pending_corrections": [
      "passage scene 1 refused: missing or out-of-scene evidence"
    ]
  },
  "warnings": [
    "scene 2: connective 'before that' is not but/therefore",
    "scene 3: connective 'later' is not but/therefore",
    "scene 4: connective 'inside the club' is not but/therefore",
    "scene 5: connective 'at fulham' is not but/therefore",
    "scene 6: connective 'years later' is not but/therefore",
    "scene 7: connective 'the following day' is not but/therefore",
    "Screenplay structure settled in code: scene 7 human_meaning -> recognition",
    "Screenplay structure settled in code: one hook fact kept",
    "Source part 1: Source part 1 ends with Trautmann fleeing after capture; the later account of what happened to him is not included in this part.",
    "Coverage: 25 fact(s) recovered from 18 sentence(s) that yielded none",
    "Scene 5: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Scene 6: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Scene 7: near-duplicate viewer connection omitted; prefer one earned observation to two versions of the same difficulty.",
    "Writer re-asked scene 1: 59 words against a target of 92: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 3: 72 words against a target of 132: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 6: 53 words against a target of 150: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Writer re-asked scene 7: 105 words against a target of 159: develop its moments -- what was needed, what was done, what changed -- from the facts, never by padding",
    "Payoff scene has no usable peak line; the film keeps its plain payoff",
    "Unapplied final-review correction: passage scene 1 refused: missing or out-of-scene evidence",
    "Unresolved factual concern: The source attributes the hatred to the Luftwaffe damage, but this is a narrator causal claim about crowd motives.",
    "Unresolved factual concern: This is a filler aside and not sourced.",
    "Passage fixed in scene 3: 'Then the opposition took to the streets.' -> 'Then the opposition moved beyond letters.'",
    "Passage fixed in scene 6: 'Manchester City hold on for the victory, and Trautmann is the hero, because of his spectacular saves in the last minutes of the match.' -> 'Manchester City hold on for the victory, and the source describes Trautmann as the hero because of his spectacular saves in the last minutes of the match.'"
  ]
}
```
