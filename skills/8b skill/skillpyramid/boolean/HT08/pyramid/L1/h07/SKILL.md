---
name: ht-ht08-h07
description: |
  Selects the appropriate hotel when condition **c** (three consecutive nights) is true by leveraging the condition-evaluation-workflow
---

# Hotel Selection for Condition C

## Purpose
Selects the appropriate hotel when condition **c** (three consecutive nights) is true by leveraging the condition-evaluation-workflow.

## When to Use
- When evaluating hotel options for trips meeting condition **c**
- When conditions a, b, c, or their negations are explicitly met
- When the default fallback is required

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → b → c are evaluated | provides: first true condition's hotel selection]
2. If condition **c** is confirmed as true through the shared process:
   - Select the hotel designated for **c** (not "Songting Hotel")
3. If all conditions are false, use the default fallback hotel

## Verification
- Confirm the shared process correctly identifies condition **c** as true
- Validate the hotel selection avoids "Songting Hotel" for **c**-related cases
- Ensure conditions are evaluated in the correct order (a → b → c)

## Constraints / Guardrails
- Relies on the condition-evaluation-workflow for condition checking
- Assumes condition **c** is mutually exclusive with other conditions when true
- Does not handle hotel-specific mappings; delegates to the shared process

## Output
- Hotel designated for condition **c** when applicable
- Default fallback hotel if all conditions are false
