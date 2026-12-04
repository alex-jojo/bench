---
name: state-prediction-tk04-h08
description: |
  Skill: Valve Action Rules from Trajectory H08 with Reuse
---

# Valve Action Rules from Trajectory H08

## Purpose
Apply specific valve action effects based on observed tank comparisons from trajectory H08 by delegating to a shared comparison system.

## When to Use
When executing valve actions (V1, V2, V3) and needing to apply changes based on observed comparison patterns from trajectory H08.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action triggered | provides: comparison state (HIGH/LOW/EQUAL)]
2. Apply trajectory-specific level changes based on the comparison state and valve type:
   - For V1: If HIGH, decrease A by 1 and increase B by 1; if LOW, reverse
   - For V2: If HIGH, decrease B by 1 and increase C by 1; if LOW, reverse
   - For V3: If HIGH, decrease C by 1 and increase D by 1; if LOW, reverse
   - EQUAL: No change to any tank
3. Clamp any resulting negative levels to 0

## Verification
Confirm that the resulting water levels match the observed outcomes from trajectory H08 for the specific valve and comparison state.

## Constraints / Guardrails
- Only the specified valve is active
- Negative tank levels are clamped to 0
- Changes apply to all four tanks simultaneously
- Rules are specific to trajectory H08 and may not generalize

## Output
Modified water levels [A', B', C', D'] after applying trajectory-specific valve effects
