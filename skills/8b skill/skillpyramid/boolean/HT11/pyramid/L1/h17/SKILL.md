---
name: hotel-selection-with-condition-a-exclusion
description: |
  Selects the correct hotel when condition a is true, ensuring "Yunbo Hotel" is excluded based on specific rules.
---

# Hotel Selection with Condition a Exclusion

## Purpose
Selects the correct hotel when condition a is true, ensuring "Yunbo Hotel" is excluded based on specific rules.

## When to Use
- When evaluating hotel options with condition a (meeting before 09:00 on check-in day)
- When "Yunbo Hotel" must be excluded if condition a is true

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
2. If the selected hotel is "Yunbo Hotel" and condition a is true:
   - Exclude "Yunbo Hotel" and recheck other conditions or use the default
3. Return the final hotel selection

## Verification
- Confirm the first true condition in the evaluation sequence
- Validate hotel selection excludes "Yunbo Hotel" when condition a is true

## Constraints / Guardrails
- Relies on condition-evaluation-logic for core condition prioritization
- "Yunbo Hotel" exclusion is a task-specific rule applied after shared logic
- Must ensure conditions are evaluated in strict order (a > b > c > d > e > f)

## Output
Hotel name corresponding to the first true condition, excluding "Yunbo Hotel" when condition a is true
