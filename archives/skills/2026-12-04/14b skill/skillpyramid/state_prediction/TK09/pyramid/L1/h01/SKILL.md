---
name: state-prediction-tk09-h01
description: |
  Skill: Valve Effects Based on Tank Comparisons for Trajectory H01
---

# Valve Effects Based on Tank Comparisons (H01)

## Purpose
Apply predefined tank level changes based on valve comparisons for trajectory H01 using a reusable comparison engine.

## When to Use
When a single valve is opened and its assigned tanks need to be compared to determine the appropriate level changes for trajectory H01.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined H01-specific effect rules for the valve and comparison state (LOW, EQUAL, HIGH)

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: opening a valve | provides: updated water levels based on comparison and effect rules]
   - Pass current water levels [A, B, C, D]
   - Pass specific valve to open
   - Pass H01-specific effect rules:
     - **V1 (A & B):**
       - **LOW (A < B):** Decrease B by 1, decrease C by 1
       - **EQUAL (A = B):** Decrease C by 1
     - **V2 (B & C):**
       - **EQUAL (B = C):** Decrease A by 1, increase C by 1
       - **LOW (B < C):** Increase D by 1
     - **V3 (C & D):**
       - **LOW (C < D):** Decrease A by 1, increase D by 1

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes from H01's rules
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules are specific to trajectory H01 and must be explicitly passed to the shared skill

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons for trajectory H01
