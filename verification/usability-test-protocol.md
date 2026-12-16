# Usability test protocol

Run this to find out whether people can actually use the manual. The structural checks prove that tasks have steps and results. Only a test with real transcribers shows that they can find a task, follow it, and trust it.

## Who and how many

- Five transcribers per round. Include at least two who use NVDA as their main screen reader.
- Mix experience: some who know BrailleBlaster well and some who do not.
- Each person works alone with an observer. The observer says nothing about where to look.

## Setup

- BrailleBlaster 3.3 on Windows with NVDA, and the manual open in a browser or as the text edition.
- The practice files from [Job recipes](../my-book/src/job-recipes.md#practice-files). No student work.
- A fresh copy of the practice files for each person.

## The five jobs

Give each job as a goal, not as steps, in this order.

1. Open the well-structured Word practice file and make a BRF of it.
2. Make a two-level nested list from the deep outline file, with the right margins.
3. Find the shortcut that turns math on and off, and use it.
4. A colleague says nothing comes out of the embosser. Find what to check first.
5. Add a running head and print page numbers to a multi-chapter file.

## What the observer records

For each job, on the results sheet (`usability-results-template.csv`):

- **Start page.** Where the person began: the search box, Find a task, a chapter, the cards, or headings.
- **Time to find.** Seconds from the end of the instruction to opening the page with the right task.
- **Time to finish.** Seconds to complete, or "gave up" after ten minutes.
- **Stalls.** Each place they stopped, went back, or said they were unsure, with the page and the step.
- **Errors.** Wrong steps taken because of the text, and what the text said.
- **Words they used.** The words they searched for or said aloud. Use these to improve [Also called](../my-book/src/find-a-task.md) lines.
- **Screen-reader problems.** Anything NVDA skipped, read badly or announced in a confusing order.
- **Ease rating.** One question after each job: "How easy was this?" from 1 (very hard) to 7 (very easy).

## Suggested targets

These are starting points, not validated standards. Adjust them after the first round.

- At least four of five people find the right task within 60 seconds.
- At least four of five finish each job without help.
- No job has the same stall for three or more people.

## After each round

1. List every stall and error, and count how many people hit each.
2. Fix the three worst, in the text, the "Also called" lines or the structure.
3. Add the words people used to the "Also called" lines and the search queries in `verification/search-queries.json`.
4. Record the round in `data/status.json` (the `live_test` field for the pages used) and in the CHANGELOG.
5. Run another round with five different people after the changes.

## Privacy

Use no real student work. Record people by a code, not by name, and keep the recordings and notes where your agency allows.
