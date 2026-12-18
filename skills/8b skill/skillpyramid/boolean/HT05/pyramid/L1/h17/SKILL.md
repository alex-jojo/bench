---
name: ht-ht05-h17
description: |
  Determines the hotel selection based on condition a (meeting before 09:00 on check-in day) using the standardized condition evaluation process.
---

# HT-ht05-h17: Condition A Hotel Mapping

## Purpose
Selects **Yunbo Hotel** when condition **a** (meeting starts strictly before 09:00 on the day after check-in) is true, leveraging the standardized condition evaluation process.

## When to Use
When evaluating itineraries where a meeting occurs strictly before 09:00 on the day after check-in, and condition **a** is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- A valid condition **a** evaluation result (true or false).
- Access to the standardized condition evaluation process for sequential condition checking.

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition a is true | provides: hotel selection]
2. If condition **a** is true, apply the mapped hotel **Yunbo Hotel** as per the evaluation process.

## Verification
Confirm that **Yunbo Hotel** is selected only when condition **a** is true and all prior conditions (b, c, d, e, f) are false.

## Constraints / Guardrails
- Only applicable when condition **a** is explicitly true.
- Does not override the standardized evaluation order or other conditions.

## Output
The hotel **Yunbo Hotel** if condition **a** is true and all prior conditions are false.
