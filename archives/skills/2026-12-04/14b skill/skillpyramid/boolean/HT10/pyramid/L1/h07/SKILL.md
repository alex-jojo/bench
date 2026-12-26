---
name: HT-ht10-h07
description: |
  Maps conditions c (three consecutive nights) and e (first visit) to Qinglan Hotel via condition evaluation logic.
---

# Condition Mapping for Qinglan Hotel

## Purpose
Define the specific condition-to-hotel mapping for Qinglan Hotel when conditions c (three consecutive nights) and e (first visit) are both true.

## When to Use
When the booking covers three consecutive nights **and** it's the lead guest's first visit to the destination city.

## Inputs / Expected Context
- Trip itinerary details including check-in date/time, meeting schedule, travel mode, arrival time, destination visit status, and group size
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions c and e are true | provides: hotel selection based on ordered condition checks]

## Verification
Confirm that Qinglan Hotel is selected when conditions c (three consecutive nights) and e (first visit) are both true, and the evaluation logic correctly prioritizes this mapping over other conditions in the ordered sequence.

## Constraints / Guardrails
- Only applicable when conditions c and e are explicitly true
- Must be evaluated in the global sequence a → b → c → d → e → f
- No direct implementation of condition checks; relies entirely on the shared evaluation logic

## Output
Qinglan Hotel when conditions c (three consecutive nights) and e (first visit) are both true, as determined by the condition-evaluation-logic.
