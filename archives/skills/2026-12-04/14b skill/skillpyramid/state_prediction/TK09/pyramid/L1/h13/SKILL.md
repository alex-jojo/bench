---
name: state-prediction-tk09-h13
description: |
  Skill: Valve Action Rules from Trajectory H13 using shared comparison logic
---

### Skill: Valve Action Rules from Trajectory H13

**Established Rules:**
- **V1 (A-B):** If A > B (HIGH), decrease B by 1, increase C and D by 1.  
  *Observed in step 1 of H13: [8,6,3,3] → [8,5,4,4].*
- **V2 (B-C):** If B > C (HIGH), increase B by 1, decrease C by 1, increase D by 1.  
  *Observed in steps 2–3 of H13: [8,5,4,4] → [8,6,3,5] and [8,6,3,5] → [8,7,2,6].*
- **V3 (C-D):** If C < D (LOW), decrease A by 1, increase D by 1.  
  *Observed in steps 4–6 of H13: [8,7,2,6] → [7,7,2,7] and [7,8,1,8] → [6,8,1,9].*

**Unresolved Cases:**  
- V1 behavior when A = B or A < B.  
- V2 behavior when B = C or B < C.  
- V3 behavior when C = D or C > D.  

**Applicability:**  
These rules apply to the observed comparison states in H13. Other scenarios remain untested and require further evidence.

## Purpose
Apply trajectory-specific valve action rules from H13 using a shared comparison mechanism to determine tank level changes.

## When to Use
When executing valve actions from trajectory H13, requiring comparison-based level adjustments.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined H13-specific effect rules for the valve and comparison state (LOW, EQUAL, HIGH)

## Workflow
1. Identify the tanks assigned to the opened valve:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. [reuse skill: valve-comparison-effect-determination | when: valve action | provides: comparison-based level changes]
   - Pass current water levels, valve, and H13-specific effect rules to the shared skill
3. Apply the returned updated water levels [A, B, C, D] from the shared skill

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes per H13 rules
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules must be explicitly defined for each valve and comparison state

## Output
Updated water levels [A, B, C, D] after applying H13-specific valve effects based on tank comparisons
