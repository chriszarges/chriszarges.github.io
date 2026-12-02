---
name: Christopher Zarges
description: Personal site of an IT student, drawn as a rack elevation on drafting-white paper.
colors:
  drafting-paper: "#f6f7f5"
  line-ink: "#16191d"
  pencil-gray: "#50565c"
  hairline-rule: "#cfd4cd"
  mounting-hole: "#aab1a9"
  drawing-blue: "#2f5fd0"
  drawing-blue-deep: "#2249a8"
  text-on-blue: "#ffffff"
  photo-ground: "#eceee9"
  dark-ink-ground: "#121518"
  dark-line: "#e4e7e2"
  dark-pencil: "#a3aaa4"
  dark-rule: "#2e3438"
  dark-hole: "#556058"
  dark-blue: "#8aa6f5"
  dark-blue-deep: "#a9bef8"
  dark-on-blue: "#121518"
  dark-photo-ground: "#1c2024"
typography:
  display:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2.75rem, 7.2vw, 5.75rem)"
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: "-0.035em"
    fontVariation: "'wdth' 112"
  headline:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.375rem, 2.6vw, 1.875rem)"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.015em"
  title-lead:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.625rem, 3vw, 2.25rem)"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: "'tnum'"
  caption:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.4
  label:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 700
    letterSpacing: "0.1em"
    fontVariation: "'wdth' 87.5"
  unit-count:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 600
    letterSpacing: "0.06em"
rounded:
  none: "0px"
spacing:
  rack-unit: "1.75rem"
  half-unit: "0.875rem"
  rail: "20px"
  rail-phone: "12px"
  label-column: "176px"
  label-column-tablet: "132px"
  label-strip-phone: "30px"
  label-inset: "20px"
  body-inset: "40px"
  body-inset-tablet: "28px"
  body-inset-phone: "16px"
components:
  button-primary:
    backgroundColor: "{colors.drawing-blue}"
    textColor: "{colors.text-on-blue}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "12px 22px"
  button-primary-hover:
    backgroundColor: "{colors.drawing-blue-deep}"
    textColor: "{colors.text-on-blue}"
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.line-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "8px 14px"
  button-outline-hover:
    backgroundColor: "{colors.line-ink}"
    textColor: "{colors.drafting-paper}"
  nav-link:
    textColor: "{colors.pencil-gray}"
    typography: "{typography.label}"
  nav-link-hover:
    textColor: "{colors.drawing-blue}"
  unit-label:
    textColor: "{colors.line-ink}"
    typography: "{typography.label}"
    width: "{spacing.label-column}"
    padding: "1.75rem 20px"
  figure-cell:
    textColor: "{colors.line-ink}"
    typography: "{typography.caption}"
    padding: "14px 20px"
  photo-frame:
    backgroundColor: "{colors.photo-ground}"
    rounded: "{rounded.none}"
---

# Design System: Christopher Zarges

## Overview

**Creative North Star: "The Rack Elevation"**

The page is a technical drawing of an equipment rack. Two rails with square mounting holes run the full height at both edges, and every section is a device mounted between them in its own labelled slot. Each slot carries its plain name in tracked caps in a left label column, with its real height in rack units beneath it ("STORY 24U"). Ink rules separate devices, and hairline gray rules divide things inside a device. Nothing floats, nothing is boxed as a card, and nothing casts a shadow.

The material is drafting-white paper, black line ink and one drawing blue. Blue marks only what a draftsman would mark: links, the primary action, the current job, focus, and one stressed word in the headline. Everything is one family, Archivo, used across its width axis: wide and heavy for the name, condensed and tracked for labels, normal width for reading. Density is calm and organized: generous unit-based vertical rhythm, long readable measures, numbers set tabular.

Dark scheme is the same drawing on an ink ground, with the same lines, holes and rules inverted in value. It is not a different mood. The world refuses the dark dev-portfolio hero with a card grid, and the cream editorial blog.

**Key Characteristics:**
- Two full-height rack rails with three square mounting holes per unit and a tick line at each unit.
- Sections are slots: label column left, content right, ink rule between slots.
- Every vertical gap is a multiple or half of one rack unit (1U = 1.75rem), and each slot is snapped to whole units.
- One family (Archivo, self-hosted variable, roman and italic), width axis does the role work.
- One accent (drawing blue). Square corners everywhere. No cards, no shadows, no icons.

## Colors

A drafting palette: near-white paper, near-black ink, two grays for pencil and rules, and a single drawing blue.

### Primary
- **Drawing Blue** (drawing-blue): links' underline color, link hover, the "Email me" button, the current-job marker, the stressed word in the headline, text selection and the focus outline. Its deeper step (drawing-blue-deep) is the button hover only.
- **Text on Blue** (text-on-blue, CSS `--on-blue`): the only text color set on a blue ground: the primary button label (rest and hover) and selected text. White in light scheme; dark-on-blue in dark scheme.

