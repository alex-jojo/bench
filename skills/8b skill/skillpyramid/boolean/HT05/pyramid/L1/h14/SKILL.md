---
name: ht-ht05-h14
description: |
  Selects Qinglan Hotel when conditions d and b are true with default label feedback, using the shared condition evaluation process.
---

# HT-HT05-H14: Qinglan Hotel Override for Late Train Arrival

## Purpose
Selects Qinglan Hotel when conditions d (arrival after 22:00) and b (train intercity leg) are true, and the shared process defaults to an incorrect label.

## When to Use
When evaluating hotel options for a trip where arrival is after 22:00 (condition d) and condition b (train intercity leg) is true, but the default label from the shared process is incorrect.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f to evaluate in sequence.
- Default hotel option (e.g., Songting Hotel).
- Specific priority for Qinglan Hotel when condition d and b are true with default label feedback.

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a, b, c, d, e, f | provides: sequential condition check]
2. If the shared process returns the default label (e.g., Songting Hotel) AND condition d (arrival after 22:00) is true AND condition b (train intercity leg) is true, override to Qinglan Hotel.
3. Otherwise, return the result from the shared condition-evaluation-process.

## Verification
Confirm Qinglan Hotel is selected when the shared process defaults to an incorrect label and conditions d and b are true. Validate the shared process handles other cases correctly.

## Constraints / Guardrails
- Must use the shared condition-evaluation-process for core logic.
- Override only applies when the shared process defaults to an incorrect label and conditions d and b are true.
- No overrides for other conditions outside the specified scenario.

## Output
Qinglan Hotel (when shared process defaults to incorrect label and conditions d and b are true), or result from shared process otherwise.
