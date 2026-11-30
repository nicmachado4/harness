# Printed text mirrored or blank on signs in a three.js paper build

**Symptom (search words):** mirrored text, blank sign, flag text missing, canvas texture text flipped, font size 0 px

**Decisive fact:** Card lids render flipped vertically, so adding an extra 180 degree fix made the text mirror. Separately, a font size computed in shape units rounded to 0 px and drew nothing.

**What failed:** Trusting the code. Both bugs only showed in the rendered frame.

**Files:** skills/papercraft/SKILL.md

**Check:** Render each sign straight on at readable size and read it with your eyes before saying it is fixed.
