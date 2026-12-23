[Part 1 of 3. Read every part, in order, before answering: 036-final_cut.md, 036-final_cut.p2.md, 036-final_cut.p3.md]

# 036-final_cut (sonnet)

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
THE STORY: A mould noticed by chance in 1928 sits unused for a decade until an Oxford team purifies it and races to mass-produce it during the war. Told through its people: Alexander Fleming; Howard Florey; Ernst Chain; Norman Heatley.
---
FINAL CUT. Every shot of the film is in the attached shots file, in order, with its words, picture, camera move and the transition out of it. This is your last look before rendering. Change only what makes the film better: a camera move, the transition out of a shot, or a custom shot that draws one shot. Shots marked "owned_by" keep their picture (you may still change the transition out). Select only existing reviewed custom shots listed in the catalogue and schema. Do not write or edit effect code. Custom text may only be words spoken in that shot. You may also remake up to 4 pictures that are wrong: the wrong age, people who were not there, something from the wrong era, or a picture that contradicts its words. A retake keeps the picture's own prompt; your note says what must change. A picture with a map, card or graphic drawn on it keeps it. Look at the pictures (Read the image files) before you judge them. HANDOVERS (rare, the film's signature; only inside a scene, only where the two pictures truly continue each other, never two in a row, at most 3 push_through, 3 pull_back, 3 carry, 2 world_change per film; set on the first of the two shots): "push_through" -- the camera drives into a detail of this picture (a window, a door, a page, a face) and the next picture is what lies beyond or inside it; give "at" [x, y] (0..1) of the detail, or "into": the detail in words. "pull_back" -- the reverse: this shot is a close detail (hands, a face, a letter) and the film pulls back to reveal the whole next picture, where that detail sits; give "at" [x, y] of the detail IN THE NEXT picture, or "into" in words. "carry" -- one camera move speeds through into the next picture, still moving: a journey, a chase, a crowd, a place to the next place; give "direction" (left, right, up, down: the way the camera travels). "world_change" -- the same person stays in place while the world around them becomes the next picture's place (time passing, a new place, a memory): only when this picture shows that person clearly and the next shot's words are still about them; the next picture is redrawn from this one, and the handover is kept only if the person lands in the same place; two shots repeating one picture are its best case (the repeat becomes time passing). A shot "owned_by": "depth move" may still take a handover (it then loses its depth move). You see the pictures: give push_through its "at". INTRO (optional, one opening and one reveal; leave null to keep today's): the hook's last picture leads into THE FACE, which appears a beat before the music's hit; the NAME lands on the hit. "opening": "mystery" (a close crop of the real portrait pulling back into it: biopics), "freeze" (the decisive moment frozen: events, or a life turned on one act), "document" (a REAL archive document the film shows, its key line marked: give "document" (its title) and "at" [x0, y0, x1, y1] of the line or "into" in words), "place" (the map drops to where it starts: give "place"). "reveal": "mosaic" (the film's own pictures become the face; a signature for biopics), "signature" (the real signature inks on), "behind" (the name behind the person, magazine-cover), "date_strike" (an exact sourced date strikes, the name beneath: give "date" exactly as listed), "coordinates" (the map drops to the place, the name by the pin: give "place"), "freeze" (the name over the frozen moment), "split" (today's). Pick what the story earns: the face of a life, the day of an event, the place of a journey. Only the AVAILABLE ones below can be used. AVAILABLE FOR THIS FILM: [{"family": "opening", "name": "mystery", "available": false, "why_not": "needs a real portrait (a biopic)"}, {"family": "opening", "name": "freeze", "available": true, "why_not": ""}, {"family": "opening", "name": "document", "available": false, "why_not": "the film shows no real archive document"}, {"family": "opening", "name": "place", "available": true, "why_not": ""}, {"family": "reveal", "name": "split", "available": true, "why_not": ""}, {"family": "reveal", "name": "mosaic", "available": true, "why_not": ""}, {"family": "reveal", "name": "signature", "available": false, "why_not": "no free signature on Wikidata"}, {"family": "reveal", "name": "behind", "available": false, "why_not": "needs a real portrait with a clean cut-out"}, {"family": "reveal", "name": "date_strike", "available": true, "why_not": "", "dates": ["1 FEBRUARY 1944", "1 MARCH 1944", "1 NOVEMBER 1939", "2 SEPTEMBER 1940", "5 MARCH 1942", "5 APRIL 1943", "5 MAY 1941", "6 DECEMBER 1943"]}, {"family": "reveal", "name": "coordinates", "available": true, "why_not": ""}, {"family": "reveal", "name": "freeze", "available": true, "why_not": ""}] EFFECTS (optional, a few per film, each where the story earns it; "effects": [...]): "counter" (shots: the run of shots in one scene it spans; number_from, number_to: the end number spoken or in the facts; unit: DAY, HOURS, YEARS...; total: optional) for a race against time; "meanwhile" (shot + with_shot: the next shot, two places at one moment; labels: two place or side names spoken or in the facts); "focus_pull" (shot: a picture with a person, the focus moving from the room to them) for a quiet line; "isolate" (shot: the person in colour, the world grey) for one face in a crowd; "board" (shot: the board replaces it; cards: [{shot, name}] 3-6 of the story's people or things, each name spoken; links: [[0, 1], ...]) for a story with many players; "chapter" (shot: a scene's first shot; title: 1-4 words all spoken in that scene) at most 3 big turns; "loupe" (shot: a real archive document; at [x0, y0, x1, y1] of the line, or into: words) ; "speed_ramp" (shot: a real archive film clip); "story" (shot: one shot inside a scene, 2.5-9 s, showing a generated picture -- not an archive image, animation or portrait; elements: 1-3 [{element, word, text, value, unit, place, highlight, photo_shot}] in spoken order) lays a neat story moment over the shot: the picture stays, and each element fades in ON its spoken word, in the channel's warm palette. Left column: "year" (text: a year spoken in the shot), "counter" (value: a number spoken in the shot, counting up; unit: 1-3 spoken words), "label" (text: 1-3 spoken words, e.g. a verdict), "caption" (text: 1-6 consecutive spoken words; highlight: one of them), "icons" (items: 2-3 [{text, concept, word}] -- text: 1-2 spoken words, concept: the thing in plain words so an icon can be found for it, word: the spoken word each lands on; a list of things as they are named, in the caption's place, so not with a caption or label). A "counter" may add ticks: true to show a row of marks filling as it counts (a small number, up to 12). Right inset: "photo" (photo_shot: a shot whose row has archive_picture true -- a REAL archive picture), "map" (place: a place spoken in the shot). word: the spoken word it lands on. Use it where a date, a number or a place IS the story -- a turn, a cost, a distance -- so the viewer sees it as it is said. No quota: use one at every such turn. "diagram" (shot: one generated-picture shot inside a scene, 3-9 s whose words are information a picture cannot show; mode: "over" a paper panel on the picture, or "full" the diagram replaces the picture; sections: 1-4 in spoken order, each with word = the spoken word it lands on) shows spoken facts as a diagram: "chip" (text: 1-6 spoken words; tone: soft|hot), "icons" or "flow" (items: 2-3 [{text: 1-3 spoken words, concept: the thing in plain words, word}]; flow draws icon -> icon), "headcount" (total, lost: spoken numbers; lost_word), "counter" (value: a spoken number; unit: 1-3 spoken words; from), "stamp" (text: 1-3 spoken words), "versus" (left, right: 1-3 spoken words each, the two sides of a choice or a conflict, each landing on its word), "ladder" (items: 2-5 [{text: 1-3 spoken words, word}] in spoken order, top first; mark: the text of the one rung the story is about) for ranks, classes or steps, "bars" (items: 2-3 [{text: 1-3 spoken words, value: a spoken number}] of ONE measure, drawn to scale; unit: 1-2 spoken words) for one number against another, "span" (from, to: two spoken years) for how long something took; when the shot asks what came next, to "?" (from: a spoken year, optional via: a later spoken year) ends the line on an open question mark, "questions" (items: 2-4 [{text: 1-3 spoken words, concept, word}]) stacks the questions the narrator asks as cards, each with its icon and a red "?" -- an open loop for a hook or a turn, used once or twice a film at most; "?" marks need a question the narrator actually asks in the shot. Every word and number must be spoken in the shot; icons are found for you. Use where a count, a route or a list IS the story. Names on people are the annotate effect's. 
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
with effect, title (exact short spoken cue, unique in this shot), and at (four normalized
screen coordinates). Leave the parent title and at null. For one effect set layers null.
Use a distinct cue for each successive change, or the same cue for simultaneous events.
Measure the source and destination on this frame. Never copy example coordinates.
A path needs a documented journey. A crack needs a real break, not a forecast.
Use the dial as a time-lapse symbol only, never a precise historical instrument reading.
Avoid implying false quantities or inventing a transcript, document, cause or event.
No executable code, expressions, URLs, file paths or new renderer names.

During motion_review examine every tile. Compare the origin, scale, direction, endpoint
and spoken phrase. Reject an implausible or distracting result. Correct a misplaced
anchor only when the right position is visible. A correction must pass another review.

Reusable examples (adapt to the picture)
[
  {"name":"Pour and impact","layers":["water_pour","surface_ripples"],"use":"A liquid stream reaches a visible pool. Match the ripple centre to the landing point."},
  {"name":"Break and loss","layers":["ice_fracture","falling_debris"],"use":"An ice shelf fractures and the narration describes material falling off its edge."},
  {"name":"Delay","layers":["focus_ring","clock_turn"],"use":"Mark a failed part, then draw a time-lapse dial in clear space when the delay is named."},
  {"name":"Receding supply","layers":["level_fall","signal_light"],"use":"An explicit falling level and alarm on a rectangular tank with an existing indicator."},
  {"name":"Correspondence","layers":["focus_ring","ink_reveal"],"use":"Mark an envelope seal and write the spoken destination in the open margin."}
]
 No quota for any effect: use one where a moment needs it, and none where the picture already carries it. EXPLAINER CARDS the writer planned (scene, heading, rows, why, and whether it fits: a card stays on screen at most 16 s, so one whose rows are spoken further apart cannot be shown whole): [{"scene": 3, "heading": "Making penicillin", "rows": ["grow it", "filter it", "pull it out", "dry it"], "why": "its rows are spoken over 28 s; a card stays on screen at most 16 s", "fits": false, "fitting_rows": ["grow it", "filter it"]}]. Each shows its rows as they are spoken, beside the picture. You decide each card: keep it (a card that fits), fit_cards: the scene numbers of cards to show as only their fitting_rows (when that part still says something worth seeing), or drop_cards: the scene numbers of any to leave out (a card that does not fit and is not chosen in fit_cards is not shown). Say in your notes what you chose, as it will be. QUIET STRETCHES (scene, from, to seconds) where only the pictures play: [["scene-2-1", 0.5, 39.4], ["scene-3-1", 9.9, 53.6], ["scene-5-1", 0.5, 61.7], ["scene-6-1", 9.2, 49.7], ["scene-7-1", 0.5, 56.2], ["scene-8-1", 0.0, 30.9], ["scene-8-1", 35.8, 62.8]]. Information, not a task: a quiet stretch is often what the moment needs; add something only where it would help the viewer. PLANNED GRAPHICS (shot, kind): [["scene-3-1#1", "numbers"], ["scene-4-1#6", "compare"], ["scene-4-1#8", "numbers"], ["scene-5-1#6", "compare"], ["scene-6-1#8", "numbers"], ["scene-7-1#6", "numbers"], ["scene-8-1#7", "numbers"], ["scene-8-1#8", "numbers"], ["scene-8-1#11", "numbers"], ["scene-8-1#12", "numbers"]]. The shot cards cut and composed each of these shots so a graphic of that kind fits -- every word it needs is spoken inside the shot, and one side of the picture is calm. Where the edit has not already shown it, draw it now: a "diagram" (numbers: bars, counter, headcount; compare: versus; steps: ladder, icons, flow; time: span) or a "story" moment, on the side away from the people (side: left when they stand on the right). Yours to decide: where none fits its words, the picture stands alone. THE OPENING, where most viewers who leave a film leave: {"story_starts_at": 10.1, "seconds": 30.0, "first_thing_beyond_pictures_after": 0.5} (seconds; null means the whole opening is pictures and camera moves only). Information, not a task. WHAT THE WRITER SAYS EACH SCENE NEEDS TO BE SEEN (scene, job, the words, why): [{"job": "when", "words": "Oxford, February 1941", "why": "The film opens in the middle; the viewer needs the place and time to hold on to before it jumps back.", "scene": 1}, {"job": "how_much", "words": "two hundred milligrams, then a hundred more", "why": "The dose schedule shows how fast the drug was being used up.", "scene": 1}, {"job": "feeling", "words": "did not have enough of it", "why": "A held frame on the ward lets the threat of running out land before the jump back.", "scene": 1}, {"job": "when", "words": "London, 1928", "why": "Marks the jump back thirteen years from the Oxford ward.", "scene": 2}, {"job": "contrast", "words": "around the mould the bacteria had not grown", "why": "The clear ring beside normal growth is the whole discovery in one picture.", "scene": 2}, {"job": "what_it_said", "words": "His 1929 paper drew little attention", "why": "The real paper on screen shows the thing that sat forgotten for ten years.", "scene": 2}, {"job": "who", "words": "Ernst Chain showed the largely forgotten paper to his professor, Howard Florey", "why": "Names the two men who pick the story up again.", "scene": 2}, {"job": "who", "words": "Chain, Norman Heatley, Margaret Jennings, Edward Abraham, Ethel Florey", "why": "Puts faces to the team so the credit stays collective.", "scene": 3}, {"job": "how_much", "words": "a few hundred pounds", "why": "Shows how small the budget was for a job this size.", "scene": 3}, {"job": "how_it_worked", "words": "grow it, filter it, pull it out, dry it", "why": "Four steps that are hard to follow by ear alone.", "scene": 3}, {"job": "when", "words": "the twenty-fifth of May", "why": "The night of the test is the date the story turns on.", "scene": 4}, {"job": "contrast", "words": "all four untreated mice were dead. All four treated mice were still alive", "why": "Two groups side by side make the result unmistakable.", "scene": 4}, {"job": "how_much", "words": "three thousand times as much as a mouse", "why": "The scale gap is the new problem the film now has to solve.", "scene": 4}, {"job": "feeling", "words": "on the fifteenth of March he died", "why": "The loss needs silence and a held frame, not a graphic.", "scene": 5}, {"job": "contrast", "words": "Chain wanted to patent penicillin. Florey objected", "why": "Two positions side by side make the choice clear.", "scene": 5}, {"job": "who", "words": "two British drug companies", "why": "Shows who turned the team down at the moment they needed help.", "scene": 5}, {"job": "where", "words": "flew across the Atlantic", "why": "A route from Britain to Peoria shows how far the mould travelled, by air.", "scene": 6}, {"job": "how_it_worked", "words": "smeared the mould into their coat pockets", "why": "The strangest detail of the trip needs to be seen to be believed.", "scene": 6}, {"job": "how_much", "words": "raised the yield tenfold", "why": "A tenfold jump is the first real answer to the scarcity problem.", "scene": 6}, {"job": "when", "words": "March 1942", "why": "A year after Alexander's death, the viewer needs the jump in time.", "scene": 7}, {"job": "how_much", "words": "five and a half grams", "why": "The tiny amount is the whole stake of the scene.", "scene": 7}, {"job": "how_much", "words": "more than a hundred colonies per millilitre to one", "why": "The falling count shows the cure working.", "scene": 7}, {"job": "contrast", "words": "recovered penicillin had not been enough for Albert Alexander", "why": "Calls back to the policeman so the rescue lands against the earlier loss.", "scene": 7}, {"job": "how_it_worked", "words": "a cantaloupe sold in a Peoria fruit market", "why": "The everyday fruit behind the mass-produced drug is the scene's irony.", "scene": 8}, {"job": "how_much", "words": "fourteen tanks of a hundred and thirty thousand litres each", "why": "The tanks against the bedpans show how far production had come.", "scene": 8}, {"job": "how_much", "words": "twenty-one billion units in 1943 to one thousand six hundred and sixty-three bil", "why": "The leap in output is the answer to the film's scarcity question.", "scene": 8}, {"job": "how_much", "words": "a hundred and fifty of every thousand wounded", "why": "The number shows what the drug changed for soldiers.", "scene": 8}]. Strong evidence of where an effect helps and which kind (where: a map or place; when: a date; how_much: a number or a story moment; who: marks or a portrait; what_it_said: the document or quote; contrast: two pictures or a callback; feeling: NO graphic, the picture and the music). Strong evidence, not orders: show every moment they mark, and any other the words support. VISUAL STORYTELLING (the channel's, for both films): The film SHOWS its story, not only tells it. Look for every moment where the
viewer would see it better -- where are we, when, how much, who, what did it say, how did
it work, how do these two differ, what changed -- and show it as it is said. Most scenes
hold several such moments; minutes of pictures with nothing to see but a slow move lose
the viewer. Use the whole toolbox: maps and routes, dates and stamps, numbers and
counters, names on faces, documents read on screen, cards for steps and lists, story
moments, contrasts side by side, real archive photographs wherever one fits.
- Picture first: real archive pictures and generated pictures, each moving with meaning,
  carry the film. A graphic sits over the picture or beside it as an inset; it takes the
  whole screen only for what cannot be pictured (a route, a chart, a mechanism).
- Every effect hangs on words spoken at that moment or a verified fact, and shows what
  they say: never a graphic for its own sake. One graphic on screen at a time; effects
  that work together on one shot (a move, a name, a sound) combine. No quota either way:
  the narration decides, and a richly shown film is the aim.
- Combine, do not stack: a journey that lands on the real photo of the place; a number
  beside the people it counts; the camera reading a real document as its words are said.
- Every word on screen is spoken or verified; doubt stays visible.
- Feeling belongs to the picture, the camera, the music and silence: never decorate grief,
  courage or loss with a graphic.
- Taste guidance in an ask (how long a picture holds, how far apart graphics sit, how
  often a move repeats) is a brief, not law: where the film is better for breaking it,
  break it and say why in your reason. What code checks is not taste: words on screen,
  verified archive, and any limit an ask states as fixed.
Which effects do which job:
- where: journey_map (a vehicle travels the route when the words say how), place_locator, a place-and-date stamp, a map in a story moment
- when: a year callout or story-moment year, a stamp, card_timeline, photo_wall, time_passage
- how_much: a number callout or counting story moment, figures, quantity_change, data_chart
- who: archive_label, annotate, marks, spotlight, isolate, relationship_map
- what_it_said: living_document, archive_focus, loupe, evidence, quote_typography, handwritten_note, typed_record
- how_it_worked: an explainer card or step list, mechanism_reveal, progressive_annotation
- contrast: meanwhile (two pictures side by side), visual_callback, a cut on a matching shape
- feeling: no graphic: a slow push, a held frame, a dissolve, silence_beat, peak_hold, drain Choose only offered opening, reveal and handover designs. If nothing in the library fits, keep the plain treatment. Return {"changes": [{"shot": "scene-1-1#0", "move": null, "transition": null, "at": null, "into": null, "direction": null, "custom": null, "reason": "..."}], "retakes": [{"shot": "scene-2-1#4", "note": "..."}], "intro": {"opening": null, "reveal": null}, "effects": [], "animations": [], "ready": true}. No changes and no retakes is a fine answer.
SHOTS FILE: /tmp/video-output/runs/20261223T033406Z-0f1004fa0b01/final-cut-shots.json
EFFECTS CATALOGUE: /tmp/video-output/runs/20261223T033406Z-0f1004fa0b01/effects-catalogue.json
SCREENING: the attached sheets show one frame of every shot as it will render, in order, with its camera move, grade, graphics, cards and atmosphere on it, labelled with its shot id and the film time. This is the film as a viewer meets it; look at it before you decide. What a look can catch: a run of shots that look alike (same size, same place, same colour) where the eye gets nothing new; a graphic or card covering a face or the very thing the words are about; words on screen too small or lost against the picture; an atmosphere or a look that fights its picture; a picture that does not show what its words say. Fix what you find with the choices this ask already gives you; a shot that looks right needs nothing. (Read the sheets first.)
SCREENING SHEETS: /tmp/video-output/runs/20261223T033406Z-0f1004fa0b01/screening/screening-1.jpg, /tmp/video-output/runs/20261223T033406Z-0f1004fa0b01/screening/screening-2.jpg, /tmp/video-output/runs/20261223T033406Z-0f1004fa0b01/screening/screening-3.jpg
