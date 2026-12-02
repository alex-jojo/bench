---
name: ht-ht07-h19
description: |
  Selects the Hechuan Hotel when condition `a` is true, leveraging the standardized condition evaluation process.
---

# HT-ht07-h19: Hechuan Hotel Selection

## Purpose
Selects the Hechuan Hotel when condition `a` (a meeting starts strictly before 09:00 on the day after check-in) is true, leveraging the standardized condition evaluation process.

## When to Use
When selecting a hotel based on trip itinerary data where condition `a` is true, overriding other conditions due to its priority.

## Inputs / Expected Context
- Condition `a`: Meeting starts strictly before 09:00 on the day after check-in
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition `a` is true | provides: hotel selection]
2. If condition `a` is true, select **Hechuan Hotel** as the mapped outcome for condition `a`.

## Verification
Confirm the selected hotel is **Hechuan Hotel** when condition `a` is true, and the process adheres to the strict evaluation order.

## Constraints / Guardrails
- Only applies when condition `a` is true; other conditions are evaluated via the shared process.
- Assumes the shared process correctly maps condition `a` to Hechuan Hotel.

## Output
Selected hotel name: **Hechuan Hotel**
