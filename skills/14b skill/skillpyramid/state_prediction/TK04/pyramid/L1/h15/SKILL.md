---
name: state-prediction-tk04-h15
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Apply specific water level changes to all four tanks when a valve is opened, based on the comparison state (HIGH/LOW/EQUAL) of its connected tanks determined by a shared reusable operation.

## When to Use
When executing a valve action (V1, V2, or V3) and needing to determine the resulting water levels after applying the valve's effect.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. Identify the valve being opened (V1, V2, or V3).
2. Compare the connected tanks for the selected valve:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. [reuse skill: tank-comparison-based-valve-effect | when: valve action | provides: tank comparison state]
4. Apply valve-specific level changes based on the comparison state (HIGH/LOW/EQUAL) using predefined rules.
5. Clamp any resulting negative tank levels to 0.

## Verification
Confirm that the resulting water levels match the observed patterns for the specific valve and comparison state (HIGH/LOW/EQUAL) as defined by the skill's application rules.

## Constraints / Guardrails
- Only the specified valve is active during the action
- Negative tank levels are clamped to 0
- Unobserved comparison states (e.g., EQUAL, opposite directions) follow the shared skill's deterministic output
- Changes apply to all four tanks simultaneously
- Valve-specific level change rules are defined in this skill's application logic

## Output
Modified water levels [A', B', C', D'] after applying the valve's effect based on the comparison state from the shared operation
