# Lab 08: Timeline consistency review

Reading: https://lnkd.in/e4dBGjeQ (destination not verified).

## Objective
Review normalized synthetic evidence and distinguish a review indicator from proof of compromise.

## Exercise
From the repository root run `python dfir_starter.py --lab 8`. Inspect `test_data/starter/lab08.json`. Explain why the `timeline` value `conflict` triggers review. Change the review value to `normal`, rerun, then restore the fixture.

## Assessment
1. Which source artifact would establish this field in a real investigation?
2. What benign explanation could produce the indicator?
3. What independent evidence would corroborate it?

Expected: one review finding before the edit, zero afterward. These normalized labels are educational fixtures, not raw forensic parsers or validated detection rules.
