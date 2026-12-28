# ELHAMI English — A Place to Begin

Personal static English reader by Khalid AlMater. No account, subscription, tracker or remote data collection. The existing header logo is unchanged. Published at https://elhame25.github.io/-elhame25.github.io/elhami-english/ .

## Foundation edition — 2026-12-28

A Place to Begin is an original eight-chapter story set in Riyadh. The text has 6,396 words using the reproducible Unicode word-token count in `foundation_edition.py`, including repeated words. Eleven paragraphs per chapter are presented two per page, giving 48 short reading pages. Word totals exclude chapter titles, glossary, grammar and exercises.

The reader connects finding a room and navigating Riyadh with practical commitments, customer requirements, delivery problems, budgeting and negotiating a trial for a reading space. Noura and her colleagues have competing needs and limits. New scenes develop those conflicts, including the cost of her own time and savings; customers and the building owner have their own reasons. The conclusion opens a later business-English book without treating a potential client as an already confirmed sale.

## Learning sequence

`Learning Path` presents all eight chapters with their actual outcomes, grammar and completion counts. The chapter sequence is reading, vocabulary, grammar, practice, recap and review. Detailed support lives in the relevant tabs rather than the library cover.

- **96 distinct focal words/expressions**, 12 per chapter. Each occurs in its introducing chapter and has a contextual Arabic meaning, new usage example, reusable collocation/pattern and an optional word-family/contrast note. All 96 have linked assessed items. Earlier focal expressions remain clickable when they recur in later chapters. Lookup is optional; no translation appears automatically under the prose.
- **8 story-based grammar focuses**, one per chapter. Each card contains one exact quotation from that chapter with its Arabic meaning, a compact form and a short contextual note. Read in Story opens the precise reading page. Practise Grammar starts two related questions; Build a Sentence offers one short construction task. General expansions and unrelated grammar checks were removed. The chapter focuses are have/has, have to, ask someone to, have/has checked, was/were + ing, could + verb, reduced by/to and be entitled to.
- **192 exercises**: 20 per chapter and 32 comprehensive transfer items. Of these, 20 are sentence-construction tasks with movable word choices, rather than four-option recognition. Other exercises cover meaning in context, gap filling, error correction, collocations and accurate practical replies. There are no character/plot-recall questions. Eleven later-chapter items deliberately retrieve earlier vocabulary in new situations.
- **Feedback and recap** show the correct construction and the relevant rule, then retain errors for review. Each chapter recap shows vocabulary patterns, structures, tested words and pending/wrong answers. Results distinguish first from latest answers, show sentence construction separately, and report assessed vocabulary independently of completed-chapter coverage. These are content-specific practice results, not an independently demonstrated proficiency certificate.

## Timing and progress

Lessons can be 30, 40 or 45 minutes, or a custom integer from 5 to 180. Start is explicit. Pause/resume/end controls and timestamp-based countdown persist across reload. A running timer includes elapsed wall time while the browser is closed unless paused. Expiry records a summary without submitting an exercise or blocking the reader. Up to 30 lesson summaries are kept locally.

The existing `elhami.reader.riyadh.language.v3` state key is retained. Reading position, saved words and completed-chapter flags are preserved. Unchanged vocabulary questions keep their first/latest responses. Changed questions carry the assessment revision story-focus-v1; their earlier responses are retained in answerHistory, and earlier final reports appear separately under Previous Practice. They do not count as answers to the replacement questions. Pending sessions involving changed questions are retained in sessionHistory instead of resuming against altered content. Current mini-practice and tile drafts still restore normally. Timed-lesson response counts include archived attempts, so moving a result into history does not reduce the lesson baseline. Earlier elhami.reader.riyadh.v2 and elhami.reader.v1 keys remain untouched. Timers use elhami.lesson.v1.

All progress belongs to the browser and can be lost if its storage is cleared. The shared URL is publicly reachable; noindex is not authentication.

## Reference and scope

This is an independently written reader targeting the second-stage progression, not an Oxford edition or a verified match to Oxford's complete 700-headword inventory. The publisher's public descriptions, level information and official sample inform the structural comparison; no full protected book text or copied Oxford exercises are included. London and Love Story have **not** been added.

