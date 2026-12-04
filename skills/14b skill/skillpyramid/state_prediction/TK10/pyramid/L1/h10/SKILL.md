---
name: state-prediction-tk10-h10
description: |
  Skill: Valve Adjustment Based on Tank Comparison (Delegates to Shared Logic)
---

# Valve Adjustment Based on Tank Comparison

## Purpose
Delegate tank level adjustments to the shared `tank-comparison-level-adjustment` skill, which evaluates valve-specific tank comparisons and applies predefined changes.

## When to Use
When opening a valve (V1, V2, or V3) and needing to adjust tank levels based on the comparison state of its assigned pair (A/B, B/C, C/D).

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve opened | provides: updated tank levels]
2. Verify that the returned levels match the valve-specific rules observed in trajectory H10:
   - V1 (A/B): HIGH → B decreases by 1
   - V2 (B/C): HIGH → B decreases by 1
   - V3 (C/D): EQUAL → D decreases by 1

## Verification
- Confirm the shared skill's output aligns with trajectory H10 examples
- Ensure no tank level falls below 0
- Validate that only the valve's assigned tanks are modified (A/B for V1, B/C for V2, C/D for V3)

## Constraints / Guardrails
- Only one valve is active at a time
- Unexplained changes to non-assigned tanks (e.g., A in Step 1) remain unmodeled
- Negative levels are clamped to 0 via the shared skill

## Output
The updated water levels of all four tanks [A, B, C, D] after applying valve-specific adjustments through the shared comparison logic
