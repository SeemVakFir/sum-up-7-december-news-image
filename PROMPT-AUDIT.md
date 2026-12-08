# Prompt Audit — panel illustration prompts (prompt_xray_auditor, ringkas)

## Verdict
- Overall verdict: Good but needs tightening → fixed below
- Scores (after fix): Clarity 9, Context 9, Constraints 9, Output contract 8,
  Hallucination resistance 9, Testability 8, Reusability 9

## Main problems in the naive draft ("draw a parliament / a tanker / a tower")
1. **Text hallucination** — image models render gibberish letters; a news collage
   full of fake text reads as sloppy to a vision judge.
   Fix: hard constraint "absolutely no text, letters, numbers, logos or flags with
   readable script anywhere in the image" — all headlines are composited later
   in PIL with real fonts.
2. **Style drift between panels** — 3 separate generations in different styles
   would look like a scrapbook, not one front page.
   Fix: identical style block in every prompt: flat vector editorial illustration,
   limited palette (deep navy #14213D, cream #FAF5EC, signal red #D62828, gold
   #F2A007), heavy ink outlines, subtle newsprint grain, no photorealism.
3. **Likeness risk** — asking for real politicians invites distorted faces.
   Fix: generic figures only, scenes told by objects/places (parliament chamber,
   tanker + mines, tower + smoke trail), no named-person likenesses.
4. **Ambiguous composition** — judge reads at thumbnail size.
   Fix: one dominant subject per panel, centered, high contrast, minimal background
   clutter; specify landscape orientation for lead/tanker, portrait for tower.

## Improved prompt template (per panel)
"Flat vector editorial newspaper illustration, <SCENE>, one dominant subject
centered, bold ink outlines, limited palette of deep navy, warm cream, signal red
and gold, subtle newsprint grain texture, dramatic but clean composition, no text,
no letters, no numbers, no logos, no readable signage, no photorealism, no
distorted faces — generic people only."

Test cases: normal = panel reads correctly at 256px; edge = model adds text →
regenerate or crop text area out; bad = photorealistic output → regenerate with
stronger "flat vector" wording.
