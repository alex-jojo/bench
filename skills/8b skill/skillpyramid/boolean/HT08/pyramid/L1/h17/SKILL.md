---
name: HT-ht08-h17
description: |
  Selects Hechuan Hotel when the lead guest's first visit condition (e = true) is met, using the standardized condition evaluation workflow.
---

# Hotel Selection for First-Time Visitors

## Purpose
Selects **Hechuan Hotel** when the lead guest's first visit condition (e = true) is met, using the standardized condition evaluation workflow.

## When to Use
- When the lead guest is visiting the destination city for the first time (e = true)
- When conditions a, b, c, or their negations are explicitly met
- When the default fallback is required

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a, b, c are evaluated | provides: first true condition or default]
2. If **e = true** (first visit), override the workflow result with **Hechuan Hotel**
3. Otherwise, use the hotel selection from the condition-evaluation-workflow

## Verification
- Confirm the workflow evaluates conditions a → b → c in sequence
- Validate **Hechuan Hotel** is selected when e = true
- Ensure workflow result is used when e = false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c)
- Overrides workflow default when e = true (first visit)
- Assumes conditions are mutually exclusive when multiple are true
- Does not handle hotel-specific mappings for non-e conditions

## Output
- **Hechuan Hotel** when e = true (first visit)
- Hotel selection from condition-evaluation-workflow when e = false
