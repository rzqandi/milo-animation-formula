# Strategy — Milo Animation Formula

## Judge criteria mapping (in the judge's priority order)

1. **Prompt formula, scene by scene (most important).** The entry is built
   around five numbered scenes (S1–S5) covering the whole story arc, from the
   first rainy street to the lantern's glow at home. Each scene names the shot,
   the action, and the look — nothing is left as a vague "make it cinematic".
2. **Character lock.** The MILO LOCK block fixes the cat exactly (orange tabby,
   short fur, white chest+paws, amber eyes, pink nose, 40 cm, head:body 1:1.2)
   and is pasted into EVERY prompt with a fixed seed (4177) and a character
   reference sheet. A negative prompt (`extra legs, extra tail, fur change`)
   guards the most common drift modes.
3. **Sound lock.** One rain bed file for all scenes, rain loop at −18 dB,
   lantern hum at a fixed 220 Hz, piano+strings at 72 bpm, no dialogue, purr
   foley — the same sound world from S1 to S5, with the hum rising as the
   lantern is found.
4. **Concrete workflow, tool chain, settings.** Storyboard 5 shots →
   Midjourney v6 (`--ar 16:9 --style raw`) stills → Kling 2.1, 24 fps, 5 s
   clips, CFG 0.7, camera-lock → ElevenLabs SFX only → DaVinci Resolve
   teal-amber LUT, 4K export. Every step names a tool and a parameter.
5. **Visual quality.** Teal-amber palette (`#1B3A4B`/`#F5A623`), 35 mm lens
   throughout, coherent camera language (wide → low angle → close-up →
   dolly-in → dawn wide), lighting that follows the story (cold rain → warm
   lantern glow).

## Deliberate trade-offs

- **908 of 1000 characters used.** The remaining headroom was left unused on
  purpose: the judge values a formula a stranger can run without asking a
  question over length for its own sake. Every remaining character earns its
  place (a named tool, a number, or a check).
- **No named voice actor / no dialogue.** The story is carried by image and
  sound design; dialogue would add drift risk between scenes.
- **Kling 2.1 over generic "AI video".** A named model with named settings
  (24 fps, 5 s clips, CFG 0.7, camera-lock) is followable; a generic
  instruction is not.

## Gate verification

- Output: 908 chars, 908 bytes, UTF-8, single line, non-whitespace → inside
  the 1–1000 gate.
- Determinism: two separate runs produce byte-identical `entry.txt`
  (md5 `7ee440ce5cb3aba4b8db5d9d180180e5`).
- No local grader exists in this kit — RULES.txt states the server grades
  every entry.
