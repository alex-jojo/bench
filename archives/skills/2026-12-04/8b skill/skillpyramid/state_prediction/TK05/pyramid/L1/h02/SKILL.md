---
name: state-prediction-tk05-h02
description: |
  Skill: Valve Effects Based on Tank Comparisons with Shared Logic
---

### Skill: Valve Effects Based on Tank Comparisons with Shared Logic

**Rules for Valve Effects:**
- **Valve V3 (C and D):**  
  - **LOW (C < D):** C increases by 1, D increases by 1.  
  - **EQUAL (C = D):** D increases by 1, C remains unchanged.  
  - **HIGH (C > D):** D decreases by 1, C remains unchanged.  
- **Valve V2 (B and C):**  
  - **LOW (B < C) or EQUAL (B = C):** C increases by 1, B remains unchanged.  
  - **HIGH (B > C):** C decreases by 1, B remains unchanged.  

**Applicability:**  
- These rules apply when the specified valve is opened, and the other valves are inactive. The changes occur simultaneously for the connected tanks based on their comparison before the valve is opened.  
- The rules are derived from observed trajectories (e.g., H02), where the effects on tanks are consistent with the comparison logic.  

**Unresolved Cases:**  
- **Valve V1 (A and B):** No evidence is provided in the trajectory to determine its effect. The skill does not address V1 due to lack of data.  
- **Other Tank Changes:** In some steps (e.g., opening V2), tanks not directly connected to the valve (A and D) show changes. This may indicate untested interactions or errors in the trajectory data. However, the rules for V2 and V3 are validated by the provided steps.  

**Evidence:**  
- Trajectory H02 confirms the rules for V2 and V3 through consistent changes in connected tanks. The final goal is achieved, validating the rules' applicability.  

[reuse skill: tank-comparison-adjustment | when: valve comparison and adjustment | provides: shared tank level modification logic]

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
