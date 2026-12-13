# 046-short_cut (sonnet)

You are the director of this documentary. This ask is one decision of
the film; answer it with the JSON the prompt asks for, exactly in that shape.
- The narration and the facts are final. Never invent a fact, number, year, name or quote.
- On-screen text and numbers only from the spoken words or the facts. Doubt stays visible.
- Taste rules in the prompt (shot lengths, quotas, house style) are your brief, not law:
  you may break one when the film is better for it -- say which and why in
  "director_notes" (a list of short strings) next to your answer.
- The effects catalogue lists everything the films can already do:
  python -m code.effects_library catalogue. In final_cut or short_cut choose
  only existing reviewed custom shots. Do not write or edit effect code.
  Only the tiered edit_decisions ask may offer author_bounded_recipe; use the
  bounded JSON in the answer and leave recipe registration to the pipeline.


## The ask

THIS FILM IS ABOUT A HISTORIC EVENT, NOT ONE PERSON.
Read every instruction below with that in mind: where it says "the person", "the
subject", "their life" or "the name", it means the event and the real people at its
heart. An event may be one day, or a chain of moves over months or years (a rivalry,
a campaign, a build, a comeback) told as one story with its own turns; when the
source is a person's or a company's article, tell only THE STORY named below, not
the whole life. It must grip and inspire: a real contest with something at stake, a
setback, and a turn won by nerve, wit or persistence. Tell it through its people:
what each wanted, risked and chose, in whatever order tells it best (every move in time said); follow one to three of them closely rather than many, named
only as the facts name them. Ages, likeness, wardrobe and character consistency
belong to each of those people, never to the event. The reveal names the event
("This was ..." with the event's name), never a person. A title ends with " - " and
the event's name (an event the viewer already knows by name may lead with it). Never invent a protagonist, a quotation or a motive the facts do
not give; a crowd stays a crowd unless the facts single someone out.
THE STORY: Ernest Shackleton's ship Endurance is crushed by Antarctic ice; his men survive on the ice and Elephant Island while he sails 800 miles in a small boat to fetch rescue. Told through its people: Ernest Shackleton; Frank Worsley; Tom Crean; Frank Wild. Its hero: Ernest Shackleton, with the team around them.
---
SHORT CUT. The Grip Short (vertical, about 30 seconds) is planned; this is your look before it renders. The shots file lists every shot with its words, picture, how it was made and the cut out of it; the contact sheet shows the pictures in order. You may:
- ask for up to 4 retakes of pictures that are wrong for their words or weak on a phone (a note of one or two sentences; the picture keeps its prompt);
- change the cut out of a shot (cut, push, whip, zoom_through); all cuts start plain in this pass. Select camera hold/gentle_push/drift, and direction left/right/up/down when wanted. Set foley or ambience true only when the row offers it. Omitted choices keep a gentle push and the quiet house bed, when enabled. Select hold for stillness or music off for silence.
Select opening flash_reveal only when offered on the first shot; it adds a brief exposure and focus reveal without changing narration. Use null to keep it plain.
Optional music_cue off or body changes only the approved bed at the offered shot boundary; unavailable when music_cue_at is null.
- put an OFFERED animation on its shot (one or two per Short at most is the house taste; say why if you go further). It is the film's own verified map or quote, re-timed to the Short's voice;
- draw a shot with an existing reviewed custom shot listed in the schema (text only from that shot's words). Do not write or edit effect code.
The first second is the hook and the last shot carries the loop: keep both clean. Return {"retakes": [...], "changes": [{"shot_id", "transition", "animation", "custom", "reason"}], "ready": true}. No changes is a fine answer.
SHOTS FILE: /tmp/video-output/runs/20261213T030317Z-5fce20935bd5/short-cut-shots.json
CONTACT SHEET: /tmp/video-output/runs/20261213T030317Z-5fce20935bd5/short-contact-sheet.jpg

## Attachments
- /tmp/video-output/runs/20261213T030317Z-5fce20935bd5/short-contact-sheet.jpg
- /tmp/video-output/runs/20261213T030317Z-5fce20935bd5/short-cut-shots.json

## Answer schema

```json
{"type":"object","properties":{"retakes":{"type":"array","items":{"type":"object","properties":{"shot_id":{"type":"string","enum":["short.1.1","short.1.2","short.2.1","short.2.2","short.2.3","short.3.1","short.3.2","short.3.3","short.4.1","short.5.1","short.5.2","short.6.1"]},"note":{"type":"string"}},"required":["shot_id","note"],"additionalProperties":false}},"changes":{"type":"array","items":{"type":"object","properties":{"shot_id":{"type":"string","enum":["short.1.1","short.1.2","short.2.1","short.2.2","short.2.3","short.3.1","short.3.2","short.3.3","short.4.1","short.5.1","short.5.2","short.6.1"]},"transition":{"anyOf":[{"type":"string","enum":["cut","push","whip","zoom_through"]},{"type":"null"}]},"animation":{"anyOf":[{"type":"string","enum":["none"]},{"type":"null"}]},"custom":{"anyOf":[{"type":"object","properties":{"name":{"type":"string","enum":["ink_bleed"]},"params_json":{"type":"string"},"text":{"type":"array","items":{"type":"string"}}},"required":["name","params_json","text"],"additionalProperties":false},{"type":"null"}]},"reason":{"type":"string"},"camera":{"anyOf":[{"type":"string","enum":["drift","gentle_push","hold"]},{"type":"null"}]},"direction":{"anyOf":[{"type":"string","enum":["down","left","right","up"]},{"type":"null"}]},"foley":{"anyOf":[{"type":"boolean"},{"type":"null"}]},"ambience":{"anyOf":[{"type":"boolean"},{"type":"null"}]},"music_cue":{"anyOf":[{"type":"string","enum":["body","off"]},{"type":"null"}]},"opening":{"anyOf":[{"type":"string","enum":["flash_reveal"]},{"type":"null"}]}},"required":["shot_id","transition","animation","custom","reason","camera","direction","foley","ambience","music_cue","opening"],"additionalProperties":false}},"ready":{"type":"boolean"},"music":{"anyOf":[{"type":"string","enum":["body","off"]},{"type":"null"}]}},"required":["retakes","changes","ready","music"],"additionalProperties":false}
```
