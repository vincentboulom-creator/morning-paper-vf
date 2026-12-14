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
7. **Job of the day.** One graduate or entry-level role she could apply for. Budapest
   first; elsewhere in Europe if nothing good is open there. Any kind of firm. Confirm the
   listing is still open and say what it asks for, including anything unusual. Do not
   repeat a job used in the last 14 editions. If nothing suitable is open, leave `job` out.
8. **Languages.** Two classic exercises unrelated to the news, each with answers:
   - Hungarian at B1/B2;
   - French at A1/A2.
   The two must be different kinds of exercise on the same day (for example one grammar
   choice and one dialogue to complete), and each should differ from that language's
   exercise in the previous few editions. Set `numbered` to false for dialogues.
   Check every answer; an error here is worse than a dull exercise.
9. **Quiz.** Fridays only: five general-knowledge questions with answers, title
   "The Friday quiz", label "Five questions to end the week". Leave `quiz` out on other days.

## How to write a brief

- About 250 to 320 words in total: `body` says what happened, `why` says why it matters.
- `why` should connect the story to something a finance master's student has studied, so
  she sees how it works in practice. A small calculation she can check is welcome.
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
