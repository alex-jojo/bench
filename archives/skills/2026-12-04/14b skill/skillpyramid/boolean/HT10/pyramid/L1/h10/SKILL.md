---
name: HT-ht10-h10
description: |
  **Instance-Specific Condition Mapping:**
---

Maps condition **a** (early morning meeting after check-in) to **Qinglan Hotel** via the shared evaluation logic.

# HT-10 Hotel Selection Rule

## Purpose
Select **Qinglan Hotel** when condition **a** (meeting before 09:00 the day after check-in) is the first true condition in the evaluation sequence.

## When to Use
When processing trip itineraries where:
- The lead guest has a meeting starting strictly before 09:00 the day after check-in
- All other conditions (b-f) are false or evaluated after a
- The default hotel is only used if all conditions are false

## Inputs / Expected Context
- Trip itinerary with check-in date/time, meeting schedule, and arrival details
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel
- [reuse skill: condition-evaluation-logic | when: evaluating conditions a-f | provides: hotel selection based on first true condition]

## Workflow
1. Trigger the **condition-evaluation-logic** with the trip itinerary
2. The logic evaluates conditions in order: a → b → c → d → e → f
3. If **a** is the first true condition (meeting before 09:00 the day after check-in), **Qinglan Hotel** is selected
4. If no conditions are true, the default hotel is used

## Verification
Confirm that:
- The evaluation sequence strictly follows a → b → c → d → e → f
- **Qinglan Hotel** is selected only when **a** is the first true condition
- The default hotel is used when all conditions are false

## Constraints / Guardrails
- Condition **a** must be evaluated before any other conditions
- The evaluation order cannot be altered
- The default hotel is only used as a fallback when all conditions are explicitly false

## Output
**Qinglan Hotel** if condition **a** is the first true condition, or the default hotel if all conditions are false.
