# Run status at 2027-01-02 03:33:18 UTC

- Job running for 20m23s
- Director deadline in 2h24m
- Film run: running
- Director: running, 25 asks answered
- Waiting asks: 026-shot_cards (waiting 2m32s)

## Steps
**film**: in_progress 
- 1. Set up job: completed success (2s)
- 2. Set the time limits: completed success (0s)
- 3. Check out the pipeline code: completed success (5s)
- 4. Set up Python 3.11: completed success (5s)
- 5. Ship the logs every 5 minutes (to the run-logs branch): completed success (0s)
- 6. Install system dependencies and fonts: completed success (19s)
- 7. Install Python dependencies: completed success (32s)
- 8. Restore the scene vision models: completed success (3s)
- 9. Download the scene vision models: completed skipped (0s)
- 10. Check the scene vision models: completed success (1s)
- 11. Save the scene vision models: completed skipped (0s)
- 12. Offline regression gate before paid work: completed success (11s)
- 13. Read the submitted idea: completed skipped (0s)
- 14. Install Claude Code for OAuth-only tier sessions: completed success (7s)
- 15. Fetch an earlier run's work to reuse: completed skipped (0s)
- 16. Start the Opus, Sonnet and Haiku workers: completed success (2s)
- 17. Research the subject: completed success (211s)
- 18. Reuse the earlier narration and its facts (same subject): completed skipped (0s)
- 19. Writer (Claude Opus) writes and checks the narration: completed success (561s)
- 20. Report the writer session: completed success (0s)
- 21. Act on the writer's verdict: completed success (0s)
- 22. Check the narration is ready: completed success (0s)
- 23. Post the idea's changes on its issue: completed skipped (0s)
- 24. Start the film run (waits on the director): completed success (0s)
- 25. Wait for the film run: in_progress 
- 26. Stop tier sessions and archive result records: pending 
- 27. Keep validated declarative recipes in the library: pending 
- 28. Propose new Python effects for review: pending 
- 29. Propose kept HTML animations for review: pending 
- 30. Note the delivered film's folder: pending 
- 31. Report the idea's result on its issue: pending 
- 32. Ship the logs one last time: pending 
- 33. Alert on a failure the run could not report itself: pending 
- 64. Post Writer (Claude Opus) writes and checks the narration: pending 
- 65. Post Set up Python 3.11: pending 
- 66. Post Check out the pipeline code: pending 
**guard**: completed skipped
**keepalive**: completed skipped
**route**: completed skipped

