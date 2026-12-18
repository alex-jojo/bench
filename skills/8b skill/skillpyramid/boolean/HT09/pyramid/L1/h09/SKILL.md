---
name: HT-ht09-h09
description: |
  Selects a hotel using shared condition-checking logic with specific overrides for condition b scenarios.
---

# HT-ht09-h09 Hotel Selector

## Purpose
Selects a hotel by evaluating trip conditions using shared condition-checking logic with specific overrides for condition b scenarios.

## When to Use
When conditions a, b, c must be evaluated sequentially to determine a hotel selection, with special handling for condition b overrides.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mappings for conditions (from shared logic)
- Trip itinerary details (arrival time, meeting schedule)

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c are evaluated | provides: hotel selection via condition priority]
2. If condition `b` is true and condition `a` is false, the selected hotel is not Yunbo Hotel. This override ensures compliance with observed feedback that Yunbo Hotel is invalid in this specific condition combination.

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic, with explicit validation that Yunbo Hotel is excluded when condition b is true and a is false.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- Explicit override: When condition b is true and a is false, Yunbo Hotel is not selected.
- Must be paired with condition-specific hotel mappings for accurate results.

## Output
The hotel selected based on the first true condition or default logic, with condition b overrides applied.
