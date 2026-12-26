---
name: HT-ht09-h10
description: |
  Select hotel based on first true condition evaluation for solo travelers with first visit and early morning meetings
---

# Hotel Selection for Solo First-Time Travelers with Early Meetings

## Purpose
Determine the correct hotel for lead guests traveling alone, making their first visit, and with meetings starting before 09:00 on the morning after check-in.

## When to Use
When the lead guest is traveling alone (f is false), has a first visit (e is true), and the meeting starts before 09:00 on the morning after check-in (a is true).

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to conditions [a: Songting Hotel, e AND d: Yunbo Hotel, b: Hechuan Hotel, c: Qinglan Hotel, default: Songting Hotel]
- Confirmation that the shared condition evaluation skill is available

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: conditions a-e are evaluated | provides: first true condition identifier]
2. Map the first true condition identifier to the corresponding hotel using the rule set:
   - a → Songting Hotel
   - e AND d → Yunbo Hotel
   - b → Hechuan Hotel
   - c → Qinglan Hotel
   - default → Songting Hotel
3. Verify the selected hotel matches the rule for the identified condition

## Verification
Confirm the shared skill correctly identifies the first true condition and that the hotel mapping aligns with the rule set for that condition.

## Constraints / Guardrails
- Must use the shared skill for condition evaluation
- Hotel mappings must strictly follow the rule set
- Only applicable when f is false (solo traveler) and e is true (first visit)

## Output
Correct hotel selection based on the first true condition evaluation for solo first-time travelers with early morning meetings
