---
name: HT-ht07-h20
description: |
  Determines the correct hotel based on check-in conditions and first-visit criteria, delegating to a shared condition evaluation skill.
---

# HT-ht07-h20: Hotel Selection for Check-In Conditions

## Purpose
Selects the appropriate hotel based on check-in conditions, prioritizing first-visit and multi-night stays by delegating to a shared evaluation skill.

## When to Use
When the booking covers at least three consecutive nights (condition c) and the lead guest is visiting the city for the first time (condition e), and no higher-priority conditions override this rule.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: condition a is true | provides: Songting Hotel or first true condition's hotel]
2. If condition a is false, evaluate conditions b, c, d, e, f in order. Use the first true condition's hotel.
3. If conditions b and d are false, check condition c (3-night stay) and condition e (first visit). If both are true, select Hechuan Hotel.
4. If none of the above conditions are true, use the default hotel selection (Hechuan Hotel).

## Verification
- Confirm meeting time is strictly before 09:00 (if condition a is true)
- Ensure no higher-priority conditions (b, d, c, e) override the selection
- Validate hotel selection matches the first true condition or default
- Confirm Hechuan Hotel is selected when conditions c and e are true

## Constraints / Guardrails
- Only applicable when condition a is false and other conditions are evaluated in order
- Preserves original condition evaluation order
- Does not conflict with other condition-based hotel selections
- Assumes condition a is checked first before other conditions

## Output
"Hechuan Hotel" when conditions c and e are true, or "Songting Hotel" when condition a is true and not overridden.
