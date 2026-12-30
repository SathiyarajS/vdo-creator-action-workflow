# 037-final_cut (sonnet)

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
THE STORY: Gandhi and 78 followers walk 385 kilometres to the sea to make salt in defiance of British law, and the march sparks civil disobedience across India. Told through its people: Mahatma Gandhi; Sarojini Naidu; the marchers from Sabarmati to Dandi.
---
FINAL CUT, EFFECTS NOT USED. These effects you chose could not be used as asked; each says why: [{"effect": "story", "shot": "scene-4-1#8", "why": "caption: its word is not spoken in this shot"}]. If one is still worth having, send it corrected (same rules: EFFECTS (optional, a few per film, each where the story earns it; "effects": [...]): "counter" (shots: the run of shots in one scene it spans; number_from, number_to: the end number spoken or in the facts; unit: DAY, HOURS, YEARS...; total: optional) for a race against time; "meanwhile" (shot + with_shot: the next shot, two places at one moment; labels: two place or side names spoken or in the facts); "focus_pull" (shot: a picture with a person, the focus moving from the room to them) for a quiet line; "isolate" (shot: the person in colour, the world grey) for one face in a crowd; "board" (shot: the board replaces it; cards: [{shot, name}] 3-6 of the story's people or things, each name spoken; links: [[0, 1], ...]) for a story with many players; "chapter" (shot: a scene's first shot; title: 1-4 words all spoken in that scene) at most 3 big turns; "loupe" (shot: a real archive document; at [x0, y0, x1, y1] of the line, or into: words) ; "speed_ramp" (shot: a real archive film clip); "story" (shot: one shot inside a scene, 2.5-9 s, showing a generated picture -- not an archive image, animation or portrait; elements: 1-3 [{element, word, text, value, unit, place, highlight, photo_shot}] in spoken order) lays a neat story moment over the shot: the picture stays, and each element fades in ON its spoken word, in the channel's warm palette. Left column: "year" (text: a year spoken in the shot), "counter" (value: a number spoken in the shot, counting up; unit: 1-3 spoken words), "label" (text: 1-3 spoken words, e.g. a verdict), "caption" (text: 1-6 consecutive spoken words; highlight: one of them), "icons" (items: 2-3 [{text, concept, word}] -- text: 1-2 spoken words, concept: the thing in plain words so an icon can be found for it, word: the spoken word each lands on; a list of things as they are named, in the caption's place, so not with a caption or label). A "counter" may add ticks: true to show a row of marks filling as it counts (a small number, up to 12). Right inset: "photo" (photo_shot: a shot whose row has archive_picture true -- a REAL archive picture), "map" (place: a place spoken in the shot). word: the spoken word it lands on. Use it where a date, a number or a place IS the story -- a turn, a cost, a distance -- so the viewer sees it as it is said. No quota: use one at every such turn. "diagram" (shot: one generated-picture shot inside a scene, 3-9 s whose words are information a picture cannot show; mode: "over" a paper panel on the picture, or "full" the diagram replaces the picture; sections: 1-4 in spoken order, each with word = the spoken word it lands on) shows spoken facts as a diagram: "chip" (text: 1-6 spoken words; tone: soft|hot), "icons" or "flow" (items: 2-3 [{text: 1-3 spoken words, concept: the thing in plain words, word}]; flow draws icon -> icon), "headcount" (total, lost: spoken numbers; lost_word), "counter" (value: a spoken number; unit: 1-3 spoken words; from), "stamp" (text: 1-3 spoken words), "versus" (left, right: 1-3 spoken words each, the two sides of a choice or a conflict, each landing on its word), "ladder" (items: 2-5 [{text: 1-3 spoken words, word}] in spoken order, top first; mark: the text of the one rung the story is about) for ranks, classes or steps, "bars" (items: 2-3 [{text: 1-3 spoken words, value: a spoken number}] of ONE measure, drawn to scale; unit: 1-2 spoken words) for one number against another, "span" (from, to: two spoken years) for how long something took; when the shot asks what came next, to "?" (from: a spoken year, optional via: a later spoken year) ends the line on an open question mark, "questions" (items: 2-4 [{text: 1-3 spoken words, concept, word}]) stacks the questions the narrator asks as cards, each with its icon and a red "?" -- an open loop for a hook or a turn, used once or twice a film at most; "?" marks need a question the narrator actually asks in the shot. Every word and number must be spoken in the shot; icons are found for you. Use where a count, a route or a list IS the story. Names on people are the annotate effect's. 
ILLUSTRATED FINAL CUT. Use these effects for matching beats on clear generated scene
shots of 3-9 seconds. One per shot. Measure anchors on the screened frame. Keep the camera move.
Avoid a simultaneous retake or competing graphic. A staged shot is reserved unless marked
allows_object_motion. On those shots add only complementary non-text object layers
(up to the indicated room), never another label. Use null for unused fields.
* glow_route: a schematic trace along a visible journey. links = 2-12 [x,y] points
  on the screening frame (fractions from upper left, inside 6%-94%). labels = exactly
  two short verbatim phrases spoken in order in this shot, start then destination.
  Use a real map for exact geography. Do not invent a route.
