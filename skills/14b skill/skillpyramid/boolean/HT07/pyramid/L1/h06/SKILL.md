---
name: HT-ht07-h06
description: |
  Select Songting Hotel when condition b (train as final intercity leg) is true, with local reuse of default Qinglan Hotel logic.
---

# Train-Based Songting Hotel Selection

## Purpose
Select Songting Hotel when the lead guest's final intercity leg is a train (condition `b` is true), with fallback to default Qinglan Hotel evaluation logic.

## When to Use
This skill is used when:
- The lead guest's final intercity leg is a train (condition `b` is true).
- No higher-priority conditions (a, c) are met.
- The default Qinglan Hotel selection is required if all six conditions (a-f) are false.

## Inputs / Expected Context
- The lead guest's final intercity leg is a train (condition `b` is true).
- All other conditions (a, c, d, e, f) are false or not applicable.
- Access to the default Qinglan Hotel selection logic.

## Workflow
1. Verify that the lead guest's final intercity leg is a train (condition `b` is true).
2. Confirm that no higher-priority conditions (a, c) are true.
3. [reuse skill: default-qinglan-hotel-selection | when: all six conditions (a-f) are false | provides: fallback hotel selection]
4. Select Songting Hotel as the result.

## Verification
- Ensure condition `b` is explicitly true.
- Confirm that no higher-priority conditions (a, c) are true.
- Validate that the reuse reference to default-qinglan-hotel-selection correctly applies only when all six conditions (a-f) are false.

## Constraints / Guardrails
- This skill only applies when condition `b` is true and higher-priority conditions are false.
- The reuse reference to default-qinglan-hotel-selection is only relevant when all six conditions (a-f) are false.

## Output
Songting Hotel is selected when condition `b` is true, with fallback logic to Qinglan Hotel if all six conditions (a-f) are false.
