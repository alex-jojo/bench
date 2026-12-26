---
name: HT-ht07-h11
description: |
  Select Qinglan Hotel when arrival after 22:00 (d = true), three consecutive nights (c = true), and no group travel (f = false), with reuse reference to default fallback logic.
---

# Hotel Selection for H11 Scenario

## Purpose
Determine the appropriate hotel selection based on specific arrival time, stay duration, and group size conditions, with fallback to default Qinglan Hotel selection.

## When to Use
This skill is used when:
- The lead guest arrives after 22:00 on the check-in date (d = true)
- The stay includes three consecutive nights (c = true)
- The lead guest is traveling alone (f = false)
- Conditions a and b are false

## Inputs / Expected Context
- Condition d (arrival after 22:00) is true
- Condition c (three consecutive nights) is true
- Condition f (group travel) is false
- Conditions a and b are false

## Workflow
1. Verify that arrival time (d = true), stay duration (c = true), and group size (f = false) are all met.
2. Confirm that conditions a and b are false and would not override this scenario.
3. [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection]
4. Select Qinglan Hotel as the fallback option when no higher-priority conditions apply.

## Verification
- Ensure that conditions d and c are true, and f is false.
- Confirm that conditions a and b are explicitly false.
- Validate that the default selection logic is applied correctly when no other conditions override it.

## Constraints / Guardrails
- This skill only applies when conditions d, c, and f are met as described.
- Assumes conditions a and b are false and do not override the selection.
- Does not handle cases where other conditions (a, b) are true.

## Output
Qinglan Hotel is selected when the specified conditions are met and no higher-priority conditions apply.
