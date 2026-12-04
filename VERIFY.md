# V1 verification

| Check | Result |
| --- | --- |
| PNG | **1024 × 1024**, **93,081 bytes**. `file` identified an 8-bit palette PNG. Pillow verified and fully decoded it. |
| SHA-256 | `c689ab04c44e38df1982e7b28deef7f2e74eabe9d81963cac2ea128ccd6f5817` |
| Determinism | Two in-place runs of `python3 draw.py` produced identical bytes. Two renders in a fresh temporary directory, with different Python hash seeds, matched them. |
| Entrypoint copy | `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts` wrote a byte-identical copy. A run from a different working directory created a nested output directory whose path included a space and produced identical bytes. The default `/output` path was confirmed by inspection. |
| Entrypoint fixtures | 65 temporary cases passed. Valid files covered byte and dimension boundaries, size-only and dimension-only warnings, and combined violations. Warnings went to stderr and the copy stayed identical. Missing input, truncated headers, invalid signatures, bad checksums, and invalid IHDR fields exited nonzero without creating output. |
| Counts | 42 unique stories, including 5 leads and 37 grid stories, across 10 regions. 12 scenes, 14 numbered map points, and 8 UTC entries. Each story ID, headline and region matches the source table. Every map reference matches the specified story ID. |
| Legibility | Viewed the full-size PNG and a 300 × 300 Lanczos proof. The masthead, date, five lead headlines, and all 37 grid headlines are readable at 300 px. Grid summaries, region tags, and the map and timeline detail need zoom. All 37 grid headlines use one line at 20–22 px in the source image. Checked 259 text placements for fit and overlap. |
| README | First three lines match the cached official template from the same news series with the current slug, owner and repo substituted. The live image URLs match the current kit rules. The exact referral footer and both run commands are present. |
| Owner and license | `.makefun/owner.json` matches the exact wallet object in the spec. `LICENSE` is MIT and byte-identical to the kit starter. |
| Date contamination | A working-tree text scan found no excluded cyclone name, toll figures or prior-year entries. Nepal’s 5,366 total is tied to the 3 Dec 2026 declaration for the August 2026 floods. |
| Editorial timing | The eight UTC entries distinguish reports, schedule times and edition markers. The 23:59 marker closes Friday in UTC. The Obolon strike is a Thursday recap. Event and report dates are recorded in [CONTENT.md](CONTENT.md). |
| Verification limits | The available runtimes were Python 3.12.3 with Pillow 10.2.0 and Node 24.22.1. Python 3.13 and Node 22 execution remain unverified. The current competition’s live requirements template and a direct write to the default `/output` were unavailable. |
| News verification limits | The source audit found earlier reports for numerous carryovers, so strict 4 Dec eligibility is unverified for the full lineup. Kim’s precise return, the cited Al Jazeera and psychologist reports, and the exact publication times of the recap slots could not be independently confirmed. The U.S. jobs report is shown as scheduled, with forecasts. |
