---
name: HT-ht02-h19
description: |
  Select Qinglan Hotel when condition d (arrival at or after 22:00 on check-in date) and c (three consecutive nights) are true, using core condition evaluation logic
---

# Hotel Selection for Instance H19

## Purpose
Determine the correct contract hotel for a business trip itinerary by evaluating conditions d and c, with Qinglan Hotel as the mapped outcome when both are true.

## When to Use
When the lead guest arrives at or after 22:00 on the check-in date (d = true) and the stay spans three consecutive nights (c = true), and no higher-priority conditions (a, b) are true.

## Inputs / Expected Context
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)
- Hotel mapping for condition c: Qinglan Hotel
- Hotel mapping for condition d: Qinglan Hotel (as per instance-specific rules)
- Default hotel selection rule (managed by higher-level skills)

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: conditions a-f are evaluated in sequence | provides: hotel selection based on first true condition]
2. Confirm that conditions a and b are false (no early meeting or intercity train as final leg).
3. Verify that condition c (three consecutive nights) is true.
4. Confirm that condition d (arrival at or after 22:00 on check-in date) is true.
5. Since c and d both map to Qinglan Hotel, the core evaluation logic will select Qinglan Hotel as the first true condition in the sequence.

## Verification
Ensure that the core evaluation logic was used and that Qinglan Hotel was selected based on the truth of conditions c and d, with no higher-priority conditions overriding the selection.

## Constraints / Guardrails
- Must follow the strict evaluation order a → b → c → d → e → f.
- Condition c takes precedence over d in the sequence.
- Hotel mappings for conditions must be explicitly defined in higher-level skills.

## Output
Qinglan Hotel, selected when conditions c and d are true and no higher-priority conditions apply.
