---
name: state-prediction-tk10-h06
description: |
  Skill: Valve Behavior Based on Tank Comparisons (Delegated to Shared Mechanism)
---

# Valve Behavior Based on Tank Comparisons (Delegated to Shared Mechanism)

## Purpose
Delegate tank level adjustments to the shared `tank-comparison-level-adjustment` skill, which applies trajectory-specific rules for valve comparisons and level changes.

## When to Use
When a valve is opened and its assigned tank pair (V1: A/B, V2: B/C, V3: C/D) needs to be evaluated for level changes based on H06's predefined rules.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)
- H06-specific adjustment rules for valve-comparison state pairs (e.g., V1-A/B LOW → B-1, D+1)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve opened | provides: updated tank levels based on H06 rules]
2. Verify that the shared skill's output matches H06's predefined adjustments for tested scenarios (e.g., V1-A/B LOW, V3-C/D HIGH).

## Verification
- Confirm shared skill output aligns with H06's documented rules for tested scenarios
- Ensure untested scenarios (e.g., V1-A/B HIGH, V2-B/C LOW) are explicitly marked as unresolved
- Validate no tank levels fall below 0 after adjustments

## Constraints / Guardrails
- Only one valve is active at a time
- H06-specific rules must be preserved in input context for shared skill
- Changes apply to all tanks simultaneously
- Negative levels are clamped to 0

## Output
The updated water levels of all four tanks [A, B, C, D] after applying H06's valve-specific adjustments through the shared comparison mechanism