* picture_panels: cards = 2-3 {shot, name} pairs. Each shot is a distinct, already
  seen generated picture in this scene with its detail near centre. Each name is
  the exact word or short phrase in THIS narration shot that cues that picture.
* impact_title: title = one short verbatim phrase (up to 4 words), side = left or
  right, whichever is clear of faces. Use on a crucial number, place or reveal.
Anchor labels, cards and title to spoken words with a second left after the last cue.
Prefer these over redundant callouts. Leave emotional moments room to play.
* run, climb_stairs: one anonymous adult in profile, on an EMPTY
  generated landscape. Only for literal narrated human travel, never a named
  person, metaphor, date, crowd or face. The spoken verb starts the action.
  at = [standing height as a fraction of the frame, .17-.44]. links = two
  [x,y] foot positions on level ground, in travel order, normalized from upper
  left. Example run: at [0.32], links [[0.2,0.82],[0.75,0.82]]. For climb_stairs
  instead give 4-14 successive tread centres going UP, one [x,y] per step. Use
  the actual screened terrain. Do not draw new steps. Skip uncertain paths.
DOCUMENTARY MOTION. Optional on a screened, generated, unoccupied environment or
object detail only. No people, archive or generic weather. Respect allows_object_motion on staged shots.
Choose only effects matching the actual narrated action and visible material. No metaphors.
Use title = 1-4 exact consecutive spoken words in this shot to start, with >=1.5s
left. at = [x0,y0,x1,y1] fractions from upper left on the screened frame. Leave
space for the full effect. Never imply a document is authentic or invent a fact.
Only ink_reveal and time_marks display title. Use plain English words on blank
space for ink_reveal, exact digits plus unit e.g. "17 days" for time_marks.
* water_pour: lip of pouring vessel to falling stream end, mostly vertical.
* surface_ripples: impact on still water to right edge of outer ripple, horizontal.
* steam_plume: vent or steam engine outlet to higher downwind point in clear air.
* lamp_light: existing lamp centre to right edge of pool of light, horizontal.
* search_beam: searchlight source to centre of its distant sweep, in open darkness.
* radio_signal: transmitter to distant point in clear sky, diagrammatic radio arcs.
* ice_fracture: start to end of a new fracture on uninterrupted ice.
* span_build: left to right abutment, level, schematic suspension bridge on empty span.
* ink_reveal: opposite corners of clear area for an editorial handwritten phrase.
* focus_ring: centre to right edge of an editorial ring around a relevant object.
* clock_turn: centre to right edge of a schematic time-lapse dial on clear space.
* gear_turn: centre to right edge of a schematic cog on clear space.
* air_path: aircraft symbol from origin to destination on a clear diagram.
* ship_path: ship symbol from origin to destination on a clear diagram.
* falling_debris: source to landing below, particles of falling material.
* signal_light: centre to right edge of a warning light on an existing indicator.
* level_rise: upper left to lower right of a clear rectangular vessel, rising level.
* level_fall: upper left to lower right of a clear rectangular vessel, falling level.
* time_marks: opposite corners of clear area for tallies of 1-500 elapsed units.


# Direct a change viewers need to see

Read the narration before choosing a visual. Look at the actual screened frame. Use the
existing map, callout, chart or a plain picture when it communicates the beat better.
Prefer one action. Combine layers only to explain a relationship the narration gives.
Preserve a clean area for captions and a quiet moment after the action. Leave people,
faces, archive, photos, retakes and ambiguous subjects alone. Staged shots reserve the frame
unless allows_object_motion gives a remaining layer count. Add only complementary
non-text motion there. A water stream beside a height arrow is a good match.
An arrival or departure always owns its picture. Check all visible elements together.

For a novel animation select motion_sequence. Supply 2–3 layers in drawing order, each
with). Send effects: [] to leave them out -- that is a fine answer.


## Answer schema

