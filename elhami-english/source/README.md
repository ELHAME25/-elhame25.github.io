# ELHAMI English — A Place to Begin

Personal static English reader prepared by Khalid AlMater. Published at https://elhame25.github.io/-elhame25.github.io/elhami-english/ . No accounts, subscriptions, trackers or remote collection of learner progress. The existing main logo and Riyadh skyline cover are unchanged.

## Original career story — 2026-12-29

Sami has completed a course in business administration and relocates from an unnamed town to Riyadh to look for work. His course is not assigned an invented degree level. The eight chapters connect finding accommodation and learning the city with voluntary coordination work, practical decisions, a failed bank interview, specific feedback, another interview and a customer-service trainee offer. The first rejection is not reversed; another bank assesses a separate application. Acceptance includes written terms and joining conditions, followed by supervised induction.

KAFD and the metro introduce the working city. At-Turaif in Diriyah connects preserving buildings with Noura's work repairing books. Boulevard City appears as an evening with Fahad, including enjoyment and observation of the people coordinating a busy place. Landmarks serve scenes rather than a sightseeing list. All people, businesses other than publicly named landmarks, meetings, job opportunities, rents and booking agreements are fictional. No actual bank is named or represented. Scenes are original and do not adapt a protected reader.

There are **7,304 running story words**, counted reproducibly by the Unicode word-token expression in `foundation_edition.py`. Titles, vocabulary, grammar and exercises are excluded. The eight chapters each have eleven paragraphs, presented two per page, giving 48 short reading pages. This independently written book targets a second-stage progression; its full lexical inventory has not been verified against Oxford's 700-headword inventory. It is not an Oxford edition. London and Love Story have not been included.

## Learning and assessment

- **128 focal words and expressions**, 16 per chapter. Each appears in its introducing chapter and has Arabic meaning, contextual guidance, an English example and a reusable pattern. Words remain clickable when they recur. Arabic is optional lookup support rather than a paragraph-by-paragraph translation. No old story translations are embedded as translations of the new text.
- **Eight short grammar focuses**, one per chapter, each evidenced by a verbatim quotation and a Read in Story link to the exact page. The focuses are have/has, have to, ask someone to, have/has checked, was/were + ing, could + verb, reduced by/to, and be entitled to. Later practice retrieves earlier structures too.
- **464 exercises**, including 54 per chapter and 32 comprehensive final items. Each chapter's Self-Assessment hub offers exactly two bilingual routes: Multiple Choice (36 items) and Build Sentences (18 items). There are **148 sentence builders** including four final items. Every one of the 128 focal expressions has contextual-meaning and productive-construction tasks. Existing contextual gap filling, collocations, correction and functional replies are retained. Two additional meaning-transfer questions per chapter teach distinctions such as book/book a place, application/phone application, experience/an experience, branch/tree branch and outstanding balance/outstanding service. No exercises test recall of where a character went or why a plot event occurred.
- **Eight-item rounds** prioritise unattempted items, then mistakes and less-practised items. Repeated rounds reach the whole bank. A saved round has one Continue control; other starts are disabled until it is completed, avoiding silent switching into a different exercise mode.
- **Feedback and retries** explain the selected incorrect option or first misplaced word and the relevant structure. Try Again reopens the item and preserves the first result. Show Answer explicitly reveals the solution; it does not award a correct answer. Words selected for construction are numbered and can be tapped back into the bank. Incomplete and duplicate submissions cannot score. Retry state and drafts survive reload.
- **Results** separate first-try success, corrected answers and unresolved items, with a retry route for first-attempt mistakes. Final reports use first responses in the round, so retry help does not inflate their score. My Progress retains global first/latest performance. Covered vocabulary is calculated from actual linked practice; an older completed chapter cannot award credit for the added terms. These are practice results, not a proficiency certificate.

## Narrative arithmetic

The initial rent comparison distinguishes monthly cost, upfront cash and commute. Nearer accommodation costs 1,400 plus a 700 deposit, leaving 3,900 from 6,000 savings; the cheaper room initially requires three months at 1,000 plus a 700 deposit. Neither option is declared universally cheaper or better.

