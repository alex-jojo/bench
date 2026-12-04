---
name: state-prediction-tk09-h07
description: |
  Skill: Valve Action Rules from Trajectory H07 with shared effect determination
---

# Valve Action Rules from Trajectory H07

## Purpose
Apply valve-specific level change rules observed in H07 using a reusable comparison mechanism.

## When to Use
When executing valve actions from trajectory H07 with known comparison-state effects.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for H07:
  - **V3 (C-D comparison):**  
    - EQUAL → [-1, -1, +1, 0]  
  - **V2 (B-C comparison):**  
    - LOW → [0, 0, 0, +1]  
  - **V1 (A-B comparison):**  
    - EQUAL → [0, 0, -1, 0]  

## Workflow
1. Identify the valve and its assigned tanks:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. Compare the levels of the assigned tanks to determine the comparison state (LOW, EQUAL, HIGH).
3. Retrieve the predefined effect rules for the valve and comparison state from the context.
4. [reuse skill: valve-comparison-effect-determination | when: valve opened and comparison state determined | provides: updated water levels] with the current levels, valve, and retrieved effect rules.
5. Return the updated water levels [A, B, C, D] from the shared skill.

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison state matches the tank levels
- Ensure the correct H07-specific effect rules were retrieved
- Verify the shared skill's output matches expected level changes
- Check no tank level is negative after clamping (handled by shared skill)

## Constraints / Guardrails
- Only one valve can be opened at a time
- Rules apply only to observed comparison states in H07
- Unresolved cases (e.g., V1 HIGH/Low) remain untested
- Negative tank levels are clamped to 0 by the shared skill

## Output
Updated water levels [A, B, C, D] after applying H07-specific valve effects via shared comparison logic
