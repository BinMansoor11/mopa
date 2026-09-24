# Markdown Cheat Sheet

## Headings

`#` — Creates a main heading.

Example:

```md
# React Native
```

`##` — Creates a level-2 heading / subheading.

Example:

```md
## Navigation
```

`###` — Creates a level-3 heading.

Example:

```md
### Stack Navigation
```

You can go up to `######`.

---

## Text Formatting

`**text**` — Makes text **bold**.

Example:

```md
**Important**
```

`*text*` — Makes text *italic*.

Example:

```md
*Note this carefully*
```

`***text***` — Makes text ***bold and italic***.

Example:

```md
***Very Important***
```

`~~text~~` — Strikes through text.

Example:

```md
~~Old information~~
```

---

## Lists

`-` — Creates a bullet point.

Example:

```md
- React
- Next.js
- React Native
```

`  -` — Creates a nested bullet point.

Example:

```md
- React
  - Components
  - Hooks
  - Props
```

`1.` — Creates a numbered list.

Example:

```md
1. Learn JavaScript
2. Learn React
3. Learn Next.js
```

`  1.` — Creates a nested numbered list.

Example:

```md
1. JavaScript
   1. Variables
   2. Functions
2. React
   1. Components
   2. Hooks
```

---

## Checklists

`- [ ]` — Creates an unchecked checkbox.

Example:

```md
- [ ] Learn React Native
```

`- [x]` — Creates a checked checkbox.

Example:

```md
- [x] Learn JavaScript
```

You can combine them with nested lists:

```md
- [ ] React Native
  - [x] Components
  - [x] Navigation
  - [ ] Animations
```

---

## Links

`[text](url)` — Creates a clickable link.

Example:

```md
[React Documentation](https://react.dev)
```

`<url>` — Creates a clickable URL.

Example:

```md
<https://react.dev>
```

---

## Images

`![description](url)` — Displays an image.

Example:

```md
![React Logo](https://example.com/react.png)
```

The text inside `[]` is the image description (alt text).

---

## Code

`` `code` `` — Displays inline code.

Example:

```md
Use `useState` to manage local state.
```

Result:

Use `useState` to manage local state.

Three backticks — Creates a code block.

Example:

````md
```javascript
const name = "Talha";
console.log(name);
```
````

You can specify the programming language:

````md
```javascript
// JavaScript
```

```typescript
// TypeScript
```

```tsx
// React / TSX
```

```bash
# Terminal
```

```json
{
  "name": "example"
}
```
````

---

## Quotes

`>` — Creates a blockquote.

Example:

```md
> This is an important concept.
```

Multiple `>` — Creates nested quotes.

Example:

```md
> Main point
>
> > Additional point
```

---

## Horizontal Line

`---` — Creates a horizontal separator.

Example:

```md
---
```

Useful for separating sections:

```md
## JavaScript

JavaScript notes...

---

## React

React notes...
```

---

## Tables

`|` — Separates columns in a table.

Example:

```md
| Feature | React | Vue |
|---------|-------|-----|
| Language | JS | JS |
| Type | Library | Framework |
```

Result:

| Feature  | React   | Vue       |
| -------- | ------- | --------- |
| Language | JS      | JS        |
| Type     | Library | Framework |

---

## Table Alignment

`:---` — Left-aligns a column.

`---:` — Right-aligns a column.

`:---:` — Center-aligns a column.

Example:

```md
| Name | Age | Role |
|:-----|----:|:----:|
| Talha | 28 | Developer |
```

---

## Escape Characters

`\` — Prevents Markdown from interpreting a special character.

Example:

```md
\*This is not italic\*
```

Normally:

```md
*This is italic*
```

---

## Line Breaks

Two spaces at the end of a line — Creates a line break.

Example:

```md
First line  
Second line
```

Alternatively, you can usually use `<br>`:

```md
First line<br>
Second line
```

---

## Paragraphs

A blank line — Creates a new paragraph.

Example:

```md
This is the first paragraph.

This is the second paragraph.
```

---

## Inline HTML

`<u>` — Underlines text in renderers that support HTML.

Example:

```md
<u>Underlined text</u>
```

`<br>` — Forces a line break.

Example:

```md
First line<br>
Second line
```

`<sub>` — Creates subscript.

Example:

```md
H<sub>2</sub>O
```

`<sup>` — Creates superscript.

Example:

```md
x<sup>2</sup>
```

HTML support depends on the Markdown renderer.

---

## Comments

`<!-- -->` — Adds a comment that normally doesn't appear in the rendered Markdown.

Example:

```md
<!-- Remember to review this section -->
```

Useful for leaving notes to yourself.

---

## Footnotes

`[^1]` — References a footnote.

Example:

```md
React was created at Facebook.[^1]

[^1]: React was released publicly in 2013.
```

Support depends on the Markdown renderer.

---

# Quick Reference

````text
# Heading             → Main heading
## Heading            → Subheading
### Heading           → Level-3 heading

**text**              → Bold
*text*                → Italic
***text***            → Bold + italic
~~text~~              → Strikethrough

- item                → Bullet
  - item              → Nested bullet

1. item               → Numbered list
   1. item            → Nested numbered list

- [ ] task            → Unchecked checkbox
- [x] task            → Checked checkbox

`code`                → Inline code

```language            → Code block
code
````

> quote               → Blockquote

---                   → Horizontal line

[text](url)           → Link
![alt](url)           → Image

| A | B |              → Table
|---|---|

*                    → Escape Markdown character

<!-- comment -->      → Hidden comment

```

For **your note-taking**, I'd focus on everything from **Headings → Lists → Checkboxes → Code → Links → Quotes → Tables**. That's enough to comfortably write technical notes without thinking about Markdown syntax constantly.
```

