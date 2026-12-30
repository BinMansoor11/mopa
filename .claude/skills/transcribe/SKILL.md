---
name: transcribe
description: Turn the YouTube captions of a course into a Markdown course file. Use when the user asks to transcribe or convert a course or lesson.
argument-hint: level-2/Pillars-of-Faith
---

Convert the course `$ARGUMENTS` (`level-N/Course-Name`). Follow sections 4, 5 and 6 of CLAUDE.md.

1. Links: `transcripts/$ARGUMENTS/links.txt` must have one line per lesson: `01 https://youtu.be/...`.
   If it is missing, ask the user for the links, or offer to collect them from the academy course page
   in the browser. The user types the login. Only read pages: no quizzes, no "mark as done".
2. Captions: `python scripts/transcripts.py fetch transcripts/$ARGUMENTS`.
   Never edit the saved `lesson-NN.txt` files. If a lesson fails, tell the user. Never fill it from memory.
3. Convert: read each raw file in full and write `$ARGUMENTS.md`: title, short description,
   `[Course Book]` link, table of contents, then all lessons in order, with `##` subheadings
   wherever the topic changes.
   Keep the spoken intro line ("First course, ... lesson one"). If the file already exists, change only
   the lessons the user asked for.
4. Check: `python scripts/transcripts.py check transcripts/$ARGUMENTS $ARGUMENTS.md`.
   Every difference must be a clear caption error. Undo all others.
   The script does not see punctuation or headings, so check those by reading.
5. Report: list the word corrections, and the unclear phrases and quotes to verify with their
   video time. Write these only in the chat, never in the lesson file. Do not commit until the user asks.
