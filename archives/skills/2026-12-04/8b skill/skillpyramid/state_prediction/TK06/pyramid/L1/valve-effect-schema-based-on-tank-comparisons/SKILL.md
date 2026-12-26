---
name: valve-effect-schema-based-on-tank-comparisons
description: |
  High-level schema for predicting tank level adjustments based on valve operations and pairwise tank comparisons
---

# Valve Effect Schema Based on Tank Comparisons

## Purpose
Provides a generalized framework for determining how valve operations adjust tank levels based on comparisons between connected tanks. Each valve's effect is defined by its specific rules for HIGH, LOW, and EQUAL comparisons, with simultaneous adjustments to connected tanks.

## When to Use
When predicting the outcome of opening a single valve (V1, V2, or V3) in a system of four tanks (A, B, C, D), based on the relative levels of its connected tanks before the operation.

## Inputs / Expected Context
- Current levels of tanks A, B, C, D in [A, B, C, D] order
- Valve to open (V1, V2, or V3)
- Tank comparison result (HIGH, LOW, or EQUAL) between the valve's connected tanks

## Workflow
1. **Evaluate Comparison:** Determine the relationship between the connected tanks (HIGH, LOW, or EQUAL) before opening the valve.
2. **Apply Valve Rules:** Use the valve-specific rules for the comparison type to calculate changes:
   - **V1 (A & B):** Adjust A and B based on A vs. B.
   - **V2 (B & C):** Adjust B and C based on B vs. C.
   - **V3 (C & D):** Adjust C and D based on C vs. D.
3. **Simultaneous Adjustments:** Apply all calculated changes to the tanks at once.
4. **Clamp Levels:** Ensure no tank level drops below zero.

## Verification
- Confirm that the comparison result matches the pre-operation tank levels.
- Validate that all adjustments align with the valve's defined rules for the comparison type.
- Ensure levels are clamped to ≥0 after adjustments.

## Constraints / Guardrails
- Only one valve opens per operation.
- Adjustments are applied simultaneously to all affected tanks.
- Tank levels cannot drop below zero.
- Specific valve rules (e.g., V3's EQUAL case affecting A in some skills) are defined in lower-level skills and must be implemented accordingly.

## Output
- Updated levels of all four tanks after the valve operation, in [A, B, C, D] order.
