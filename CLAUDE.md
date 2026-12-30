# Project Instructions — Da'wah Learning Library

## 1. Project Overview

This repository contains structured Islamic educational content, organized into courses and lessons.

The initial course is **Da'wah Essentials**, which currently contains 11 lessons. There are approximately 15 additional courses planned.

The repository is intended to be a long-term, content-rich learning library. Content accuracy, readability, consistency, and preservation of the original speaker's words are priorities.

## 2. Language Policy

- English is the only supported content language for now.
- Do not create Arabic or Urdu translations.
- Do not introduce multilingual directory structures, localization frameworks, translation manifests, or other internationalization tooling.
- Keep the architecture simple. Future translations can be considered if there is a genuine need.

## 3. Repository and Content Organization

- Each course has its own directory.
- All lessons belonging to a course are maintained in a single Markdown file.
- Do not create a separate Markdown file for every lesson unless explicitly requested.
- Keep course-specific learning materials, such as original PDF files, separate from the Markdown content.

Example structure:

```text
repository/
├── README.md
├── markdown.md                  (Markdown cheat sheet)
├── learning-material/
│   ├── 1. Dawah Essentials.pdf
│   └── ...
├── level-1/
│   └── Essentials-of-Dawah.md
├── level-2/
│   └── Importance-of-Muslim-Creed.md
└── ...
```

The root README should act as the repository landing page, linking to the available courses.

Each course's Markdown file should contain all its lessons in sequence.

## 4. Transcript Conversion — Highest Priority

The primary task is converting timestamped speech transcripts into clean Markdown lessons.

**Verbatim fidelity is more important than grammatical perfection or stylistic polish.**

### Remove timestamps

- Remove all timestamps.
- Preserve the original sequence of speech.
- Do not rearrange paragraphs or ideas.

### Preserve the speaker's wording

- Do not paraphrase, summarize, rewrite, or polish the speaker's words.
- Preserve original sentence structures, even when grammatically awkward.
- Retain meaningful repetitions and repeated expressions.
- Do not remove words simply because they sound redundant.
- Do not add explanations, transitions, or context.
- Do not shorten or omit spoken content.
- Do not make the speaker sound more articulate than they actually were.

### Correct only obvious transcription errors

Corrections are allowed only when the intended wording is unmistakable from the context.

Examples:

- `doubt on the streets` → `dawah on the streets`, when the context clearly refers to dawah.
- `taken jahada` → `taken Shahada`, when the context clearly refers to accepting Islam.

Other permitted corrections:

- Obvious spelling errors.
- Clear speech-to-text recognition errors.
- Incorrect capitalization.
- Punctuation.
- Clearly misrecognized Islamic terminology or names.

Do not guess at unclear phrases.

If a phrase is ambiguous:

- Retain the closest faithful transcription.
- Report it to the user in the chat, with its video time. Never add an `Items to Verify` section or other review notes to a lesson file.
- Do not replace it with a plausible interpretation just to make the sentence readable.

### Islamic terminology and religious quotations

Use consistent spelling and capitalization for Islamic terminology.

Examples include:

- Allah
- Quran
- Prophet Muhammad
- peace be upon him
- Dawah
- Shahada
- Jama'ah

For Quranic verses, hadith, and religious quotations:

- Preserve the wording provided in the transcript.
- Do not silently substitute a familiar Quran translation or hadith wording.
- Do not reconstruct missing words from memory.
- Do not alter quotations to make them grammatically smoother.
- Flag potentially inaccurate or incomplete quotations for verification.

### Markdown formatting

- Use `# Da'wah Essentials — Lesson One` as the lesson heading format.
- Preserve the lesson sequence.
- Use paragraphs to separate natural pauses and distinct thoughts.
- Use bullet points only when the speaker is clearly listing items or the spoken structure naturally calls for them.
- Add `##` subheadings wherever the topic changes, including at the start of each lesson. Keep them short and based on what the speaker says there.
- Use blockquotes for clearly identifiable quotations when appropriate.
- Do not add outlines, summaries, conclusions, or key takeaways.

### Final transcript verification

Before considering a transcript complete, compare the cleaned version with the original transcript sentence by sentence.

Verify that:

1. Every spoken sentence is retained.
2. Meaningful repetitions are preserved.
3. No wording was changed just to improve grammar.
4. Every correction addresses a clear transcription error.
5. Religious quotations were not silently rewritten.
6. No content was added, omitted, or reordered, except subheadings.

When uncertain, prioritize fidelity over fluency.

## 5. Lesson Heading and Navigation

Use consistent lesson headings.

Example:

```markdown
# Da'wah Essentials — Lesson One

# Da'wah Essentials — Lesson Two

# Da'wah Essentials — Lesson Three
```

Add a table of contents at the beginning of the course Markdown file.

Use GitHub-compatible heading anchors.

Example:

```markdown
## Table of Contents

1. [Lesson One](#dawah-essentials--lesson-one)
2. [Lesson Two](#dawah-essentials--lesson-two)
3. [Lesson Three](#dawah-essentials--lesson-three)
```

The anchor must match the actual heading. When a heading changes, update its link too. Do not invent lesson titles.

## 6. Linking Learning Materials

Use relative Markdown links for repository files, with spaces written as `%20`.

From `level-1/Essentials-of-Dawah.md`, link to the PDF using:

```markdown
[Course Book](../learning-material/1.%20Dawah%20Essentials.pdf)
```

Use relative paths rather than hardcoded GitHub URLs so links continue to work across branches and forks.

## 7. General Working Principles

- Keep changes minimal and focused.
- Preserve existing content and formatting conventions.
- Do not introduce unnecessary abstractions, dependencies, frameworks, or automation.
- Do not restructure the repository without a clear reason.
- Do not assume a transcript correction is valid without checking the original wording.
- Never claim a transcript is verbatim if substantive edits or unsupported guesses were made.
- When auditing existing lessons, distinguish between verified corrections, questionable interpretations, and unsupported editorial changes.
- If the original transcript is unavailable, explicitly state that a full comparison cannot be performed. Never reconstruct original wording from memory.

## 8. Priority Order

When making decisions, follow this priority:

1. Accuracy of Islamic content and quotations.
2. Fidelity to the original speaker's words.
3. Completeness of the transcript.
4. Consistent Markdown formatting.
5. Readability.
6. Convenience and automation.

**Core principle: Preserve what was said, not what you think should have been said.**

## 9. Git Commits

- Never add `Co-Authored-By` lines, "Generated with Claude Code", or any other AI credit to commits or pull requests.
- Message format: `chore: short description` or `fix: short description`.
- Commit or push only when asked.