### Neutral
- **Drafting Paper** (drafting-paper): the page ground in light scheme.
- **Line Ink** (line-ink): all text of record, the rack borders, the rules between slots, the photo frame, and the outline button.
- **Pencil Gray** (pencil-gray): secondary text: tagline, lede, dates, organizations, captions, nav links, unit counts, intro lines. Holds about 7:1 on paper.
- **Hairline Rule** (hairline-rule): rules inside a slot: label-column divider, between jobs, projects, certifications and figure cells.
- **Mounting Hole** (mounting-hole): the square hole outlines on the rails, list markers, the middot between project tags, scrollbar thumb.
- **Photo Ground** (photo-ground): the fill behind the headshot frame and the empty-frame placeholder.

### Dark scheme
Set by `prefers-color-scheme: dark`, swapping the same custom properties: dark-ink-ground for paper, dark-line for ink, dark-pencil, dark-rule, dark-hole, dark-blue and dark-blue-deep, dark-on-blue, dark-photo-ground. `--on-blue` flips to dark-on-blue, so text on the blue button and selection reads dark on the light dark-scheme blue. No component overrides its color per scheme; the token does it.

### Named Rules
**The One Drawing Blue Rule.** Blue is the only hue on the page. It marks links, the primary action, the current job, focus and at most one stressed word. It never fills a panel or tints a background.

**The Two Weights of Line Rule.** Line Ink draws the structure (rack edges, slot boundaries, frames, the figures row top). Hairline Rule divides content inside a slot. Never swap them.

## Typography

**Display Font:** Archivo (self-hosted variable, weight 100 to 900, width 62% to 125%), with Helvetica Neue, Arial, sans-serif
**Body Font:** Archivo, same file
**Label Font:** Archivo at 87.5% width

**Character:** One grotesque doing every job through its width and weight axes, like the lettering on a drawing sheet: wide and heavy for the title block, condensed tracked caps for callouts, plain for notes.

### Hierarchy
- **Display** (800, clamp 2.75rem to 5.75rem, 0.95, width 112%): the name in the top slot only. On phones 2.125rem at normal width.
- **Headline** (600, clamp 1.375rem to 1.875rem, 1.4, max 30ch): the one-sentence pitch under the name; a single stressed word may take blue, never italic.
- **Title Lead** (800, clamp 1.625rem to 2.25rem, max 22ch): the opening title of a slot's prose.
- **Title** (700, 1.375rem; 1.25rem for project names, 1.125rem for column heads): job titles, project names, column heads.
- **Body** (400, 1.0625rem, 1.6, tabular figures): reading text, measures 60 to 70ch.
- **Caption** (400, 0.875rem): dates, project kind and language, figure captions, definition terms.
- **Label** (700, 0.8125rem, 0.1em tracking, uppercase, 87.5% width): slot names, tagline, skill group heads, "Carries over", the Copy button. Nav links use the same shape at weight 600 and 0.08em.
- **Unit Count** (600, 0.75rem, 0.06em): the "24U" under each slot name.
- **Contact email** (800, clamp 1.375rem to 2.75rem, -0.025em, 2px underline): the largest thing in the contact slot.
- **Pull quote** (500 italic, 1.25rem, 1.4, max 46ch): the one quote, under an ink rule.

### Named Rules
**The One Family Rule.** Archivo only. Roles come from width, weight and case, never from a second typeface or a monospace.

**The Tabular Rule.** Numbers are set with tabular figures site-wide so dates, figures and unit counts align.

## Layout

The page is one centered rack, max 1200px, bordered left and right in Line Ink. The rails are its inline padding (20px, 12px on phones), painted with a repeating tile one rack unit tall: a short ink tick at the top and three 5px square holes. Every direct child of the rack is itself bordered in ink at the inside edge of the rails.

Each section is a slot: a two-column grid of label column (176px; 132px under 900px) and content. The label column holds a sticky plate (sticky at top 1U) with the slot name and its unit count, and a hairline divider on its right. Content is inset 40px (28px under 900px, 16px on phones), with 1U top padding and 2.5U bottom padding. Slots are separated by an ink rule.

Vertical rhythm is the rack unit: gaps are 1U or 0.5U (margins between headline, lede, actions, prose paragraphs, list blocks). Rows inside a slot (jobs, projects) are separated by 1U padding and a hairline. Two-column inner rows (jobs, projects) use a 150px meta column and a 24px gap.

