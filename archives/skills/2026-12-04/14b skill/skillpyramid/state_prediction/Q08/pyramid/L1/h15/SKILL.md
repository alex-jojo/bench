---
name: state-prediction-q08-h15
description: |
  Provisional Skill for Instance Q08 with reused inspection logic
---

### Provisional Skill for Instance Q08

**Supported Rules:**

1. **K3 (B) - BOTH_LEFT:**  
   When both blue cards are in the left half (positions 1–3), pressing **K3** swaps positions **2 and 6**.  
   - *Evidence:* Step 2 of trajectory H15. Before: `["B58","R61","B62","R5","G76","G41"]` → After: `["B58","G41","B62","R5","G76","R61"]`. Positions 2 (R61 → G41) and 6 (G41 → R61) swapped.

2. **K3 (B) - BOTH_RIGHT:**  
   When both blue cards are in the right half (positions 4–6), pressing **K3** rotates the left half (positions 1–3) leftward by one.  
   - *Evidence:* Step 7 of trajectory H15. Before: `["G41","R61","R5","B62","B58","G76"]` → After: `["R5","G41","R61","B62","B58","G76"]`. Left half `[G41, R61, R5]` → `[R5, G41, R61]`.

**Unresolved Cases:**

- **K1 (G) - SPLIT:**  
  Pressing **K1** when green cards are split (one in left, one in right) shows inconsistent behavior.  
  - *Observation 1 (Step 3):* Swapped positions **1 and 4** (B58 ↔ R5).  
  - *Observation 2 (Step 5):* Swapped positions **1 and 2** (R5 ↔ B62).  
  - *Conclusion:* Insufficient evidence to confirm a consistent rule for K1 with SPLIT.

- **K2 (R) - SPLIT:**  
  Pressing **K2** when red cards are split (positions 3–5 and 1–6 in different steps) shows no clear pattern.  
  - *Observation 1 (Step 1):* Red cards in positions 3 and 5 → moved to 2 and 4.  
  - *Observation 2 (Step 4):* Red cards in positions 1 and 6 → R5 stayed, R61 moved to 5.  
  - *Conclusion:* No consistent rule inferred; further data required.

**Applicability:**  
- Apply **K3 rules** for both `BOTH_LEFT` and `BOTH_RIGHT` cases.  
- Avoid assuming rules for **K1** or **K2** when split, as observations are conflicting.  
- Trajectory H15 confirms terminal reward **0**, indicating the goal was not reached within the budget despite some correct steps.  

**Unresolved:**  
- Need more trajectories to validate or refine rules for **K1** and **K2** in split cases.

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press event | provides: action based on card configuration]
2. Apply the predefined rule for K3 (BOTH_LEFT or BOTH_RIGHT) as specified in the Supported Rules section.

## Constraints / Guardrails
- Specific rules for K3 are instance-specific and must be defined externally.
- The same key and configuration always apply the same rule (no variability within a single instance).
- Unresolved cases (e.g., untested configurations) should be explicitly noted and avoided unless validated.
