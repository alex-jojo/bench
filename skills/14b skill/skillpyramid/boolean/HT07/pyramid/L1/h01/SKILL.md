---
name: HT-ht07-h01
description: |
  **Skill:**
---

Delegate to the default Qinglan Hotel selection logic when all six conditions (a-f) are false, leveraging a shared atomic capability.

**Supporting Trajectory ID:** H01

# Default Qinglan Hotel Selection (HT-ht07-h01)

## Purpose
Determine the default hotel selection as Qinglan Hotel by reusing a shared fallback operation when all six conditions (a-f) are false.

## When to Use
This skill is used when none of the six conditions (a-f) are met, and the default fallback logic is required.

## Inputs / Expected Context
- All six conditions (a-f) must be explicitly false.
- No higher-priority conditions (a, b, c) have been triggered in the evaluation sequence.

## Workflow
1. Verify that all six conditions (a-f) are false through explicit evaluation.
2. [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: Qinglan Hotel selection]
3. Confirm the selection aligns with historical data where Qinglan Hotel was the correct label under these conditions.

## Verification
- Ensure all six conditions (a-f) are explicitly false.
- Confirm the output matches the result of the reused default-qinglan-hotel-selection skill.

## Constraints / Guardrails
- Only applicable as a final fallback when all six conditions (a-f) are false.
- Does not override higher-priority conditions that may have been evaluated earlier.

## Output
Qinglan Hotel is selected as the default option when all six conditions (a-f) are false.
