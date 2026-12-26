---
name: valve-driven-tank-state-prediction-framework
description: |
  A high-level framework for predicting tank levels based on valve operations and comparative tank levels.
---

# Valve-Driven Tank State Prediction Framework

## Purpose
Provides a generalized approach to predict tank levels when valves are opened, based on pairwise comparisons between connected tanks.

## When to Use
When determining the effect of valve operations (V1-A/B, V2-B/C, V3-C/D) on tank levels based on comparative tank levels (HIGH, EQUAL, LOW).

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Active valve (V1, V2, or V3)
- Comparison between the two tanks connected to the valve (HIGH, EQUAL, LOW)

## Workflow
1. Identify the valve and its connected tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the two connected tanks to determine the comparison result (HIGH, EQUAL, LOW).
3. Apply the valve's predefined effect based on the comparison:
   - **HIGH**: Increase the higher tank by +1, leave the lower tank unchanged.
   - **EQUAL**: Increase the second tank by +1, leave the first tank unchanged.
   - **LOW**: Decrease the lower tank by -1, increase the higher tank by +1.
4. Clamp all tank levels to zero if they drop below zero.
5. Update the tank levels accordingly.

## Verification
- Check that tank levels are updated according to the valve's effect and comparison.
- Ensure no tank level drops below zero.
- Validate that the predicted levels match the observed outcomes in trajectories.

## Constraints / Guardrails
- Valves only affect their connected tanks.
- Comparison results must be determined based on the current tank levels before the valve is opened.
- Tank levels are clamped to zero if they drop below zero.
- The effect of each valve is determined solely by the comparison between its connected tanks.

## Output
Predicted tank levels [A, B, C, D] after applying the valve's effect based on the comparison between its connected tanks.
