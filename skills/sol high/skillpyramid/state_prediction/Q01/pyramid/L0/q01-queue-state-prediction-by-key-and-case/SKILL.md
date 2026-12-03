---
name: q01-queue-state-prediction-by-key-and-case
description: |
  Predict one Q01 queue transition by classifying the chosen key from the current queue and applying a rearrangement supported by the recorded evidence.
---

# Q01 Queue State Prediction by Key and Case

## Purpose
Predict the next front-to-back card order while distinguishing recorded transitions from hypotheses about untested layouts.

## When to Use
Use before a real or simulated press, or when checking a recorded before-and-after transition.

## Inputs / Expected Context
- The current queue of six distinct card IDs, with two red, two blue, and two green cards. Numeric suffixes identify cards but do not affect their behavior.
- The chosen key: `K1` inspects red, `K2` blue, and `K3` green.
- The exact target order and remaining press budget, if tracking an attempt.

## Workflow
1. Locate both cards of the chosen key’s color in the **current** queue. Classify the press as `BOTH_LEFT` if both are in slots 1–3, `BOTH_RIGHT` if both are in slots 4–6, or `SPLIT` if one is in each half. Reclassify after each transition, even if the next press uses the same key.
2. Use the matching entry below. Slots are numbered before the press. A **swap** leaves all other slots fixed; a **move** preserves the relative order of all other cards.
3. Apply the candidate rearrangement to the full card IDs. If compatible candidates disagree on the current layout, report the alternatives rather than treating one as confirmed.

### Consolidated Transition Evidence

**K1 — red**
- `BOTH_LEFT`: Swap the two reds. All three left-half pairs were observed: `(1,2)` and `(2,3)` in H04, and `(1,3)` in H02 and H11. The different swaps rule out one fixed positional permutation for this case, including reversal of the left half.
- `BOTH_RIGHT`: With reds at `(4,5)` or `(4,6)`, move slot 4 to the back; the old slots appear in order `1,2,3,5,6,4` (H05, H09, H13, H15, H18, H19). Rotating the right half left and moving the earlier red to the back both fit. They differ at the untested pair `(5,6)`.
- `SPLIT`: Move the right-half red to the front. This was observed from slot 4 with the left red in each of slots 1–3 (H03, H04, H07), from slot 5 (H11), and from slot 6 (H06, H08, H12). The varying source slot rules out a fixed positional permutation, including a full-queue right rotation. Merely swapping the reds or moving both reds to the front does not fit the observations.

**K2 — blue**
- `BOTH_LEFT`: Move the later blue to the back. The card moved from slot 2 at pair `(1,2)` (H15, H18) and from slot 3 at pair `(2,3)` (H05, H07, H09, H12, H13, H19). This rules out a fixed source slot. Pair `(1,3)` is untested.
- `BOTH_RIGHT`: With blues at `(4,5)` or `(4,6)`, move slot 4 to the front, not both blues (H01–H04, H10, H17, H20). Moving slot 4 and moving the earlier blue both fit; they differ at the untested pair `(5,6)`.
- `SPLIT`: Swap the two blues. Observed pairs are `(1,5)`, `(1,6)`, `(2,4)`, `(2,5)`, `(2,6)`, `(3,4)`, `(3,5)`, and `(3,6)`. H14 and H16 vary the left slot while keeping the right blue at 5; the pooled evidence varies both slots, ruling out a fixed slot swap or a rule that always uses slot 5. Pair `(1,4)` is untested.

**K3 — green**
- `BOTH_LEFT`: With greens at `(1,2)` or `(1,3)`, move slot 1 to the back; the old slots appear in order `2,3,4,5,6,1` (H03, H04, H09, H13, H16, H19). Rotating the whole queue left and moving the earlier green to the back both fit. They differ at the untested pair `(2,3)`.
- `BOTH_RIGHT`: Swap the two greens. All three right-half pairs were observed: `(4,5)` in H01 and H12, `(4,6)` in H04 and H20, and `(5,6)` in H08. The different swaps rule out a fixed positional permutation, including reversal of the right half.
- `SPLIT`: Move the right-half green to the back. Right slots 4 and 5 were each observed with the left green in each of slots 1–3. Moving from slot 4 shifts slots 5–6 left; moving from slot 5 swaps the last two cards. H15 and H18 show both effects, ruling out one fixed positional permutation. The left green stays put, so this is not a swap of the greens. With the right green already at slot 6, the candidate predicts no change, but that layout is untested.

## Verification
Compare the predicted and observed queues by exact card ID in all six slots. Confirm that the same six IDs remain and that all cards outside the stated operation stayed fixed or retained their relative order, as applicable. If a prediction fails, keep the exact transition as evidence and revise the hypothesis for that key and case.

After each real press, check the exact queue against the recorded target. A color match is insufficient: H14 missed because the two blue IDs were reversed. Reaching the target ends the attempt with reward 1; exhausting the budget elsewhere earns 0.

## Constraints / Guardrails
All nine key/case combinations appear in the pooled histories, but not every layout was tested. Do not borrow a rule from another case or treat agreement on recorded layouts as proof of a universal rule. No recorded press was unchanged; that does not rule out no-ops elsewhere. Count every press, including an unchanged one.

A successful route establishes that it worked, not that it was shortest. A failed route neither invalidates its recorded transitions nor proves that no route could succeed within budget.

## Output
The chosen key and its current case, the predicted exact next queue or competing predictions, and any layout uncertainty that affects the result.