## Last director events
```
2027-01-02 03:20:47Z run started; stages animation_plan,edit_plan,final_cut,motion_review,picture_review,short_cut,short_visuals,shot_cards,visual_director,visual_editor; deadline 2027-01-02 05:57:55Z
2027-01-02 03:20:47Z ask 014-table_read written (8269 chars, 0 attachments); waiting
2027-01-02 03:21:09Z ask 014-table_read answered after 22s
2027-01-02 03:22:05Z run started; stages animation_plan,edit_plan,final_cut,motion_review,picture_review,short_cut,short_visuals,shot_cards,visual_director,visual_editor; deadline 2027-01-02 05:57:55Z
2027-01-02 03:22:05Z ask 015-repair written (72173 chars, 0 attachments); waiting
2027-01-02 03:23:43Z ask 015-repair answered after 98s; notes: ['The hook, the name reveal and the 1840 first scene all raise the same question as the title: the school dropping his code. Scene 6 answers it with the 1844 return, so I made no hook or title change.', "Description: 'Blinded at three' overstated the source (one eye at three, fully blind by five), and 'rival' was a characterisation the source never makes. Both are replaced with documented conduct.", "I kept 'He could let the work go. He doesn't.': it frames a documented course of action (f10) and states no motive."]
2027-01-02 03:24:17Z run started; stages animation_plan,edit_plan,final_cut,motion_review,picture_review,short_cut,short_visuals,shot_cards,visual_director,visual_editor; deadline 2027-01-02 05:57:55Z
2027-01-02 03:24:17Z ask 016-fact_check written (42525 chars, 0 attachments); waiting
2027-01-02 03:25:07Z ask 016-fact_check answered after 50s; notes: ['Only two sentences fail: the army/night-writing assumption and the 1815 Barbier book appear nowhere in the facts or article. Both sit in scene 4 and should be cut or rewritten.', "Scene 3's 'never write by themselves' and 'his father makes him an alphabet' are slightly stronger than the source ('could not hope to write'; 'provided ... an alphabet made from bits of thick leather'). I kept them supported."]
2027-01-02 03:25:31Z run started; stages animation_plan,edit_plan,final_cut,motion_review,picture_review,short_cut,short_visuals,shot_cards,visual_director,visual_editor; deadline 2027-01-02 05:57:55Z
2027-01-02 03:25:31Z ask 017-fact_check written (42450 chars, 0 attachments); waiting
2027-01-02 03:26:19Z ask 017-fact_check answered after 48s
2027-01-02 03:27:14Z run started; stages animation_plan,edit_plan,final_cut,motion_review,picture_review,short_cut,short_visuals,shot_cards,visual_director,visual_editor; deadline 2027-01-02 05:57:55Z
2027-01-02 03:27:15Z ask 018-idea_check written (47143 chars, 0 attachments); waiting
2027-01-02 03:27:37Z ask 018-idea_check answered after 22s
2027-01-02 03:27:37Z ask 019-screenplay written (16286 chars, 0 attachments); waiting
2027-01-02 03:28:17Z ask 019-screenplay answered after 40s; notes: ['Payoff is scene 6: the film opens on the 1840 push-out, so its peak lands when the dots come back into the lessons in 1844; scene 7 is the long consequence.', 'Montage: the awl on leather (early concrete moment), a letter read with a single touch (capability), the 1844 reintroduction (threshold).', 'Physical description limited to blindness, which the facts state; no other appearance is given.', 'Scene 3 emotion is struggle but its arc is growth, since the leather alphabet ends it on a gain; scene 7 is loss felt, wisdom earned.']
2027-01-02 03:28:18Z ask 020-poster written (137101 chars, 0 attachments); waiting
2027-01-02 03:29:02Z ask 020-poster answered after 44s; notes: ["Hook says 'dropped', matching the film: Dufau opposed the system and it left the lessons in 1840, then returned in 1844.", 'Avoided naming the code or dots on the thumbnail so it stays a human story.']
2027-01-02 03:29:03Z ask 021-montage written (192271 chars, 0 attachments); waiting
2027-01-02 03:29:21Z ask 021-montage answered after 18s
2027-01-02 03:29:21Z ask 022-pronunciation written (8477 chars, 0 attachments); waiting
2027-01-02 03:29:35Z ask 022-pronunciation answered after 14s
2027-01-02 03:30:15Z ask 023-character_registry written (11269 chars, 0 attachments); waiting
2027-01-02 03:30:27Z ask 023-character_registry answered after 12s
2027-01-02 03:30:28Z ask 024-character_registry written (13944 chars, 0 attachments); waiting
2027-01-02 03:30:36Z ask 024-character_registry answered after 8s; notes: ['The source gives nationality (Louis Braille was French) and professions only. It states no heritage, ethnicity or ancestry for any listed person, so none are reported.']
2027-01-02 03:30:36Z ask 025-character_registry written (14414 chars, 0 attachments); waiting
2027-01-02 03:30:46Z ask 025-character_registry answered after 10s; notes: ['Only Louis Braille has a lasting physical condition stated for himself. Haüy is said to be not blind, and the source says nothing for the others.', 'Years are null because the source gives ages (three, five), not years.']
2027-01-02 03:30:46Z ask 026-shot_cards written (57788 chars, 0 attachments); waiting
```

