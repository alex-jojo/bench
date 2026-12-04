---
name: state-prediction-q07-h08
description: |
  Provisional Skill for Instance Q07 with color-positional-rearrangement reuse
---

### Provisional Skill for Instance Q07

**Observed Rules:**

1. **K1 (B - Blue):**
   - **Both in Right Half (positions 4–6):** Pressing K1 moves one B to position 2 (left half) and leaves the other in the right half.  
     *Evidence:* Step 2 (before: B31/B42 in 4–5 → after: B31 in 2, B42 in 5).
   - **Split (one in left, one in right):** Pressing K1 moves the right B to position 4.  
     *Evidence:* Steps 3 and 6 (before: B in 2 and 5 → after: B in 2 and 4).

2. **K2 (R - Red):**
   - **Both in Right Half (positions 4–6):** Pressing K2 shifts both Rs left by one position.  
     *Evidence:* Step 4 (before: R19/R16 in 5–6 → after: R19/R16 in 4–5).

3. **K3 (G - Green):**
   - **Both in Left Half (positions 1–3):** Pressing K3 moves the second G to the end (position 6).  
     *Evidence:* Step 5 (before: G34/G82 in 1–2 → after: G34 in 6, G82 in 1).

**Unresolved Cases:**
- **K1 (B):** No evidence for when both Bs are in the left half (positions 1–3).
- **K3 (G):** No evidence for when Gs are split (one in left, one in right) or when both are in the right half.

**Applicability:**
- Apply the observed rules for K1, K2, and K3 based on the color distribution (BOTH_LEFT, BOTH_RIGHT, or SPLIT) at press time. Unresolved cases should be avoided or tested separately.

**Trajectory Evidence:**
- Trajectory H08 confirms the above rules for K1, K2, and K3 in specific states. Other possibilities remain untested.

## Workflow
[reuse skill: color-positional-rearrangement | when: detecting color distribution case | provides: applying case-specific rearrangement rule]

1. Use the `color-positional-rearrangement` skill to determine the spatial distribution (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the inspected color's cards.
2. Apply the predefined rearrangement rule for the detected spatial distribution, using key-specific logic:
   - For **K1 (B)**:
     - **BOTH_RIGHT**: Move one B to position 2.
     - **SPLIT**: Move the right B to position 4.
   - For **K2 (R)**:
     - **BOTH_RIGHT**: Shift both Rs left by one position.
   - For **K3 (G)**:
     - **BOTH_LEFT**: Move the second G to position 6.

## Verification
- Confirm the spatial distribution was correctly identified by the `color-positional-rearrangement` skill.
- Validate that the key-specific rearrangement rule for the detected case was applied as per the observed rules for K1, K2, and K3.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- Unresolved cases for K1 (both in left half) and K3 (split or both in right half) remain untested and should be avoided unless explicitly validated.