- [Oxford Bookworms level guidance](https://www.oup.es/oxfordbookwormslibrary/): Stage 1 has 400 headwords; Stage 2 has 700. A level's headword inventory differs from the running word count or the number of new words learned from one book.
- [Oxford Bookworms overview](https://www.oupjapan.co.jp/en/gradedreaders/bookworms.shtml?language=en): Stage 2 average running word count is about 6,500.
- [Official Stage 2 sample](https://online.oupe.es/ELT/documents/Shakespearecompetition/bookworms-2-much-ado-about-nothing-sample-act.pdf): introduction, character/place support, glossary, activity sequence and stages/syntax guidance. No source prose or exercises were copied.
- [A Little Princess](https://www.oup.es/es/a-little-princess/): Stage 1, 5,840 running words.
- [Oxford catalogue](https://online.oupe.es/ELT/Flip-Books/ELT-catalogue-secondary-readers/files/assets/common/downloads/publication.pdf): The Year of Sharing, 6,390 running words.
- [Duolingo review principles](https://blog.duolingo.com/spaced-repetition-for-learning/): practice and retrieval; the local three-day review interval is a simple fixed rule, not a Duolingo adaptive model.

## Setting and figures

People, employers, rents, deposits, notices, booking rules and agreements are fictional. Basic city setting was checked against the [Saudi Press Agency](https://www.spa.gov.sa/w2269749), [Saudipedia historical-centre article](https://saudipedia.com/en/king-abdulaziz-historical-center) and [Al-Masmak entry](https://saudipedia.com/en/what-is-the-reason-for-naming-al-masmak-palace).

The example full workshop has 900 income minus 300 material costs = 600 contribution. Eight participants after cancellations give 600 income minus 200 material costs = 400 contribution. Month-one contributions are 400 from workshop + 400 repairs + 200 shop = 1,000, matching the fee 1,200 minus the 200 reduction for shared cleaning. Contribution after direct costs is distinguished from profit after all applicable costs. Invoice, receipt and outstanding balance are separate concepts.

## Source and checks

The root `index.html` is the built self-contained app. Maintainable files are in `source/`.

## Independent books and English navigation

The book is now titled **A Place to Begin**. Riyadh remains the setting, and Sami's place of origin is unspecified. The current cover uses an original illustration of the Riyadh skyline, including Kingdom Centre and Al Faisaliah. The earlier old-house proposal remains unused. The title is rendered as HTML over the artwork so it remains readable at different window sizes. The main ELHAMI logo is unchanged.

All navigation buttons, filters, study controls, word-saving controls, accordions and the footer are English. The footer reads `Prepared by Khalid AlMater`. Arabic remains available inside word meanings, grammar explanations, feedback and translation prompts. The redundant progress shortcut above the library was removed. A single fixed bottom navigation bar with icons is used at every window width; the alternate desktop header menu was removed. No descriptive marketing text was added to the book cover or library card.

Each actual book lives in its own `books/<book-id>/book.json`. `books/catalog.json` registers real books only. The build validates unique book IDs, progress keys and lesson keys. `catalog.js` selects the active book by its stable ID. Exercise IDs, bookmarks, saved vocabulary, first/latest answers, final reports and study sessions are scoped to that book. The existing first-book storage keys are retained so changing its title does not reset progress. Migration from the earlier Riyadh reader is restricted to this first book.

To add a book, create a separate book JSON file and register it in the catalog with new unique state/history keys. `build.py` embeds the catalog and its contents in the static app, validates each registered cover and copies it into the deployment output. No second book or placeholder course has been published. A test-only second book checks isolation, including identical exercise IDs across books.

The editorial pass adds a disagreement about the reading room's opening hours, gives Sami's sister a distinct voice, and replaces several stated lessons with actions and dialogue. The story is approximately 6,400 words, with the same chapter structure and linked vocabulary practice. Rebuild from a source checkout with:

```sh
python foundation_edition.py
python build.py
node verify.cjs
```

`base-language.json` is the previous language edition used by the deterministic first-book content generator. `story_focus.py` selects and validates the one-point grammar cards and aligns the question banks. It writes only `books/a-place-to-begin/book.json`; the manifest controls the independent books. `shell.html`, `catalog.js`, `lesson.js` and `app.js` are the current UI sources. The old one-time patch scripts are not part of this build.

`verify.cjs` exercises every learning view, complete assessment sessions and retries, answer preservation, all focal expressions and grammar links, all word-tile inventories, valid/invalid constructions, incomplete/duplicate submission protection, draft restore, older reports and reading progress, plus timer start/pause/resume/reload/expiry/end behavior. `learning-audit.json` records reproducible coverage and story encounters for each book and is regenerated by the build. Browser interaction also checked the pathway, grammar tab, optional highlights, saved earlier progress, correct and incorrect word-tile sequences, reload restoration and results.

Responsive cover/navigation verification covered 320, 390, 650, 651, 1024 and 1440 pixel viewports, including both sides of the previous menu breakpoint. The browser checks confirmed the skyline image loaded and remained visible, the icon navigation stayed fixed, and the document had no horizontal overflow at those widths. The existing main logo asset was not edited.

The focused-grammar checks also verify exact chapter quotation/page matches, no unrelated grammar in chapter/final drills, the two-question session and return to Grammar, legacy question/report/session retention without false credit, and source-page navigation. Browser QA confirmed the compact card on desktop/mobile, the exact story link, a complete mini-practice session, its result and Previous Practice history.