## End of the run log
```
2027-01-02 03:27:14,239 INFO Director: run started; stages animation_plan,edit_plan,final_cut,motion_review,picture_review,short_cut,short_visuals,shot_cards,visual_director,visual_editor; deadline 2027-01-02 05:57:55Z
2027-01-02 03:27:14,993 INFO Run 20270102T032714Z-1d792982188e: selected Louis Braille
2027-01-02 03:27:15,430 INFO Verified Louis Braille -> Louis Braille via wikidata Q93182
2027-01-02 03:27:15,942 INFO No signature for the reveal: No free signature linked to the verified subject
2027-01-02 03:27:15,942 INFO Verified source and portrait; generating grounded script
2027-01-02 03:27:15,945 INFO Director: ask 018-idea_check written (47143 chars, 0 attachments); waiting
2027-01-02 03:27:37,948 INFO Director: ask 018-idea_check answered after 22s
2027-01-02 03:27:37,959 INFO Director: ask 019-screenplay written (16286 chars, 0 attachments); waiting
2027-01-02 03:28:17,963 INFO Director: ask 019-screenplay answered after 40s; notes: ['Payoff is scene 6: the film opens on the 1840 push-out, so its peak lands when the dots come back into the lessons in 1844; scene 7 is the long consequence.', 'Montage: the awl on leather (early concrete moment), a letter read with a single touch (capability), the 1844 reintroduction (threshold).', 'Physical description limited to blindness, which the facts state; no other appearance is given.', 'Scene 3 emotion is struggle but its arc is growth, since the leather alphabet ends it on a gain; scene 7 is loss felt, wisdom earned.']
2027-01-02 03:28:17,966 INFO Story scope: event_sequence (writer) -- the awl accident and blindness; the school and Haüy's raised-letter books; Barbier's twelve-dot code reworked to six; publication, music and refinement; the system pushed out in 1840; its return in 1844; illness, death and later worldwide use -- The film is about one code and the fight to keep it: it needs the accident that sent him to the school, the invention, the ban and the return, and nothing of his later career beyond that.
2027-01-02 03:28:18,194 INFO Director: ask 020-poster written (137101 chars, 0 attachments); waiting
2027-01-02 03:29:02,199 INFO Director: ask 020-poster answered after 44s; notes: ["Hook says 'dropped', matching the film: Dufau opposed the system and it left the lessons in 1840, then returned in 1844.", 'Avoided naming the code or dots on the thumbnail so it stays a human story.']
2027-01-02 03:29:03,173 INFO Director: ask 021-montage written (192271 chars, 0 attachments); waiting
2027-01-02 03:29:21,175 INFO Director: ask 021-montage answered after 18s
2027-01-02 03:29:21,195 INFO Length plan: 103 ledger facts -> 975 words, 300-360s
2027-01-02 03:29:21,484 INFO Director: ask 022-pronunciation written (8477 chars, 0 attachments); waiting
2027-01-02 03:29:35,486 INFO Director: ask 022-pronunciation answered after 14s
2027-01-02 03:29:38,170 WARNING TTS with names word offsets did not map; trying fallback
2027-01-02 03:29:38,170 WARNING Names in the SSML at [(191, 222), (223, 254)]; Azure reported: [('His', 178, 3), ('name', 182, 4), ('was', 187, 3), ('loo-ee', -1, 6), ('">Louis <sub alias="brye', -1, 24), ('">Braille.', -1, 10)]
2027-01-02 03:29:38,170 WARNING Pronunciation NOT applied for: Braille, Louis
2027-01-02 03:29:46,636 WARNING styled (serious) TTS with names word offsets did not map; trying fallback
2027-01-02 03:29:46,636 WARNING Names in the SSML at [(255, 301), (302, 334), (432, 490), (491, 526), (573, 605)]; Azure reported: [('Paris', 212, 5), (',', 217, 1), ('1840', 219, 4), ('.', 223, 1), ('An', 225, 2), ('ambitious', 228, 9), ('younger', 238, 7), ('teacher', 246, 7), (',', 253, 1), ('pyair-ar-mahn', -1, 13), ('">Pierre-Armand <sub alias="doo-foh', -1, 35), ('">Dufau,', -1, 8), ('forces', 336, 6), ('the', 343, 3), ('principal', 347, 9), ('of', 357, 2), ('the', 360, 3), ('Royal', 364, 5), ('Institute', 370, 9), ('for', 380, 3), ('Blind', 384, 5), ('Youth', 390, 5), ('out', 396, 3), ('of', 400, 2), ('his', 403, 3), ('job', 407, 3), ('.', 410, 1), ('That', 412, 4), ('principal', 417, 9), (',', 426, 1), ('Dr.', 428, 3), ('ah-lek-sahn-druh-ruh-nay', -1, 24), ('">Alexandre-René <sub alias="peen-yay', -1, 37), ('">Pignier,', -1, 10), ('had', 528, 3), ('let', 532, 3), ('a', 536, 1), ('new', 538, 3), ('reading', 542, 7), ('system', 550, 6)]
2027-01-02 03:29:46,637 WARNING Pronunciation NOT applied for: Alexandre-René, Dufau, Pierre-Armand, Pignier
2027-01-02 03:29:48,260 INFO Estimated timings for 1 untimed word(s): can
2027-01-02 03:29:52,124 WARNING styled (serious) TTS with names word offsets did not map; trying fallback
2027-01-02 03:29:52,124 WARNING Names in the SSML at [(420, 460), (461, 491)]; Azure reported: [('At', 212, 2), ('ten', 215, 3), (',', 218, 1), ('he', 220, 2), ('leaves', 223, 6), ('home', 230, 4), ('for', 235, 3), ('that', 239, 4), ('school', 244, 6), ('in', 251, 2), ('Paris', 254, 5), ('.', 259, 1), ('It', 261, 2), ('is', 264, 2), ('underfunded', 267, 11), ('and', 279, 3), ('ramshackle', 283, 10), (',', 293, 1), ('but', 295, 3), ('here', 299, 4), ('blind', 304, 5), ('children', 310, 8), ('can', 319, 3), ('learn', 323, 5), ('together', 329, 8), (',', 337, 1), ('and', 339, 3), ('he', 343, 2), ('makes', 346, 5), ('friends', 352, 7), ('for', 360, 3), ('life', 364, 4), ('.', 368, 1), ('They', 370, 4), ('learn', 375, 5), ('to', 381, 2), ('read', 384, 4), ('from', 389, 4), ('the', 394, 3), ('books', 398, 5)]
2027-01-02 03:29:52,124 WARNING Pronunciation NOT applied for: Haüy, Valentin
2027-01-02 03:29:54,416 WARNING styled (confident) TTS with names word offsets did not map; trying fallback
2027-01-02 03:29:54,416 WARNING Names in the SSML at [(219, 250), (300, 332), (333, 368), (528, 563), (613, 644), (837, 872), (1037, 1072)]; Azure reported: [('When', 214, 4), ('loo-ee', -1, 6), ('">Louis is', -1, 10), ('twelve', 254, 6), (',', 260, 1), ('he', 262, 2), ('learns', 265, 6), ('of', 272, 2), ('another', 275, 7), ('way', 283, 3), ('.', 286, 1), ('A', 288, 1), ('man', 290, 3), ('named', 294, 5), ('sharl', -1, 5), ('">Charles <sub alias="bar-byay', -1, 30), ('">Barbier has', -1, 13), ('written', 373, 7), ('to', 381, 2), ('the', 384, 3), ('school', 388, 6), ('to', 395, 2), ('introduce', 398, 9), ('his', 408, 3), ('code', 412, 4), (':', 416, 1), ('raised', 418, 6), ('dots', 425, 4), (',', 429, 1), ('up', 431, 2), ('to', 434, 2), ('twelve', 437, 6), ('of', 444, 2), ('them', 447, 4), ('in', 452, 2), ('two', 455, 3), ('columns', 459, 7), (',', 466, 1), ('pressed', 468, 7), ('into', 476, 4)]
2027-01-02 03:29:54,416 WARNING Pronunciation NOT applied for: Barbier, Charles, Louis
2027-01-02 03:30:00,443 INFO Estimated timings for 1 untimed word(s): published
2027-01-02 03:30:05,910 WARNING styled (determined) TTS with names word offsets did not map; trying fallback
2027-01-02 03:30:05,910 WARNING Names in the SSML at [(308, 339), (754, 794), (809, 840), (841, 872)]; Azure reported: [('Back', 215, 4), ('in 1840', 220, 7), (',', 227, 1), ('the', 229, 3), ('principal', 233, 9), ('who', 243, 3), ('backed', 247, 6), ('him', 254, 3), ('is', 258, 2), ('gone', 261, 4), (',', 265, 1), ('and', 267, 3), ('the', 271, 3), ('dots', 275, 4), ('are', 280, 3), ('out', 284, 3), ('of', 288, 2), ('the', 291, 3), ('lessons', 295, 7), ('.', 302, 1), ('And', 304, 3), ('loo-ee', -1, 6), ('">Louis is', -1, 10), ('ill', 343, 3), ('.', 346, 1), ('A', 348, 1), ('persistent', 350, 10), ('respiratory', 361, 11), ('illness', 373, 7), (',', 380, 1), ('long', 382, 4), ('believed', 387, 8), ('to', 396, 2), ('be', 399, 2), ('tuberculosis', 402, 12), (',', 414, 1), ('is', 416, 2), ('wearing', 419, 7), ('him', 427, 3), ('down', 431, 4)]
2027-01-02 03:30:05,910 WARNING Pronunciation NOT applied for: Braille, Invalides, Louis
2027-01-02 03:30:08,805 INFO Estimated timings for 1 untimed word(s): in
2027-01-02 03:30:15,838 INFO Director: ask 023-character_registry written (11269 chars, 0 attachments); waiting
2027-01-02 03:30:27,840 INFO Director: ask 023-character_registry answered after 12s
2027-01-02 03:30:28,482 INFO Director: ask 024-character_registry written (13944 chars, 0 attachments); waiting
2027-01-02 03:30:36,483 INFO Director: ask 024-character_registry answered after 8s; notes: ['The source gives nationality (Louis Braille was French) and professions only. It states no heritage, ethnicity or ancestry for any listed person, so none are reported.']
2027-01-02 03:30:36,485 INFO Director: ask 025-character_registry written (14414 chars, 0 attachments); waiting
2027-01-02 03:30:46,486 INFO Director: ask 025-character_registry answered after 10s; notes: ['Only Louis Braille has a lasting physical condition stated for himself. Haüy is said to be not blind, and the source says nothing for the others.', 'Years are null because the source gives ages (three, five), not years.']
2027-01-02 03:30:46,491 INFO Director: ask 026-shot_cards written (57788 chars, 0 attachments); waiting
```
