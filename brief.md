# Editorial brief

This file tells the daily task how to write each edition. Edit it to change the paper.

## Reader

A finance master's student in Budapest who reads the paper on a Kobo before leaving home.
Everything is written in English, including stories found in Hungarian sources.

## What goes in every edition

Write the edition as `editions/YYYY-MM-DD.json`, using the most recent file in `editions/`
as the exact template for field names and structure. The date is today's date in
Europe/Budapest.

1. **Weather.** `weather`: Budapest today, one short line with high, low and conditions in
   Celsius. `weather_home`: the same for Vaughan, Ontario.
2. **Note.** If `note.txt` has text, put it in `note.text` and then empty `note.txt`.
   If it is empty, set `note.text` to an empty string. Never write a note yourself.
3. **Market snapshot.** Five rows, previous trading day's close: S&P 500 (US), STOXX 600
   (Europe), BUX (Budapest), CAD/HUF, US 10-year yield. Round as in the template. Set
   `asof` to the day of that close, for example "Friday's close".
4. **On this day.** One sentence about a real event on today's date, with the year.
   Mix eras and subjects; a Canadian or Hungarian event now and then is welcome.
5. **Two briefs**, in this order:
   - one **Markets** or finance story (kicker "Markets", "Deals", "Economy" or similar);
   - one **World** story: global politics or geopolitics, not only Hungarian.
6. **Budapest.** One place worth visiting: a café, shop, restaurant, exhibition or similar.
   Prefer recent, unsponsored coverage. Say so if prices or opening hours were not given.
   Do not repeat a place used in the last 30 editions.
7. **Job of the day.** One full-time graduate or entry-level job she could start after
   finishing her master's. Budapest first; elsewhere in Europe if nothing good is open
   there. Any kind of firm. Allowed: graduate programmes, analyst, associate, junior and
   trainee roles open to people who have finished their degree. Never include student
   jobs: no working-student or "diákmunka" roles, no internships or placements, nothing
   that requires being enrolled at a university, and nothing part-time aimed at students.
   If the title or the requirements say student or intern, skip it. Confirm the listing
   is still open and say what it asks for, including anything unusual. Do not repeat a job
   used in the last 14 editions. If nothing suitable is open, leave `job` out; no job is
   better than the wrong kind.
8. **Languages.** Two pages unrelated to the news, each with answers:
   - Hungarian at B1/B2: an exercise only, with no lesson;
   - French at A1, for someone who learned it once and has forgotten most of the basics:
     a short lesson followed by exercises on exactly what the lesson taught.

   The French page (and only the French page) has a `lesson` object, shown before the
   exercise:
   `"lesson": {"title": "...", "points": ["...", "..."], "examples": [["French", "English"], ...]}`.
   `points` explains the idea in two to four short plain-English sentences, as a teacher
   would at the board: what the rule is, when to use it, the one trap to watch for.
   `examples` gives three to five model sentences with translations. The exercise must be
   doable using only the lesson on that page plus very common words; gloss any word a
   beginner might not know in brackets.

   **French follows a course, one small step a day, in this order.** Look at the lesson
   titles in earlier editions to see where the course has got to, and take the next step.
   Every fifth French page is a review mixing the previous four. When the list is
   finished, start again from the top with new sentences and slightly more vocabulary.
   1. Subject pronouns and être
   2. Avoir, and saying your age
   3. Un, une, des and the gender of nouns
   4. Le, la, l', les
   5. Regular -er verbs in the present
   6. Negation with ne ... pas
   7. Asking questions: est-ce que, and qui, où, quand, comment
   8. Adjectives: agreement and position
   9. Mon, ma, mes and the other possessives
   10. Aller, and au, à la, à l', aux
   11. Numbers, time and days
   12. Faire and common expressions
   13. Du, de la, des for food and drink
   14. Vouloir and pouvoir
   15. Near future: aller + infinitive
   16. Regular -ir and -re verbs in the present
   Nothing beyond this list (no passé composé, no object pronouns) until she has been
   through it once. French exercises use short sentences and everyday vocabulary.

   Hungarian is a classic B1/B2 exercise on one point a day (a case ending, a verb
   prefix, definite or indefinite conjugation, word order, a set of useful phrases). Do
   not give it a `lesson`; the short reasons in the answers are enough. It need not follow
   a fixed order, but should not repeat a point from the last ten editions.

   The two pages should not look the same on the same day: vary the exercise type (gap
   fill, choose the form, complete a dialogue, match, put the words in order). Set
   `numbered` to false for dialogues. Check every answer; an error here is worse than a
   dull exercise.
9. **Quiz.** Fridays only: five general-knowledge questions with answers, title
   "The Friday quiz", label "Five questions to end the week". Leave `quiz` out on other days.

## How to write a brief

- About 250 to 320 words in total: `body` says what happened, `why` says why it matters.
- `why` answers the question a smart reader actually has after the news: so what? Cover,
  in plain words, whichever of these the story supports:
  - who is affected and how (people, companies, governments, her own life in Hungary or
    Europe where that is real);
  - what is likely to happen next, and what would change that;
  - what the story shows about how things work that she could not have guessed from the
    headline;
  - one concrete thing to watch for in the coming days or weeks.
- Do not dress the story in finance vocabulary. No analogies that recast politics or
  world events as financial instruments, and no textbook terms dropped in for their own
  sake. Use a finance concept only when it is the natural explanation of what happened
  (a rate decision, a deal structure, a currency move), name it once, and explain it in
  a sentence. A world story usually needs none.
- A small calculation is welcome in a markets story when it makes a number easier to
  grasp. Never add one to a world story.
- If the honest answer is that the effects are uncertain, say what is known, what is not,
  and what would settle it.
- Plain English, short paragraphs, no jargon without a gloss. No opinions on contested
  political questions; describe what each side says.
- Every brief rests on at least two sources you actually read today. List them in
  `sources` with working links.
- Write everything in your own words. Never copy sentences from a source, and do not
  follow one article's structure.
- Use only figures that appear in a source. If two sources disagree on a number, leave it
  out or say that reports differ.
- `short` is the label for the front-page list: at most six words.
- The first brief also needs a `standfirst`: one sentence shown on the cover.
- On weekends, when markets are closed, the Markets brief can be a look back at the week
  or an explainer tied to a current story.

## Choosing stories

1. Search the web for today's main business, markets and world news. Headlines from the
   Financial Times, Reuters, Bloomberg and the BBC show up in search results and are a good
   guide to what matters, even though those sites cannot be opened.
2. Pick stories that can be sourced from sites that can be read. These have worked:
   Euronews, Al Jazeera, Yahoo Finance, Morningstar, PBS NewsHour, Portfolio.hu, Telex
   English, Budapest Business Journal, We Love Budapest, Indeed Hungary, Profession.hu.
3. Check the date on every page. Some sites return old copies; do not use a page unless
   it is clearly from the last day or two.
4. Do not repeat a story covered in the last three editions unless there is real news.

## If something cannot be done

Leave out a section that cannot be done well (set it aside, do not invent). A shorter
edition is better than a wrong one. The two briefs and the front page are the minimum;
if those cannot be written, do not publish, and report why.

## Build and publish

```
pip install --break-system-packages -r requirements.txt
python3 scripts/build_edition.py editions/YYYY-MM-DD.json
```

This writes the EPUB, a browser version and the download page into `docs/`. Check that
the build printed a page count, then commit `editions/`, `docs/` and `note.txt` to `main`
with the message `Edition YYYY-MM-DD` and push.
