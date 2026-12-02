---
name: ht-ht07-h03
description: |
  Excludes Hechuan Hotel when condition a is true using the standardized evaluation process
---

# HT-ht07-h03: Condition a Exclusion Rule

## Purpose
Rules out **Hechuan Hotel** as a valid option when condition **a** (meeting before 09:00) is true, using the standardized condition evaluation process.

## When to Use
When condition **a** is true and the condition-evaluation-process selects **Hechuan Hotel** as the result.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Reuse of condition-evaluation-process to determine initial selection

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition a is true | provides: hotel selection]
2. If the selected hotel is **Hechuan Hotel**, reject it based on observed feedback.
3. Return the next valid hotel option (Songting Hotel, Yunbo Hotel, or Qinglan Hotel) as the correct choice.

## Verification
Confirm **Hechuan Hotel** is excluded when condition **a** is true, and the correct hotel is selected from remaining options.

## Constraints / Guardrails
- Only applies when condition **a** is true.
- Assumes condition-evaluation-process returns **Hechuan Hotel** for condition **a** in this scenario.
- Does not redefine condition priorities; relies on the shared process for evaluation order.

## Output
Selected hotel name (Songting Hotel, Yunbo Hotel, or Qinglan Hotel)
