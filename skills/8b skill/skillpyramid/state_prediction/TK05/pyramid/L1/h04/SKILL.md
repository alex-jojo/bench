---
name: state-prediction-tk05-h04
description: |
  Infers valve rules from trajectories by reusing standardized delta logic for comparison cases
---

# Valve Rule Inference from Observed Trajectories

## Purpose
Derives valve action rules from observed water level trajectories by reusing standardized delta logic for comparison cases (HIGH/EQUAL/LOW) across all valves.

## When to Use
When analyzing water level changes caused by valve activations, particularly for valves V1 (A-B), V2 (B-C), and V3 (C-D) with observed comparison cases between connected tanks.

## Inputs / Expected Context
- Historical water level trajectories in [A, B, C, D] format
- Valve action (V1, V2, or V3) and comparison case (HIGH/EQUAL/LOW) between connected tanks
[reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case | provides: standardized delta vectors for all tanks]

## Workflow
1. **Identify Valve and Comparison**: Determine the valve (V1/V2/V3) and compare its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Apply Delta**: Use the retrieved delta vector to update all four tanks simultaneously with `max(0, before[i] + delta[i])`.
3. **Validate**: Confirm deltas match expected patterns (e.g., V1 LOW preserves B while adjusting C).

## Verification
- Check that deltas align with the shared skill's predefined vectors for all tested cases.
- Ensure clamping to zero occurs for negative results (e.g., V3 HIGH reduces D).

## Constraints / Guardrails
- **Unresolved Cases**: Rules for V1 EQUAL/HIGH, V2 EQUAL/HIGH, and V3 EQUAL/HIGH remain untested and may vary.
- **Consistency**: Relies on the shared skill's delta logic for all valve comparisons.
- **Clamping**: Negative results are set to 0 as per the shared skill's constraints.

## Output
Updated water levels in [A, B, C, D] order after applying the inferred valve action's delta vector.
