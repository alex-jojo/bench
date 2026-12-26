---
name: valve-comparison-level-prediction
description: |
  **Abstract Skill: Predict Tank Levels via Valve-Driven Comparison Rules**
---

# Valve-Driven Level Prediction Based on Tank Comparisons

## Purpose
Provide a high-level framework for predicting tank levels when a single valve is opened, based on comparisons between its assigned tanks.

## When to Use
When a valve (V1/V2/V3) is opened, and its effect depends on the comparison between its two connected tanks (HIGH, EQUAL, LOW).

## Inputs / Expected Context
- Current tank levels [A, B, C, D].
- Active valve (V1: A/B, V2: B/C, V3: C/D).
- Comparison result between the valve's two tanks (HIGH, EQUAL, LOW).

## Workflow
1. **Compare Tanks**: Determine the relationship between the two tanks controlled by the valve (HIGH if left > right, EQUAL if equal, LOW if left < right).
2. **Apply Valve Rules**: Use the valve's predefined rules for the comparison type to calculate changes for the two tanks.
3. **Update Levels**: Adjust the tanks' levels simultaneously, clamping values to ≥0.
4. **Validate**: Ensure changes align with observed patterns and unverified cases are noted.

## Verification
- Confirm that changes follow the valve's rules for the comparison type.
- Check that tank levels remain non-negative after adjustments.
- Track unverified cases (e.g., V2 HIGH, V3 HIGH) for future validation.

## Constraints / Guardrails
- Only one valve is active at a time.
- Changes are applied simultaneously to all affected tanks.
- Unverified cases (e.g., V2 HIGH, V3 HIGH) require further data.
- Tank levels cannot drop below zero.

## Output
Predicted tank levels [A, B, C, D] after the valve's effect, with notes on unverified cases and assumptions.
