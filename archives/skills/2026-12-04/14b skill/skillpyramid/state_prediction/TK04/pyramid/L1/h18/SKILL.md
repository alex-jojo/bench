---
name: state-prediction-tk04-h18
description: |
  Provisional Skill: Valve Effects Based on Trajectory H18 (Delegates to Shared Tank Comparison Logic)
---

# Valve Effects Based on Trajectory H18

## Purpose
Apply trajectory-specific valve effect rules for H18 by delegating tank comparisons to shared logic and applying observed change patterns.

## When to Use
When simulating valve operations for trajectory H18, after comparing connected tanks via the shared comparison logic.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve action (V1, V2, or V3)

## Workflow
[reuse skill: tank-comparison-based-valve-effect | when: valve action required | provides: tank comparison state]
1. Use the shared tank comparison logic to determine the state (HIGH/LOW/EQUAL) for the active valve's connected tanks.
2. Apply the observed H18-specific change rules based on the comparison state:
   - **V1 (A vs B):**
     - HIGH: +1 A, -1 C, +1 D
     - LOW: (untested)
   - **V2 (B vs C):**
     - EQUAL: +1 B, +1 C
     - HIGH: +1 A, -1 B, +1 C
     - LOW: (untested)
   - **V3 (C vs D):**
     - LOW: +1 A, +1 C, -1 D
     - EQUAL: +1 D
     - HIGH: (untested)
3. Clamp any negative tank levels to 0.
4. Validate against observed outcomes for H18 trajectory.

## Verification
Confirm that the final water levels match the observed examples for H18:
- V1 HIGH: [11,7,7,6] → [12,7,6,7]
- V2 EQUAL: [11,6,6,6] → [11,7,7,6]
- V2 HIGH: [12,7,6,7] → [13,6,7,7]
- V3 LOW: [10,6,5,7] → [11,6,6,6]
- V3 EQUAL: [13,6,7,7] → [13,6,7,8]

## Constraints / Guardrails
- Only applies to observed H18 trajectory conditions
- Untested scenarios (LOW for V1/V2, HIGH for V3) require further validation
- Negative levels are clamped to 0 as per original observations

## Output
Final water levels [A, B, C, D] after applying H18-specific valve effects
