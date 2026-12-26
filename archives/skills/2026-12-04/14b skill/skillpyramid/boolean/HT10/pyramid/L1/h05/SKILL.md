---
name: HT-ht10-h05
description: |
  Hotel selection for instance H05 using condition evaluation logic
---

# Hotel Selection for Instance H05

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings, using structured evaluation logic.

## When to Use
When processing a trip itinerary where:
- The lead guest is visiting the destination for the first time (e)
- Arrival is via a high-speed train (b)
- The stay spans at least three consecutive nights (c)
- The first meeting starts strictly before 09:00 on the morning after check-in (a)
- Arrival is before 22:00 on the check-in date (d)
- Only the lead guest is traveling (f)

## Inputs / Expected Context
- Trip itinerary details including check-in date/time, meeting schedule, travel mode, arrival time, destination visit status, and group size
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating conditions a-f | provides: hotel selection based on first true condition]
2. For this specific instance, conditions a (meeting before 09:00), e (first visit), and c (3+ nights) are true. However, condition a is evaluated first and takes precedence.
3. The default hotel (Hechuan Hotel) is ruled out as it was submitted incorrectly for this case.

## Verification
Confirm that the selected hotel corresponds to condition a (meeting before 09:00) and not the default, using the condition-evaluation-logic framework.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c → d → e → f
- Default hotel (Hechuan Hotel) is only used when all conditions are false
- Condition a takes precedence over e and c in this instance

## Output
A selected hotel from the set {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on condition a being true, with Hechuan Hotel explicitly ruled out for this case.
