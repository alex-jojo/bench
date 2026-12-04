---
name: state-prediction-tk09-h09
description: |
  Provisional Skill for Valve Actions with Shared Comparison Logic
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H09:**

- **V3 (C-D) in LOW (C < D):**  
  - A decreases by 1, D increases by 1.  
  - *Evidence:* Steps 1, 2, 5, 6 (e.g., `[9,6,5,6]` → `[8,6,5,7]`).

- **V2 (B-C) in HIGH (B > C):**  
  - B increases by 1, C decreases by 1, D increases by 1.  
  - *Evidence:* Steps 3, 4, 8 (e.g., `[7,6,5,8]` → `[7,7,4,9]`).

- **V1 (A-B) in LOW (A < B):**  
  - B decreases by 1, C decreases by 1.  
  - *Evidence:* Step 7 (e.g., `[5,8,3,12]` → `[5,7,2,12]`).

**Unresolved Cases:**  
- No observations for V1 in HIGH (A > B) or EQUAL (A = B).  
- No observations for V2 in LOW (B < C) or EQUAL (B = C).  
- No observations for V3 in HIGH (C > D) or EQUAL (C = D).  

**Applicability:**  
The rules apply to the specific comparison cases observed in H09. Other scenarios remain untested and may involve different effects.

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: tank level changes based on comparison]
2. Apply the resulting changes to the water levels [A, B, C, D]

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes from the shared skill's rules
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules are determined by the shared skill (unresolved scenarios may produce undefined results)

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons
