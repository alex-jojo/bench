---
name: state-prediction-tk07-h13
description: |
  Skill: Valve Action Rules Based on Comparison with Reused Atomic Logic
---

# Skill: Valve Action Rules Based on Comparison

## Purpose
Applies conditional level changes to tanks based on pairwise comparisons between connected valves (V1-V3), using a shared atomic skill for core adjustment logic. Handles specific valve-comparison scenarios while retaining unique case handling.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state is known.
- For all comparison types (HIGH, EQUAL, LOW) across all valves.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Determine comparison**: Identify the comparison state (HIGH, EQUAL, LOW) between the valve's connected tanks.
2. **Apply adjustments**: 
   ```text
   [reuse skill: valve-adjustment-based-on-comparison | when: comparison determined | provides: tank level adjustments]
   ```
3. **Handle unique cases**: 
   - For Valve V3, when C=6 and D=3 (HIGH), ensure D decreases by 1 as per the rule, even if observation shows no change (potential data inconsistency).
   - For Valve V1, when A < B (HIGH), confirm B decreases by 1 while A increases by 1 (as per rule, despite step 6's ambiguous outcome).

## Verification
- Confirm comparison result matches the valve's connected tanks.
- Validate that the shared skill's adjustments are applied correctly.
- Ensure unique cases are handled as specified.

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Zero-clamping is enforced through the shared skill's workflow.
- Comparison results must be HIGH, EQUAL, or LOW.

## Output
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes, with unique case adjustments applied.
