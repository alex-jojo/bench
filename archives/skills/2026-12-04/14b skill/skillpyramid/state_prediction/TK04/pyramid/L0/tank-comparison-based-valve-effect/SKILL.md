---
name: tank-comparison-based-valve-effect
description: |
  Determine tank comparison state (HIGH/LOW/EQUAL) for valve-connected tanks using shared logic
---

# Tank Comparison-Based Valve Effect

## Purpose
Compare connected tanks for the specified valve (V1, V2, or V3) and return the comparison state (HIGH/LOW/EQUAL) to determine subsequent level changes.

## When to Use
When a valve is opened and its connected tanks need to be compared to determine the effect on all four tanks, using a shared comparison operation.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. Identify the valve's connected tank pair:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. [reuse skill: tank-comparison-based-valve-effect | when: valve opened | provides: comparison state (HIGH/LOW/EQUAL)]
3. Compare the left tank level to the right tank level:
   - HIGH if left > right
   - LOW if left < right
   - EQUAL if left == right
4. Return the comparison state (HIGH/LOW/EQUAL) for use in subsequent valve effect logic

## Verification
Confirm that the comparison state matches the actual tank levels for the specified valve (e.g., V2 returns HIGH when B > C, LOW when B < C, EQUAL when B = C).

## Constraints / Guardrails
- Only the specified valve is active (others remain closed)
- Does not apply level changes or clamping (these are handled by higher-level skills)
- Comparison logic is deterministic based on tank level values
- Does not assume or enforce any specific change patterns (these are defined in consuming skills)

## Output
Comparison state (HIGH/LOW/EQUAL) for the specified valve's connected tanks
