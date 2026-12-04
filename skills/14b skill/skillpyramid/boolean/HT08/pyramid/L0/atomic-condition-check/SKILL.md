---
name: atomic-condition-check
description: |
  Shared reusable operation for evaluating individual conditions (a-f) in hotel selection rules.
---

# Atomic Condition Check
## Purpose
Verify a specific business trip condition (a-f) by evaluating one of six predefined atomic checks.

## When to Use
When evaluating any single condition (a-f) in the hotel selection process.

## Inputs / Expected Context
- Condition identifier (a-f)
- Task-specific data for the condition being checked (e.g., meeting time, travel mode, stay duration, etc.)

## Workflow
1. Identify the condition to evaluate (a-f).
2. Execute the corresponding atomic check:
   - a: [reuse skill: check-meeting-early | when: meeting starts before 09:00 | provides: condition a check]
   - b: [reuse skill: check-train-arrival | when: final intercity leg is a train | provides: condition b check]
   - c: [reuse skill: check-three-nights | when: three consecutive nights booked | provides: condition c check]
   - d: [reuse skill: check-late-arrival | when: arrival at or after 22:00 | provides: condition d check]
   - e: [reuse skill: check-first-visit | when: first visit to destination | provides: condition e check]
   - f: [reuse skill: check-group-size | when: group size ≥2 | provides: condition f check]
3. Return the boolean result for the specified condition.

## Verification
- Confirm the correct atomic check is executed based on the condition identifier.
- Validate the input data matches the required format for the specific condition.
- Ensure only one condition is evaluated at a time.

## Constraints / Guardrails
- Only evaluates one condition at a time.
- Does not combine or compare multiple conditions.
- Requires explicit condition identifier as input.

## Output
Boolean value indicating the truth value of the specified condition (a-f).
