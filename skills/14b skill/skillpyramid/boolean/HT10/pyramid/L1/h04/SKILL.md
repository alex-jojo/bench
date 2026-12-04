---
name: HT-ht10-h04
description: |
  Condition-a hotel mapping for Qinglan Hotel
---

# Condition-a Hotel Mapping (Qinglan Hotel)

## Purpose
Define the rule that maps condition **a** (meeting starts strictly before 09:00 the morning after check-in) to **Qinglan Hotel** when true.

## When to Use
When evaluating business trip itineraries and condition **a** is true, this skill is used to select **Qinglan Hotel** as the contract hotel.

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule)
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
1. Evaluate if condition **a** is true using the **condition-evaluation-logic** skill.
2. If **a** is true, select **Qinglan Hotel**.
3. If **a** is false, defer to subsequent conditions in the evaluation sequence via the **condition-evaluation-logic** framework.

## Verification
Confirm that **Qinglan Hotel** is selected when **a** is true, and that the evaluation sequence correctly defers to other conditions when **a** is false.

## Constraints / Guardrails
- Only applies when condition **a** is explicitly true.
- Must be evaluated in the strict sequence **a → b → c → d → e → f**.
- Does not override earlier conditions in the sequence.

## Output
- **Qinglan Hotel** when condition **a** is true.
- Delegation to **condition-evaluation-logic** for further condition checks when **a** is false.
```

```text
[reuse skill: condition-evaluation-logic | when: condition a is true | provides: hotel selection based on ordered condition evaluation]
