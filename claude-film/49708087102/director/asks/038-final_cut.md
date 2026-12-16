# 038-final_cut (sonnet)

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
THE STORY: After decades of failed attempts and deaths, a British expedition puts Edmund Hillary and Tenzing Norgay on the summit of Everest. Told through its people: Tenzing Norgay; Edmund Hillary; expedition leader John Hunt.
---
FINAL CUT, EFFECTS NOT USED. These effects you chose could not be used as asked; each says why: [{"effect": "story", "shot": "scene-1-1#2", "why": "year: spoken too late in the shot to be read"}]. If one is still worth having, send it corrected (same rules: EFFECTS (optional, a few per film, each where the story earns it; "effects": [...]): "counter" (shots: the run of shots in one scene it spans; number_from, number_to: the end number spoken or in the facts; unit: DAY, HOURS, YEARS...; total: optional) for a race against time; "meanwhile" (shot + with_shot: the next shot, two places at one moment; labels: two place or side names spoken or in the facts); "focus_pull" (shot: a picture with a person, the focus moving from the room to them) for a quiet line; "isolate" (shot: the person in colour, the world grey) for one face in a crowd; "board" (shot: the board replaces it; cards: [{shot, name}] 3-6 of the story's people or things, each name spoken; links: [[0, 1], ...]) for a story with many players; "chapter" (shot: a scene's first shot; title: 1-4 words all spoken in that scene) at most 3 big turns; "loupe" (shot: a real archive document; at [x0, y0, x1, y1] of the line, or into: words) ; "speed_ramp" (shot: a real archive film clip); "story" (shot: one shot inside a scene, 2.5-9 s, showing a generated picture -- not an archive image, animation or portrait; elements: 1-3 [{element, word, text, value, unit, place, highlight, photo_shot}] in spoken order) lays a neat story moment over the shot: the picture stays, and each element fades in ON its spoken word, in the channel's warm palette. Left column: "year" (text: a year spoken in the shot), "counter" (value: a number spoken in the shot, counting up; unit: 1-3 spoken words), "label" (text: 1-3 spoken words, e.g. a verdict), "caption" (text: 1-6 consecutive spoken words; highlight: one of them), "icons" (items: 2-3 [{text, concept, word}] -- text: 1-2 spoken words, concept: the thing in plain words so an icon can be found for it, word: the spoken word each lands on; a list of things as they are named, in the caption's place, so not with a caption or label). A "counter" may add ticks: true to show a row of marks filling as it counts (a small number, up to 12). Right inset: "photo" (photo_shot: a shot whose row has archive_picture true -- a REAL archive picture), "map" (place: a place spoken in the shot). word: the spoken word it lands on. Use it where a date, a number or a place IS the story -- a turn, a cost, a distance -- so the viewer sees it as it is said. No quota: use one at every such turn. "diagram" (shot: one generated-picture shot inside a scene, 3-9 s whose words are information a picture cannot show; mode: "over" a paper panel on the picture, or "ful). Send effects: [] to leave them out -- that is a fine answer.


## Answer schema

```json
{"type":"object","properties":{"effects":{"type":"array","items":{"type":"object","properties":{"effect":{"type":"string","enum":["board","chapter","counter","diagram","focus_pull","isolate","loupe","meanwhile","motion","speed_ramp","story"]},"shot":{"anyOf":[{"type":"string"},{"type":"null"}]},"shots":{"anyOf":[{"type":"array","items":{"type":"string"}},{"type":"null"}]},"with_shot":{"anyOf":[{"type":"string"},{"type":"null"}]},"labels":{"anyOf":[{"type":"array","items":{"type":"string"}},{"type":"null"}]},"number_from":{"anyOf":[{"type":"number"},{"type":"null"}]},"number_to":{"anyOf":[{"type":"number"},{"type":"null"}]},"unit":{"anyOf":[{"type":"string"},{"type":"null"}]},"total":{"anyOf":[{"type":"number"},{"type":"null"}]},"title":{"anyOf":[{"type":"string"},{"type":"null"}]},"direction":{"anyOf":[{"type":"string"},{"type":"null"}]},"cards":{"anyOf":[{"type":"array","items":{"type":"object","properties":{"shot":{"type":"string"},"name":{"type":"string"}},"required":["shot","name"],"additionalProperties":false}},{"type":"null"}]},"links":{"anyOf":[{"type":"array","items":{"type":"array","items":{"type":"number"}}},{"type":"null"}]},"at":{"anyOf":[{"type":"array","items":{"type":"number"}},{"type":"null"}]},"into":{"anyOf":[{"type":"string"},{"type":"null"}]},"elements":{"anyOf":[{"type":"array","items":{"type":"object","properties":{"element":{"type":"string","enum":["caption","counter","icons","label","map","photo","year"]},"word":{"anyOf":[{"type":"string"},{"type":"null"}]},"text":{"anyOf":[{"type":"string"},{"type":"null"}]},"value":{"anyOf":[{"type":"number"},{"type":"null"}]},"unit":{"anyOf":[{"type":"string"},{"type":"null"}]},"place":{"anyOf":[{"type":"string"},{"type":"null"}]},"highlight":{"anyOf":[{"type":"string"},{"type":"null"}]},"photo_shot":{"anyOf":[{"type":"string"},{"type":"null"}]}},"required":["element","word","text","value","unit","place","highlight","photo_shot"],"additionalProperties":false}},{"type":"null"}]},"reason":{"type":"string"}},"required":["effect","shot","shots","with_shot","labels","number_from","number_to","unit","total","title","direction","cards","links","at","into","elements","reason"],"additionalProperties":false}}},"required":["effects"],"additionalProperties":false}
```
