# AI_USAGE.md

## Tools I used
- Claude : project blueprint, starter code

## Where AI helped
- It suggested keeping logic out of app.py so I could test it.
- Designed the project: the screen layout, the file structure, and the data folders (goals/ and logs/year/month/)
- Wrote the starter code for models.py, validation.py, storage.py, and app.py.
- Wrote about 30 tests across three test files.
- Wrote the CI workflow, plus drafts of the README and AGENTS.md.

## Where AI was wrong or misleading, and how I caught it
- I couldn't see the folder structure. The diagram AI gave looked like something that would appear in VS Code's Explorer, but it didn't match what I saw.
- The app crashed on first run with TypeError: 'bool' object is not callable. 
- AI named a variable "_ready", which Textual already uses internally, so the False value replaced Textual's own function.

## What I changed or wrote myself
- I renamed '_ready' to '_inputs_ready' in three places.
- I caught that my terminal search output looked wrapped, and  pasted it back, which let AI confirm the fix.
- I made sure to replace any lines of code that needed my personal GitHub information
- I reworded and rewrote parts of the README section after I ran a manual test to ensure proper setup and usage.

## What I would do differently next time
- Run generated code before trusting it, even when it looks right.
- Ask the AI to explain unfamiliar lines, such as a variable name, before pasting them in.
- Check my actual screen against the AI's description, and report differences early.