The workshop test plans ten places at 100: income 1,000, materials 300 and room 700, giving zero cash profit. Noura's unpaid time is explicitly disclosed. Two refunds leave eight paid places: income 800, contribution after materials 500, room 700, loss 200, covered from her test reserve. A later monthly room proposal is separate: 1,200 reduced by 200 to 1,000, with time and cleaning still requiring attention. Invoice, receipt, unpaid balance, contribution and profit are kept distinct. Fictional booking entitlements are not presented as general legal or banking rules.

## Progress, independent books and timing

The existing first-book storage key `elhami.reader.riyadh.language.v3` is retained. All original twenty chapter question IDs and answer semantics remain stable. Added questions use new IDs. Prior story-focus revisions still retain older changed answers in `answerHistory`, reports in `reportHistory` and altered pending sessions in `sessionHistory`, rather than granting false scores. Already earned chapter completion and reading position remain available after expansion. Additional exercises and terms still require actual practice. Archived attempts remain in lesson baselines. Earlier `elhami.reader.riyadh.v2` and `elhami.reader.v1` keys are not overwritten.

Each real book has its own data file, progress key and lesson key registered in `books/catalog.json`. The build rejects duplicate IDs or shared keys. A test-only second book verifies isolation; no placeholder second book is published. The active book is selected by stable ID using `catalog.js`. A shared URL does not share local answers between devices. People using the same browser profile share that profile's progress. Clearing browser storage can remove it; there is no cloud sync or account. Noindex is not authentication.

Study sessions support 30, 40, 45 or custom 5–180 minutes, explicit start, pause, resume and end. Timestamp-based progress survives reload and browser closure unless paused. Expiry records a summary without submitting an exercise or blocking the story. Up to 30 lesson summaries are stored locally. First-book timers keep `elhami.lesson.v1`.

Primary navigation is English; assessment choices and retry controls have short Arabic translations as requested. Footer: Prepared by Khalid AlMater. A single fixed bottom icon navigation remains at every window width. The cover and main logo have not been edited.

## Reproducible source

Repository runtime: `elhami-english/index.html`. Maintainable source: `elhami-english/source/`.

```sh
python foundation_edition.py
python build.py
node verify.cjs
```

`base-language.json` supplies the preserved question bank. `foundation_edition.py` builds its vocabulary/assessment structures. `riyadh_story.py` supplies the original new narrative, job vocabulary and additional productive sentences. `story_focus.py` creates compact exact-source grammar cards and conservatively archives earlier changed questions. `practice_layer.py` adds meaning/production and specific feedback. `meaning_contrasts.py` adds context-dependent meaning transfer. `build.py` embeds the catalog, content, shell and JavaScript and generates `learning-audit.json`. Old one-off patch scripts are not part of this build.

`verify.cjs` checks every view, all highlighted terms against actual chapter text, both practice formats for every term, meaning contrasts, word-tile inventories, grammar evidence and source pages, full-bank round coverage, correct/incorrect/repeated/incomplete submissions, real retries and reload, first-versus-corrected scores, unchanged old answers, no unearned new vocabulary credit, older reports, book isolation, and all timer behaviour. Browser checks cover the bilingual hub, deliberate wrong answers and useful feedback, retry across reload, complete round results and numbered construction on desktop/mobile. The mobile layout and sentence builder have no document-width overflow.

## Structural and setting references

No protected source prose or exercises were copied. Publisher references concern public level guidance and format. Public place descriptions inform the setting, not the invented events.

- Oxford Bookworms level guidance: https://www.oup.es/oxfordbookwormslibrary/
- Oxford graded readers overview and average running counts: https://www.oupjapan.co.jp/en/gradedreaders/bookworms.shtml?language=en
- Official Stage 2 sample: https://online.oupe.es/ELT/documents/Shakespearecompetition/bookworms-2-much-ado-about-nothing-sample-act.pdf
- Diriyah, At-Turaif: https://www.diriyah.sa/en/places-to-go/at-turaif
- Diriyah, restored mud-brick setting: https://www.diriyah.sa/en/things-to-do/sightseeing/at-turaif-unesco-world-heritage-site
- Boulevard City official description: https://www.blvdcity.com/en/aboutus
- Riyadh Metro public project description: https://www.rcrc.gov.sa/en/projects/riyadh-public-transport-project-2/
