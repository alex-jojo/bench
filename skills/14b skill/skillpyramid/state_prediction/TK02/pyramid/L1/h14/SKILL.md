---
name: state-prediction-tk02-h14
description: |
  Apply trajectory-specific valve rules with delta application delegation
---

# Valve Action Patterns from Trajectory H14 (Rewritten)

## Purpose
Predict water levels after valve activation using trajectory-specific delta rules for untested cases, with core delta application delegated to shared skill.

## When to Use
When executing valve actions from Trajectory H14 where specific delta rules are defined for observed comparison cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules from Trajectory H14 for the valve and comparison case

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare connected tanks to determine comparison case (HIGH/EQUAL/LOW):
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. [reuse skill: valve-delta-application | when: delta application needed | provides: tank level updates]
   - Derive delta vector from Trajectory H14's rules for the identified valve and comparison case
   - Pass current levels and derived delta vector as context to the shared skill
4. Clamp any negative levels to zero per shared skill constraints

## Verification
- Confirm comparison case matches valve connections
- Validate delta vector matches Trajectory H14 rules for this case
- Ensure negative levels are clamped to zero

## Constraints / Guardrails
- Only supports delta rules explicitly defined in Trajectory H14
- Unresolved cases (EQUAL/LOW for V1, EQUAL/LOW for V2, HIGH/EQUAL for V3) may produce undefined behavior
- Delta rules must be explicitly provided as context for the reuse reference

## Output
Updated water levels [A', B', C', D'] after applying Trajectory H14-specific delta rules and clamping negatives
