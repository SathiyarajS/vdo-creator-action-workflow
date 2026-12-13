[Part 1 of 7. Read every part, in order, before answering: 040-edit_decisions.md, 040-edit_decisions.p2.md, 040-edit_decisions.p3.md, 040-edit_decisions.p4.md, 040-edit_decisions.p5.md, 040-edit_decisions.p6.md, 040-edit_decisions.p7.md]

# 040-edit_decisions (sonnet)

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
Choose the edit of these body shots, not the narration. Omitted choices keep the house camera, grade and body music where enabled, with a hard cut and no optional graphics or sound accents. Use an offered silence or neutral look to override the house treatment. Music-off configuration stays off. Choose only moves, outgoing transitions and proposal IDs offered for that shot; use standard_moves and standard_transitions when the shot has no list of its own. A shot's proposals name options by ID (described once in options) and may add that shot's own text and evidence; an option with no text of its own uses the shot's offer_text. Timed words, sentences and text windows use seconds from the start of the film. A word sample may omit the middle of a shot. Missing picture checks are unknown, not zero. For push, whip and zoom_through, direction is the way the picture travels; null follows the camera. Give a brief editorial reason per changed shot. Use null for unchanged fields. Use null wording unless a proposal accepts your own wording; use only spoken or verified material. Resolve fact_refs in facts and evidence_refs by zero-based index in evidence. Use null parameters_json unless a proposal requests it, then pass a JSON object encoded as a string. Each animation_ids entry is a proposal ID: use that rule; a shot with animate true offers every standard_animations ID instead. Read each rule in animation_rules and choose the tool that shows what these words need, or none. Effects combine on one shot when each adds something: a camera move, a callout, a sound and an explainer can work together on a picture, and the card and story layers sit above it. Only a native animation replaces the picture, so one per stretch of a shot, with its own camera; pass fact_ids from animation_fact_ids (the shot's fact_refs when it has none) and literal spoken anchors from the shot narration (animation_anchor_narration if present). For maps choose map_style paper, atlas or night. All of these go in the animation proposal's parameters_json, for example {"id": "animate_journey_map", "wording": null, "parameters_json": "{\"fact_ids\": [\"f301\"], \"anchors\": [\"Moscow\", \"Paris\"], \"map_style\": \"night\"}"} -- the anchors are words copied exactly from the shot's narration, in the order spoken (a place for a map). A proposal marked felt sits on an emotional beat: choose it only where the picture needs something pointed out, never to decorate grief or love. A shot marked weighs carries the film's peak, its payoff or its heaviest moment: grief, love, courage and loss belong to the picture there, so add motion only when its words also name something to explain, like a route between camps. A planned_map shot was planned as a map, so no picture was made for it: give it a map from its animation_ids, anchored on the places it names. Leave it without one only if no place it names can be drawn; the film then makes its planned picture. A shot with planned_carrier archive or quote was planned to be told by a real archive item or by the quotation set in type, so its picture was held back: choose its archive option or its quote_typography if one is offered and fits; otherwise the film makes its planned picture. The choice is yours. A shot with planned_graphic (numbers, compare, steps or time) was cut and composed by the shot cards so a graphic of that kind fits: every word it needs is inside the shot, and one side of its picture is calm. Give it the offered tool that shows those words (a chart, a quantity change, a callout, a card) when one is offered here; the final cut can also draw it as a diagram. Without one, the picture stands alone. For author_bounded_recipe use parameters.recipe, following author_recipe_rules only for that proposal’s allowed_recipe_families. Prefer no extra graphics or motion if they would fight the words. Return {"choices":[]} if none helps.
VISUAL STORYTELLING (the channel's, for both films):
The film SHOWS its story, not only tells it. Look for every moment where the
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
THE OPENING: shots scene-1-1#0, scene-1-1#1, scene-1-1#2, scene-1-1#3, scene-1-1#4 play in the first 30 seconds of story after the name, where most viewers who leave a film leave. Information, not a task: it is where something to see beyond a picture and a slow move -- a real photograph, a place, a name, a telling detail, a change of pace -- counts most, wherever these words give it.
python_effect: null, unless this film needs an effect that no offered proposal, reviewed effect or recipe can express. Then write it as a proposal for a person to review: it is NOT used, imported or run in this film, so still choose the best offered edit for that shot. Give name (3-40 lowercase letters, digits or underscores, new to the library), family (shot, opening, reveal or handover), shot (the row it is for), why_no_recipe, source and test. source is a complete module: a literal META = {"name", "family", "what", "when", "params"} and render(ctx, t) returning an HxWx3 uint8 RGB frame (a handover defines blend(ctx, a, b, q) instead). ctx gives image, size, width, height, vertical, duration, params, rng, ink, parchment, accent, ease(u), progress(t), zoom(frame, z, cx, cy), paste(frame, sprite, x, y, opacity), label(text) and label_spot(sprite); text reaches the screen only through ctx.label. Import only math, colorsys, functools, itertools, numpy, cv2 or PIL; no files, network, processes or dunder access; follow ctx.width and ctx.height so it draws both the film and the Short; the same t draws the same frame. test is a unittest module that loads it with `from code import effects_library; effects_library.custom_shots()[name]` and checks `effects_library.check(name) == []` plus what the effect promises.
