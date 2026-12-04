---
name: state-prediction-tk07-h15
description: |
  Provisional Skill for Valve Effects with Comparison Delegation
---

# Provisional Valve Effects Skill (H15)

## Purpose
Apply valve-specific water level changes based on pre-defined rules for observed comparison states (LOW, HIGH, EQUAL), using a delegated comparison state evaluator.

## When to Use
When applying a single valve action (V1, V2, or V3) and the comparison state between assigned tanks matches a tested case (e.g., V2 in LOW).

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. [reuse skill: valve-comparison-state-evaluator | when: determining comparison state | provides: HIGH/EQUAL/LOW for assigned tanks]
2. Identify the valve's assigned tanks:
   - V1: A (left) and B (right)
   - V2: B (left) and C (right)
   - V3: C (left) and D (right)
3. Apply changes based on the comparison state and valve:
   - **V1 (A-B comparison):**
     - If state is LOW (A < B): Decrease B by 1
   - **V2 (B-C comparison):**
     - If state is LOW (B < C): Decrease A by 1, Increase B by 1, Decrease C by 1
   - **V3 (C-D comparison):**
     - If state is HIGH (C > D): Increase A by 1, Decrease B by 1, Increase C by 1
4. Clamp any negative tank levels to 0 after applying changes
5. Return the new water levels for all four tanks

## Verification
- Confirm the comparison state evaluator is called first
- Validate that changes match the pre-defined rules for tested cases
- Ensure negative values are clamped to 0

## Constraints / Guardrails
- Only applies rules for tested comparison states (V1-LOW, V2-LOW, V3-HIGH)
- Does not assume effects for untested cases (e.g., V1-HIGH, V2-EQUAL)
- All tank level changes occur simultaneously

## Output
New water levels for tanks A, B, C, D after applying valve action, with negative values clamped to 0
