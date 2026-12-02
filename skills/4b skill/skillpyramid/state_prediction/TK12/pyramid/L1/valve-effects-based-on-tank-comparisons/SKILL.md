---
name: valve-effects-based-on-tank-comparisons
description: |
  **Skill Output:**
---

**Skill Output:**

This skill abstracts the common procedural pattern of valve effects determined by tank comparisons. Each valve's impact on all four tanks is derived from the comparison of its assigned pair (V1:A/B, V2:B/C, V3:C/D), with specific delta changes applied based on the comparison result (HIGH, EQUAL, LOW). The process involves:

1. **Comparison Evaluation**: Determine the relationship between the assigned tanks (HIGH if left > right, EQUAL if equal, LOW if left < right).
2. **Delta Application**: Apply fixed changes to all four tanks based on the comparison result. Changes are applied simultaneously and clamped to zero if negative.
3. **Unresolved Cases**: While most rules are tested, some scenarios (e.g., EQUAL comparisons for V1/V2/V3) remain unverified and require further evidence.

**Key Pattern:**
- Valve effects are strictly determined by the comparison of its assigned tanks.
- Changes to all four tanks are consistent with the comparison outcome, though specific deltas vary across skills.
- The skill serves as a general framework for lower-level skills to derive their rules from observed patterns.

**Purpose:**
To encapsulate the shared mechanism of valve effects based on tank comparisons, enabling lower-level skills to build on this abstract pattern while preserving their unique rules.

# Valve Effects Based on Tank Comparisons

## Purpose
Provides a high-level framework for determining valve effects based on comparisons between assigned tanks, enabling lower-level skills to derive specific rules from this abstract pattern.

## When to Use
When determining the effect of a valve (V1, V2, or V3) based on the comparison of its assigned tanks (A/B, B/C, or C/D), with fixed delta changes applied based on the comparison result (HIGH, EQUAL, or LOW).

## Inputs / Expected Context
- Current levels of tanks A, B, C, D.
- The specific valve to open (V1, V2, or V3).
- The comparison result between the assigned tanks (HIGH, EQUAL, or LOW).

## Workflow
1. **Evaluate Comparison**: Compare the assigned tanks (e.g., A and B for V1) to determine the relationship (HIGH, EQUAL, or LOW).
2. **Apply Delta Changes**: Use predefined delta rules for the valve and comparison result to modify all four tanks simultaneously.
3. **Clamp Values**: Ensure all tank levels are non-negative by clamping any negative values to zero.
4. **Output Result**: Return the updated levels of all four tanks after applying the valve's effect.

## Verification
- Confirm that the delta changes are applied correctly based on the comparison result.
- Validate that all tank levels are clamped to zero if negative.
- Ensure the framework supports the derivation of specific rules by lower-level skills.

## Constraints / Guardrails
- Delta changes are fixed per comparison and valve, as defined by lower-level skills.
- Clamping is applied to ensure tank levels remain non-negative.
- Unresolved cases (e.g., EQUAL comparisons) require further evidence or refinement.

## Output
The resulting levels of all four tanks after applying the valve's effect based on the comparison of its assigned tanks.
