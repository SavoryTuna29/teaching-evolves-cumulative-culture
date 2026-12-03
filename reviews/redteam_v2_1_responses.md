# Responses to red-team review v2-1 (version 2 draft 1 → draft 2)

The review is `redteam_v2_1_review.md`. New exploratory labels V.* come from `repro/analysis/p10_v2.py`.

## MAJOR
- **M1: accepted.**
  - "The typical step sets the rate" is withdrawn everywhere.
  - The registered reading is quoted verbatim.
  - The text now says: "escape speeds up with the mutational SD; at matched pre-clip variance, Gaussian steps beat a
    rare-jump mixture, although adding rare jumps helps".
- **M2: accepted.**
  - The low-state background of t is reported per arm [V.lowstate.*].
  - It is named as a live alternative in the abstract, §9c, §9d and the Limitations.
  - "Matched pre-clip per-birth variance" is used throughout.
- **M3: accepted.** "N matters only conditionally" becomes "an effect of N was detected only at SD 0.05", with the
  floor and power caveats and the SD 0.10 tail [V.tail.*].
- **M4: accepted.**
  - The supply reading is removed from §5 and §8.
  - The abstract's Reading is qualified ("at the default SD 0.05").
  - Both false Limitations statements are corrected.
  - The box says "Ten" batches and "50–200 agents".
  - §2 says "at the default SD".
- **M5: accepted.** Batch 31 is reported as sufficiency of a seeded 10% dose, with the generation-0 arithmetic and
  "necessity not tested".

## MINOR
- **m1:** the smoke disclosure now says what was read (that seed's escape) and that the smoke runs used the scored
  tags.
- **m2:** a sentence on mid-batch checkouts is added to the §9 intro.
- **m3:** errata are appended to `b31_RESULTS.md`, `b34_RESULTS.md` and `b35_RESULTS.md`. "Incomplete" becomes "not
  supported by batch 34".
- **m4:** G051's unusually high HIGH at 300 is noted, and the claim is now about direction.
- **m5:** the nominal pairing in batch 35 is noted.
- **m6:** the citation now points at M.arms ("no faster in median").
- **m7:** "pre-clip" added.
- **m8:** "mean over generations 1–10"; the purge happens in generation 1.

## NITS
- The reviews list and the comma are fixed.
- The §9 intro points to the code diff.
- The abstract's numbers state N.
