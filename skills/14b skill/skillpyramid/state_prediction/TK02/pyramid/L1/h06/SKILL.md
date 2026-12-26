---
name: state-prediction-tk02-h06
description: |
  Apply valve-specific delta rules for tested comparison cases using shared delta application mechanism
---

# Valve Action Rules from Observed Trajectory H06

## Purpose
Apply valve-specific delta vectors to tank levels for tested comparison cases, delegating the core application logic to a shared skill

## When to Use
When executing valve actions with known comparison states (LOW) for V1, V2, and V3 based on observed trajectory H06

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for tested comparison cases:
  - V1 (A-B pair): LOW ([+1, 0, 0, 0])
  - V2 (B-C pair): LOW ([-1, +1, 0, +1])
  - V3 (C-D pair): HIGH ([0, 0, +1, 0])

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine comparison case (only LOW for V1/V2, HIGH for V3 are supported)
4. [reuse skill: valve-delta-application | when: valve action with known comparison case | provides: delta vector application with clamping]

## Verification
- Confirm the comparison case matches supported conditions (LOW for V1/V2, HIGH for V3)
- Verify the delta vector was applied correctly to all four tanks
- Ensure negative levels are clamped to zero (via shared skill)

## Constraints / Guardrails
- Only supports tested comparison cases (LOW for V1/V2, HIGH for V3)
- No generalization beyond observed trajectory patterns
- Delta vectors must be predefined for supported cases

## Output
Updated water levels [A', B', C', D'] after applying tested delta rules and clamping negatives

## Unresolved Cases
- **V1:** No evidence for EQUAL (A=B) or HIGH (A>B) cases.  
- **V2:** No evidence for EQUAL (B=C) or HIGH (B>C) cases.  
- **V3:** No evidence for EQUAL (C=D) or LOW (C<D) cases.
