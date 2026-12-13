# Lab 07: Network artifact review

Reading: https://lnkd.in/gkM77yvt (destination not verified).

## Objective
Review normalized synthetic evidence and distinguish a review indicator from proof of compromise.

## Exercise
From the repository root run `python dfir_starter.py --lab 7`. Inspect `test_data/starter/lab07.json`. Explain why the `destination` value `unrecognized` triggers review. Change the review value to `normal`, rerun, then restore the fixture.

## Assessment
1. Which source artifact would establish this field in a real investigation?
2. What benign explanation could produce the indicator?
3. What independent evidence would corroborate it?

Expected: one review finding before the edit, zero afterward. These normalized labels are educational fixtures, not raw forensic parsers or validated detection rules.
