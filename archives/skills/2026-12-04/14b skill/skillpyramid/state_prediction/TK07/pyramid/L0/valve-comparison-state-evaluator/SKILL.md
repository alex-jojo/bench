---
name: valve-comparison-state-evaluator
description: |
  Evaluates relative tank states (HIGH/EQUAL/LOW) for valve actions
---

# Valve Comparison State Evaluator

## Purpose
Determine the relative state (HIGH, EQUAL, or LOW) between assigned tanks for a valve action (V1: A-B, V2: B-C, V3: C-D) based on current water levels.

## When to Use
Before applying any valve action to determine the comparison state between assigned tanks for V1, V2, or V3.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. Identify assigned tanks based on valve:
   - V1: Compare A (left) and B (right)
   - V2: Compare B (left) and C (right)
   - V3: Compare C (left) and D (right)
2. Compare left tank level to right tank level:
   - If left > right → HIGH
   - If left == right → EQUAL
   - If left < right → LOW
3. Return the determined comparison state

## Verification
- Confirm comparison is between correct tanks for specified valve
- Ensure state (HIGH/EQUAL/LOW) accurately reflects relative levels

## Constraints / Guardrails
- Only valid for valves V1, V2, or V3
- Does not modify tank levels, only evaluates comparison state

## Output
Comparison state (HIGH, EQUAL, or LOW) between assigned tanks for specified valve