```json
{"type":"object","properties":{"effects":{"type":"array","items":{"type":"object","properties":{"effect":{"type":"string","enum":["air_path","board","chapter","climb_stairs","clock_turn","counter","diagram","falling_debris","focus_pull","focus_ring","gear_turn","glow_route","ice_fracture","impact_title","ink_reveal","isolate","lamp_light","level_fall","level_rise","loupe","meanwhile","motion_sequence","picture_panels","radio_signal","run","search_beam","ship_path","signal_light","span_build","speed_ramp","steam_plume","story","surface_ripples","time_marks","water_pour"]},"shot":{"anyOf":[{"type":"string"},{"type":"null"}]},"shots":{"anyOf":[{"type":"array","items":{"type":"string"}},{"type":"null"}]},"with_shot":{"anyOf":[{"type":"string"},{"type":"null"}]},"labels":{"anyOf":[{"type":"array","items":{"type":"string"}},{"type":"null"}]},"number_from":{"anyOf":[{"type":"number"},{"type":"null"}]},"number_to":{"anyOf":[{"type":"number"},{"type":"null"}]},"unit":{"anyOf":[{"type":"string"},{"type":"null"}]},"total":{"anyOf":[{"type":"number"},{"type":"null"}]},"title":{"anyOf":[{"type":"string"},{"type":"null"}]},"direction":{"anyOf":[{"type":"string"},{"type":"null"}]},"cards":{"anyOf":[{"type":"array","items":{"type":"object","properties":{"shot":{"type":"string"},"name":{"type":"string"}},"required":["shot","name"],"additionalProperties":false}},{"type":"null"}]},"links":{"anyOf":[{"type":"array","items":{"type":"array","items":{"type":"number"}}},{"type":"null"}]},"at":{"anyOf":[{"type":"array","items":{"type":"number"}},{"type":"null"}]},"into":{"anyOf":[{"type":"string"},{"type":"null"}]},"elements":{"anyOf":[{"type":"array","items":{"type":"object","properties":{"element":{"type":"string","enum":["caption","counter","icons","label","map","photo","year"]},"word":{"anyOf":[{"type":"string"},{"type":"null"}]},"text":{"anyOf":[{"type":"string"},{"type":"null"}]},"value":{"anyOf":[{"type":"number"},{"type":"null"}]},"unit":{"anyOf":[{"type":"string"},{"type":"null"}]},"place":{"anyOf":[{"type":"string"},{"type":"null"}]},"highlight":{"anyOf":[{"type":"string"},{"type":"null"}]},"photo_shot":{"anyOf":[{"type":"string"},{"type":"null"}]}},"required":["element","word","text","value","unit","place","highlight","photo_shot"],"additionalProperties":false}},{"type":"null"}]},"sections":{"anyOf":[{"type":"array","items":{"type":"object","properties":{"kind":{"type":"string","enum":["bars","chip","counter","flow","headcount","icons","ladder","questions","span","stamp","versus"]},"word":{"anyOf":[{"type":"string"},{"type":"null"}]},"text":{"anyOf":[{"type":"string"},{"type":"null"}]},"tone":{"anyOf":[{"type":"string"},{"type":"null"}]},"items":{"anyOf":[{"type":"array","items":{"type":"object","properties":{"text":{"anyOf":[{"type":"string"},{"type":"null"}]},"concept":{"anyOf":[{"type":"string"},{"type":"null"}]},"word":{"anyOf":[{"type":"string"},{"type":"null"}]},"value":{"anyOf":[{"type":"number"},{"type":"null"}]}},"required":["text","concept","word","value"],"additionalProperties":false}},{"type":"null"}]},"mark":{"anyOf":[{"type":"string"},{"type":"null"}]},"total":{"anyOf":[{"type":"number"},{"type":"null"}]},"lost":{"anyOf":[{"type":"number"},{"type":"null"}]},"lost_word":{"anyOf":[{"type":"string"},{"type":"null"}]},"value":{"anyOf":[{"type":"number"},{"type":"null"}]},"unit":{"anyOf":[{"type":"string"},{"type":"null"}]},"from":{"anyOf":[{"type":"string"},{"type":"null"}]},"to":{"anyOf":[{"type":"string"},{"type":"null"}]},"via":{"anyOf":[{"type":"string"},{"type":"null"}]},"left":{"anyOf":[{"type":"string"},{"type":"null"}]},"right":{"anyOf":[{"type":"string"},{"type":"null"}]},"left_word":{"anyOf":[{"type":"string"},{"type":"null"}]},"right_word":{"anyOf":[{"type":"string"},{"type":"null"}]}},"required":["kind","word","text","tone","items","mark","total","lost","lost_word","value","unit","from","to","via","left","right","left_word","right_word"],"additionalProperties":false}},{"type":"null"}]},"mode":{"anyOf":[{"type":"string","enum":["full","over"]},{"type":"null"}]},"side":{"anyOf":[{"type":"string","enum":["left","right"]},{"type":"null"}]},"reason":{"type":"string"},"layers":{"anyOf":[{"type":"array","items":{"type":"object","properties":{"effect":{"type":"string","enum":["air_path","clock_turn","falling_debris","focus_ring","gear_turn","ice_fracture","ink_reveal","lamp_light","level_fall","level_rise","radio_signal","search_beam","ship_path","signal_light","span_build","steam_plume","surface_ripples","time_marks","water_pour"]},"title":{"type":"string"},"at":{"type":"array","items":{"type":"number"}}},"required":["effect","title","at"],"additionalProperties":false}},{"type":"null"}]}},"required":["effect","shot","shots","with_shot","labels","number_from","number_to","unit","total","title","direction","cards","links","at","into","elements","sections","mode","side","reason","layers"],"additionalProperties":false}}},"required":["effects"],"additionalProperties":false}
```
