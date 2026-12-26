---
name: state-prediction-tk05-h10
description: |
  Skill: Valve Behavior Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Tank Comparisons

**Rules Established:**
- **Valve V2 (B and C):**  
  - When **B > C**, **C increases by 1** (observed in step 2: B=8, C=7 → C becomes 8).  
  - **Unresolved:** Behavior when **B < C** or **B == C** is not tested in this trajectory.

- **Valve V3 (C and D):**  
  - When **C == D**, **D increases by 1** (observed in steps 1 and 3).  
  - When **C < D**, **C decreases by 1** and **D increases by 1** (observed in step 4: C=8, D=9 → C=7, D=10).  
  - **Unresolved:** Behavior when **C > D** is not tested in this trajectory.

**Observations:**  
- The trajectory H10 confirms that opening V3 adjusts levels based on the comparison between C and D.  
- Opening V2 adjusts levels based on the comparison between B and C.  
- Untested scenarios (e.g., C > D for V3 or B < C for V2) may involve different rules, but no evidence is provided to rule them out.  

**Applicability:**  
This skill applies to scenarios where the same valve assignments and comparison criteria are used. It supports predictions for V2 and V3 but cannot generalize to untested cases.

[reuse skill: tank-comparison-adjustment | when: valve comparison triggers | provides: standardized adjustment logic]

# Tank Comparison Adjustment Logic

## Purpose
Applies level changes to tanks based on their pairwise comparison (HIGH, EQUAL, LOW) when a valve is opened. This is the core mechanism shared across all valve effect skills.

## When to Use
- When a valve opens and the comparison between its connected tanks is determined.
- When the specific valve's adjustment rules are defined in a higher-level skill.

## Inputs / Expected Context
- Current levels of the two tanks connected by the valve (e.g., A and B for V1).
- The comparison result (HIGH, EQUAL, LOW) between the tanks.
- Valve-specific adjustment rules (e.g., which tanks change and by how much).

## Workflow
1. **Compare Tanks**: Determine if the left tank's level is HIGH (>), EQUAL (=), or LOW (<) compared to the right tank.
2. **Apply Adjustment**: 
   - For **HIGH**: Apply the valve's rule for when the left tank is higher.
   - For **EQUAL**: Apply the valve's rule for equal levels.
   - For **LOW**: Apply the valve's rule for when the left tank is lower.
3. **Simultaneous Changes**: Adjust all affected tanks' levels simultaneously.
4. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.

## Verification
- Check that all changes occur simultaneously and are based on the comparison result.
- Ensure tanks are clamped to zero if levels go negative.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
