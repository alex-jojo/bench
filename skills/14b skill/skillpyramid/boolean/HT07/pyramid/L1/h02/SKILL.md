---
name: HT-ht07-h02
description: |
  **Skill for Future Cases:** Select non-Qinglan Hotel when condition a is true, with fallback to default Qinglan Hotel when all conditions are false.
---

# HT-ht07-h02 Hotel Selection

## Purpose
Determine the correct hotel selection when condition a (meeting before 09:00) is true or when all conditions (a-f) are false.

## When to Use
This skill is used when:
- Condition a is true (meeting starts before 09:00), or
- All six conditions (a-f) are false.

## Inputs / Expected Context
- Evaluation of conditions a-f in order (a → b → c → default).
- Historical feedback confirming Qinglan Hotel is excluded when a is true.

## Workflow
1. Verify condition a is true (meeting starts before 09:00).
   - If true, select a hotel other than Qinglan (Songting, Yunbo, or Hechuan).
2. If condition a is false, check if all six conditions (a-f) are explicitly false.
   - If all are false, [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection].
3. If neither a nor the default applies, unresolved mappings for conditions d/e require further data.

## Verification
- Confirm condition a is true and Qinglan Hotel is excluded when applicable.
- Validate that default-qinglan-hotel-selection is reused when all conditions are false.
- Ensure historical feedback aligns with exclusion of Qinglan when a is true.

## Constraints / Guardrails
- Does not override condition-specific rules for b, c, d, or e.
- Only applies when a is true or all conditions are false.

## Output
- Songting, Yunbo, or Hechuan Hotel when a is true.
- Qinglan Hotel when all conditions (a-f) are false.
