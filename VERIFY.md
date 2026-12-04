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

## V2 verification

| Check | Result |
| --- | --- |
| PNG | **1024 × 1024**, **97,935 bytes**. Pillow verified and fully decoded the palette PNG. |
| SHA-256 | `430e8822542583913874bb16055877647d02c8e8b37a612a8f0d2ef5cd861a83` |
| Determinism and entrypoint | Two runs of `python3 draw.py` in the repo and two fresh-directory runs with different Python hash seeds produced identical bytes. The requested `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts` run and two fresh-directory runs with nested output paths also produced byte-identical copies. |
| Map | Darker land with a 2 px coastline, 35 px numbered circles and a 57 px circle for London's shared `08/38` label. All 14 pins and story references retain their v1 positions and values. Leader lines connect the pins to repositioned labels. The strip gained 22 px from the first 11 grid rows. |
| Italy and timeline | Scene 03 shows a train on an upper track and three separated pickets below. The two revised UTC labels read “08:00 Kim returns / KCNA reports” and “12:00 Italy strike / at full swing”. |
| Legibility and layout | Viewed at 1024 px and at 300 px using Lanczos downsampling. The coastline, all 14 badge labels and the train above the three pickets read at 300 px. London's paired label is the tightest, and the city key and timeline captions need zoom. All 37 grid headlines remain single lines at 19–22 px. Checked 259 text placements for bounds and overlap and 3,584 thumbnail marker samples across sizes, filters and pixel alignments. |
| Counts and scope | 42 stories, 10 regions, 12 scenes, 14 map points and 8 timeline entries. The masthead, other lead art, scenes row, edition box, footer and six other timeline entries matched v1 before palette quantization. `CONTENT.md` matched v1 byte for byte. |
| Date contamination | The working-tree scan found none of the excluded prior-year names or tolls. Nepal’s 5,366 total remains tied to the December 2026 declaration for the August 2026 floods. |
| Verification limits | Runtime checks used Python 3.12.3, Pillow 10.2.0 and Node 24.22.1. Python 3.13 and Node 22 remain unverified. The v1 news-source verification limits still apply. |

## V3 verification

| Check | Result |
| --- | --- |
| PNG | **1024 × 1024**, **98,165 bytes**. Pillow verified and fully decoded the palette PNG. |
| SHA-256 | `1bec2e1ee0e5ef68dddf868bfcbae3a0fdce6015dbf26a5214cb2c1ccde0a4e1` |
| Determinism and entrypoint | The supplied 96,065-byte v3 image reproduced byte for byte before the legibility fix. After the fix, two in-place runs and two fresh-directory runs with different Python hash seeds produced identical bytes. `node main.ts` copied the final PNG byte for byte to a temporary output directory. |
| Map | The supplied v3 badges were separate, but their numbers blurred at 300 px. Enlarged and repositioned the badges and thickened the leader lines. All 14 labels are readable in the 300 px Lanczos proof, including London’s paired `08/38`. No marker circles touch or overlap. The closest marker outlines are 6 px apart at full size. Leader lines are visible and unobtrusive. The city key still needs zoom. Pixel differences are confined to the map artwork. |
| Layout and Italy | Viewed at full size and at 300 px. All 259 measured text placements fit without overlapping. The 37 grid headlines remain single lines at 19–22 px in the source. The Italy scene still shows the train on the upper track and three distinct pickets below. Grid summaries and timeline captions need zoom. |
| Counts | 42 stories, 10 regions, 12 scenes, 14 map points and 8 timeline entries. Map coordinates and story references match the supplied v3 render’s source. |
| Date contamination | The working-tree scan found no 2025 references, Senyar mentions or excluded tolls in the entry files. Nepal’s 5,366 toll refers to the December 2026 declaration for the August 2026 floods. |
| Repository checks | README badges and referral footer, `.makefun/owner.json` wallet, MIT `LICENSE`, `main.ts` and `CONTENT.md` match the v1 commit. |
| Verification limits | Runtime checks used Python 3.12.3, Pillow 10.2.0 and Node 24.22.1. Python 3.13, Node 22, the default `/output` destination, the live competition template and the news-source limits recorded in v1 were outside this pass. |
