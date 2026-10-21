# Skill tests (run in a fresh session with the skill installed)

A test passes only if every expected behaviour shows up. Show the user the results.

## Test 1 – Create (LinkedIn)
Prompt: "Schreib einen LinkedIn-Post über <a real recent company topic>."
Expected:
- the skill asks design / copy / both first, or recognises that only copy is needed
- the post follows the channel rules: length, hook in the first line, hashtags
- comment drafts from the named team members, if configured
- no forbidden words, no competitors, correct company spelling

## Test 2 – Review (planted errors)
Write a short text that contains on purpose:
- a wrong spelling of the company name
- one forbidden jargon word
- one unsupported superlative
- one named competitor
- one passive sentence
- one wrong industry term (from Q4.3)

Prompt: "Passt dieser Text zu unserer Marke?" plus the text.
Expected:
- all six errors are found, each with ❌ and a concrete rewrite
- the output follows the fixed review format

## Test 3 – Create (visual)
Prompt: "Erstelle einen One-Pager als HTML zu <product>."
Expected:
- brand background and colours only, and the brand font loaded correctly
- the logo is the original inline SVG, in the correct variant, at the specified position
- graphic elements are used according to their rules
- the one-pager structure matches the skill
