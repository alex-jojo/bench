---
name: state-prediction-r02-h02
description: |
  Provisional Skill for Trajectory H02
---

# Provisional Skill for Trajectory H02

## Purpose
Apply button-specific track edits based on the pre-press relationship of the inspection pair, as defined by trajectory H02 rules.

## When to Use
When executing steps in trajectory H02 where button presses (K1, K2, K3) require track modifications contingent on the connectivity state of their assigned inspection pairs (AB, CD, BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. Use [reuse skill: track-edit-based-on-relationship | when: button press and inspection pair | provides: track edit based on relationship] to evaluate the pre-press relationship between the inspection pair's stations and apply the corresponding track edit.
2. Follow trajectory H02's specific rules for each button/relationship combination (documented in "Supported Rules" below).

## Verification
- Confirm the relationship evaluation and track edit match trajectory H02's defined rules for the pressed button.
- Validate that the terminal reward (1) was achieved by ensuring edits align with the solution path.

## Constraints / Guardrails
- Only applies to trajectory H02's observed scenarios (no evidence for unlisted cases).
- Does not handle edge cases outside the defined rules.

## Output
A track map modified according to trajectory H02's rules for the pressed button and pre-press relationship.

## Supported Rules
- **K1 (AB pair):**
  - If the relationship between A and B is *indirect* (before Step 1), **add AB**.
  - If the relationship between A and B is *direct* (before Step 4), **add CD**.
- **K2 (CD pair):**
  - If the relationship between C and D is *disconnected* (before Step 2), **add BC**.
- **K3 (BE pair):**
  - If the relationship between B and E is *direct* (before Step 3), **remove AE**.

## Applicability
- These rules are derived from the single trajectory H02, where each button press corresponds to a specific edit based on the pre-press relationship of its inspection pair.

## Unresolved Cases
- No evidence for K1's behavior when AB is *disconnected* (not observed in H02).
- No evidence for K2's behavior when CD is *indirect* or *direct*.
- No evidence for K3's behavior when BE is *indirect* or *disconnected*.

## Observations
- Trajectory H02 confirms the above rules (Steps 1–4).
- The terminal reward (1) indicates the goal was reached within the budget, validating the edits as part of the solution path.
