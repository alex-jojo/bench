---
name: valve-effect-inference-abstract
description: |
  Generalizes valve behavior based on tank comparisons (V1:A-B, V2:B-C, V3:C-D) by applying fixed four-tank changes based on comparison states (LOW, EQUAL, HIGH).
---

# Valve Effect Inference Abstract Skill

## Purpose
Generalizes valve behavior based on tank comparisons (V1:A-B, V2:B-C, V3:C-D) by applying fixed four-tank changes based on comparison states (LOW, EQUAL, HIGH).

## When to Use
When predicting tank levels after a single valve opens, based on the comparison between its assigned tanks.

## Inputs / Expected Context
- Current water levels [A, B, C, D] (nonnegative integers)  
- Active valve (V1, V2, or V3)  
- Comparison state (LOW, EQUAL, HIGH) between the valve's assigned tanks

## Workflow
1. **Determine Comparison:** Compare the left tank (A for V1, B for V2, C for V3) to the right tank (B for V1, C for V2, D for V3).  
2. **Apply Valve Effect:**  
   - **LOW (left < right):** Modify the right tank (B for V1, C for V2, D for V3) by -1, and adjust adjacent tanks as per observed patterns.  
   - **EQUAL (left = right):** Modify both tanks by +1/-1 based on valve-specific rules.  
   - **HIGH (left > right):** Modify the left tank by +1, and adjust adjacent tanks as per observed patterns.  
3. **Simultaneous Changes:** Apply all tank modifications at once, clamping negative values to zero.

## Verification
- Confirm consistency with observed valve behaviors (e.g., V1: LOW → B-1, V2: HIGH → B+1, V3: LOW → D+1).  
- Note unresolved cases (e.g., V2 in EQUAL/LOW, V3 in EQUAL/HIGH) require further evidence.

## Constraints / Guardrails
- Only the valve's assigned tanks are modified (A-B for V1, B-C for V2, C-D for V3).  
- Changes are applied simultaneously to all four tanks, with negative values clamped to zero.  
- Unobserved comparison states (EQUAL/HIGH for V2/V3) may have undefined effects.

## Output
Predicted tank levels [A', B', C', D'] after the valve opens, based on the comparison and fixed four-tank changes.