The top slot is the hero: photo (4:5, in the label column) beside the intro, then a full-width figures row under an ink rule: four cells, value plus caption inline, divided by hairlines. Under 900px the figures go 2 by 2 and skill columns go from three to two.

Under 640px: the label column becomes a 30px strip with the slot name and count set vertically (`writing-mode: vertical-rl`); the hero places an 84px photo beside the name and stacks the rest full width; figures stack one per row; jobs and projects collapse to one column; the nav drops the brand and two links and does not wrap.

### Named Rules
**The Whole Units Rule.** Every slot (and the nav) is stretched to a whole number of rack units by site.js, so each bottom rule lands on a rail tick and the label shows the true count. New sections must be `.unit` slots so they snap.

## Elevation & Depth

Flat. There are no shadows anywhere. Depth is conveyed only by line weight: ink rules for structure, hairlines for subdivision, and the rails framing the whole. Hover states change color or fill, never lift.

### Named Rules
**The Drawn, Not Stacked Rule.** If something needs separating, draw a line. No shadows, no tinted panels, no layering.

## Shapes

Square corners on everything (0px): buttons, photo frame, focus outline, rail holes, the current-job marker. Borders are 1px solid; the contact email underline is the one 2px line. The recurring geometric marks are squares: rail holes, the 9px blue "Now" square, square list markers in Mounting Hole gray. The empty photo placeholder is a framed rectangle with a drawn diagonal cross, the drafting convention for "image goes here".

## Components

### Buttons
- **Shape:** square (0px), 1px border.
- **Primary ("Email me"):** solid Drawing Blue, Text on Blue (`--on-blue`) at 700, padding 12px 22px. One per page, in the hero.
- **Hover / Focus:** fill and border go to the deeper blue, text stays Text on Blue; focus is the global 2px blue outline offset 3px.
- **Outline ("Copy"):** transparent with 1px Line Ink border, label type, padding 8px 14px. Hover inverts to ink fill with paper text. Text changes to "Copied" or "Selected" for 2s.
- **Secondary actions** (LinkedIn, GitHub) are plain text links at 600, not buttons.

### Links
Inherit text color, 1px underline in Drawing Blue offset 0.2em; hover turns the text blue.

### Selection
Selected text sits on Drawing Blue in Text on Blue (`--on-blue`), in both schemes.

### Navigation
A single top line inside the rack: name (800, 1.125rem) left, section links right in pencil-gray tracked caps at 87.5% width. Hover is blue. On phones the name hides and the list holds to one row.

### Rack Slot (signature)
Label column with sticky plate (slot name in label type, unit count beneath in Unit Count type, filled by site.js), hairline divider, content to the right, ink rule below. On phones the plate turns vertical in a 30px strip.

### Figures Row
Four cells across the hero's foot: value in 800 at 1.375rem, caption in pencil-gray caption type beside it on the same baseline. Hairline dividers between cells. A legend row, not big-number tiles.

### Job Row
Meta column (dates in caption type, plus a blue 9px square and bold "Now" for the current role) beside title, organization, square-bulleted points, and a "Carries over" line: label-type "CARRIES OVER" in ink followed by IT terms in pencil-gray.

### Project Row
Whole row is the link. Meta column (kind, language) beside name, description and tags separated by gray middots. Hover underlines the name in blue. The trailing "Up next" row is unlinked with a muted name.

### Definition and Cert Lists
Education as a two-column term/value list (terms in pencil-gray caption). Certifications as rows divided by hairlines, status right-aligned in small gray text.

## Do's and Don'ts

### Do:
- **Do** mount every new section as a slot with a plain name in the label column; let site.js snap it to whole units.
- **Do** space vertically in rack units (1.75rem) or half units.
- **Do** separate slots with Line Ink and divide inside a slot with Hairline Rule.
- **Do** set any text on a blue ground in `--on-blue` (text-on-blue / dark-on-blue), never a literal color.
- **Do** keep blue for links, the primary action, the current job, focus and one stressed word.
- **Do** use Archivo's width axis for roles: 112% for the name, 87.5% tracked caps for labels.
- **Do** keep the headshot near the top, framed square in 1px ink.
- **Do** keep the dark scheme as the same drawing on an ink ground, swapping only the custom properties.

### Don't:
- **Don't** use cards, panels, tinted boxes or rounded corners.
- **Don't** add shadows or hover lifts.
- **Don't** add decorative icons or icon fonts; the only marks are drawn squares (rail holes, the Now marker, list markers).
- **Don't** introduce a second font family or a monospace.
- **Don't** add a second accent hue or use blue as a background fill beyond the one primary button.
- **Don't** set figures as oversized stat tiles; they stay a value-plus-caption legend row.
- **Don't** put tracked-caps eyebrows above headings inside slots; the slot name lives in the label column only.
