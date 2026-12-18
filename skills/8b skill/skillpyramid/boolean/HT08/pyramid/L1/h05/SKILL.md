---
name: HT-ht08-h05
description: |
  Determines the correct hotel when condition a (early meeting) is true, excluding "Songting Hotel" based on feedback
---

# Hotel Selection for Condition a

## Purpose
Selects the appropriate hotel when condition **a** (meeting before 09:00 next day) is true, while explicitly excluding "Songting Hotel" based on feedback.

## When to Use
- When condition **a** is satisfied (meeting at 08:30)
- When "Songting Hotel" must be ruled out for this scenario
- When the default fallback is not applicable

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a→b→c evaluated | provides: first true condition]
2. If condition **a** is true:
   - Exclude "Songting Hotel" as per feedback
   - Apply the hotel mapping for condition **a** (unresolved, requires further observations)
3. If condition **a** is false:
   - Follow the shared process to determine the correct hotel

## Verification
- Confirm "Songting Hotel" is excluded when condition **a** is true
- Validate the shared process correctly identifies the first true condition
- Ensure the workflow delegates to the shared process for condition evaluation

## Constraints / Guardrails
- Explicitly excludes "Songting Hotel" for condition **a** based on feedback
- Relies on the shared process for condition evaluation logic
- Assumes condition **a** is the only applicable condition in this scenario
- Does not handle hotel mappings for conditions other than **a**

## Output
- Hotel selection for condition **a** (excluding "Songting Hotel")
- Delegates to shared process for other conditions
