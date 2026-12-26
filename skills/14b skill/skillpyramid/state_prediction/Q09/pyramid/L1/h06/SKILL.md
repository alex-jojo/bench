---
name: state-prediction-q09-h06
description: |
  Skill for Instance Q09
---

# Skill for Instance Q09

## Purpose
Apply color-specific rearrangement rules for K1, K2, and K3 based on card distribution in the queue.

## When to Use
Triggered during queue state prediction for instance Q09 when inspecting card positions based on key colors (K1, K2, K3).

## Inputs / Expected Context
- A queue of six distinct cards with positions 1–6
- Inspection color assigned to K1, K2, or K3 (R, B, G)
- Card distribution state (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the inspected color

## Workflow
1. **K1 (Red):**
   - **Split:** Swap positions 1 ↔ 4 and 2 ↔ 3 (observed in steps 2, 4, 5)
   - **BOTH_LEFT / BOTH_RIGHT:** Unresolved; assume alternative rearrangements until further evidence

2. **K2 (Blue):**
   - **BOTH_RIGHT:** Rotate first three positions: 1→2, 2→3, 3→1 (observed in step 3)
   - **BOTH_LEFT:** Move position 2 to 6, shift positions 3–5 left by one (observed in step 7)

3. **K3 (Green):**
   - **BOTH_RIGHT:** Swap position 4 ↔ 2 (observed in step 1)
   - **SPLIT:** [reuse skill: k3-green-split-rearrangement | when: inspection is K3 and cards are split | provides: move left green to 4 and right green to 6]

## Verification
- Confirm card positions match the rules for resolved cases
- For unresolved cases, ensure no conflicts arise from assumed rearrangements

## Constraints / Guardrails
- Only apply rules for inspected color and its corresponding branch (BOTH_LEFT, BOTH_RIGHT, SPLIT)
- Do not assume behavior for unresolved cases without explicit evidence
- Requires exactly two cards of the inspected color in the queue

## Output
Queue state after applying the applicable rearrangement rule for the inspected color and branch
