---
name: HT-ht07-h07
description: |
  Selects Yunbo Hotel when the lead guest's first visit (e) is true and no higher-priority conditions (a, b, c) are met, with a fallback to Songting Hotel if condition a is true, using the hotel-selection-condition-evaluation skill.
---

# HT-ht07-h07 - Yunbo Hotel on First Visit

## Purpose
Selects Yunbo Hotel when the lead guest's first visit (e) is true and no higher-priority conditions (a, b, c) are met, with a fallback to Songting Hotel if condition a is true, using the hotel-selection-condition-evaluation skill.

## When to Use
When condition e (first visit) is true, and conditions a, b, c are false. If condition a is true, reuse the Songting Hotel rule via the hotel-selection-condition-evaluation skill.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: conditions a-f are evaluated | provides: contract hotel]

## Verification
- Confirm condition a is true before reusing the Songting Hotel rule
- Ensure conditions b-f are evaluated in order if condition a is false
- Validate hotel selection matches the first true condition or default

## Constraints / Guardrails
- Only applicable when condition e is true and conditions a, b, c are false
- Preserves original condition evaluation order (a > e > b > c > d > f)
- Does not conflict with other condition-based hotel selections

## Output
"Yunbo Hotel" (if condition e is true and a, b, c are false) or "Songting Hotel" (if condition a is true) or "Qinglan Hotel" (if all conditions are false)
