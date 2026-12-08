# SPEC: Sum up 7 December's world news in one image (make.fun `news-image-20261207`)

Goal: One 1024×1024 image that, read alone by an AI vision judge with no news feed,
instantly tells the biggest verified world-news stories of Monday 7 December 2026,
in a bold editorial front-page style that wins pairwise duels on clarity + density
of real stories (per makefun_judge_patterns: concrete, specific, instantly pictured).

Invariants: image ≤ 1 MiB (1,048,576 bytes), ≤ 1024×1024 px, whole PNG or JPEG;
program runs twice → byte-identical /output/entry.png; no network at runtime.
Constraints: main.py (Python 3.13) at repo root copies a repo-held image; repo created
after competition open (7 Dec 00:00 UTC); OSI license (MIT); transcripts uploaded.

Verified stories of Mon 7 Dec 2026 (multi-source: BBC, Al Jazeera, Reuters, Guardian):
1. LEAD — Israel: ex-army chief Gadi Eisenkot forms a government; Knesset confidence
   vote within a week could end Netanyahu's 19-year rule.
2. Strait of Hormuz: Iran says 3 tankers hit naval mines; US disabling tankers that
   breach its blockade of Iranian ports (Gulf of Oman).
3. Houthi missiles strike Riyadh's Al Faisaliah Tower + a Farasan Island power plant.
4. Wall Street begins 23-hour trading (Nasdaq / NYSE Arca, from Sunday night).
5. UK pledges new Storm Shadow missiles to Ukraine; Zelenskyy in London.
6. US Sen. Chuck Schumer (76) will not seek re-election in 2028 — ~50-year career ends.
7. China Tianwen-2 returns an asteroid sample (Kamo'oalewa) — 3rd nation ever.

| # | Item | Acceptance check | Status |
|---|------|------------------|--------|
| 1 | Masthead reads "MONDAY 7 DECEMBER 2026" + "THE WORLD IN ONE DAY" | Visual read of final PNG | todo |
| 2 | Lead panel = Israel story, headline names Eisenkot + Netanyahu + 19 years | Visual read; headline text exact | todo |
| 3 | ≥5 more stories present as labelled panels/strips (Hormuz, Riyadh, Wall St 23h, Storm Shadow, Schumer or Tianwen-2) | Count distinct story labels in final PNG ≥ 6 total | todo |
| 4 | Every headline legible at 512px downscale (judge thumbnail test) | Downscale to 512 and read all headlines | todo |
| 5 | Final image ≤ 1,048,576 bytes and exactly ≤1024×1024 | `stat` + identify on entry.png | todo |
| 6 | main.py run twice → identical sha256 of /output/entry.png | Run twice in sandbox dirs, compare sha256 | todo |
| 7 | Kit check: failed list empty | `makefun.mjs check --json` | todo |
| 8 | README has 3 live make.fun badges + bounty link; About website=bounty URL, topic=makefun | raw.githubusercontent.com read + repo page | todo |
| 9 | Transcript bundle at ~/workspace/makefun-bundle-inputs-news-image/transcripts-news-image.tar.gz | File exists + sha256 recorded | todo |

Non-goals: no submission (Sem signs himself); no invented stories; no photos of real
people (illustration only, avoids likeness/news-photo rights issues).
Stop and ask: kit check fails on a gate I cannot fix locally; GitHub repo creation
blocked (no gh auth / no connector) → finish everything local and flag it in report.
