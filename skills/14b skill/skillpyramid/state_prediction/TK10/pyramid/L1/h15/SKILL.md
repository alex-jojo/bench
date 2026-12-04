---
name: state-prediction-tk10-h15
description: |
  Provisional Skill for Valve Actions in Trajectory H15 (with reuse)
---

### Provisional Skill for Valve Actions in Trajectory H15

**Observed Rules:**
- **V1 (A-B comparison):**  
  When **A > B (HIGH)**, the changes are:  
  `A +1, B 0, C -1, D +1` (Observed in steps 1–3 of H15).

- **V2 (B-C comparison):**  
  - When **B > C (HIGH)**, the changes are:  
    `A +1, B -1, C 0, D -1` (Observed in steps 4 and 6 of H15).  
  - When **B = C (EQUAL)**, the changes are:  
    `A 0, B 0, C 0, D +1` (Observed in step 7 of H15).

- **V3 (C-D comparison):**  
  When **C < D (LOW)**, the changes are:  
  `A 0, B 0, C 0, D -1` (Observed in step 8 of H15).

**Untested Possibilities:**  
- V1 behavior for **A < B (LOW)** or **A = B (EQUAL)**.  
- V2 behavior for **B < C (LOW)**.  
- V3 behavior for **C > D (HIGH)** or **C = D (EQUAL)**.  

**Evidence Notes:**  
- The observed changes for V1, V2, and V3 are consistent across multiple steps in H15.  
- The trajectory does not rule out alternative rules for untested cases (e.g., V3 might have different effects for HIGH/EQUAL comparisons).  
- The goal state `[7,0,1,9]` was not reached (reward = 0), but this does not invalidate the observed rules.  

**Applicability:**  
Use these rules for the tested comparison cases. For untested scenarios, assume **no prior knowledge** and require additional observations.

## Workflow
1. Identify the valve action (V1, V2, or V3) from the task input.
2. [reuse skill: tank-comparison-level-adjustment | when: valve action specified | provides: tank level changes based on comparison state]
3. Apply the returned level adjustments to the current tank levels.
4. Clamp any negative tank levels to 0.
5. Return the updated tank levels.

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Changes are applied to all tanks simultaneously
- Negative tank levels are clamped to 0
- The reuse reference must be called exactly once per valve action
- Untested scenarios require explicit observation before applying rules
