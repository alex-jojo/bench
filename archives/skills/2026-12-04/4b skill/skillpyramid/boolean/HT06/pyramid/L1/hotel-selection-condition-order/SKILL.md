---
name: Hotel-Selection-Condition-Order
description: |
  A high-level pattern for selecting hotels based on sequential condition evaluation, prioritizing the first true condition and defaulting to a fallback when none apply.
---

# Hotel Selection via Condition Evaluation

## Purpose
A hierarchical task schema for selecting hotels based on condition-based decision-making, ensuring the first applicable rule determines the outcome.

## When to Use
- When evaluating hotel contracts for business trips
- When conditions (a-f) need to be checked in order of priority
- When a default fallback is required for unmet conditions

## Inputs / Expected Context
- A business trip itinerary with check-in date, meeting times, transportation details, and stay duration
- Condition status for a-f (true/false)
- Available hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Evaluate conditions in order: a → b → c → d → e → f
2. Apply the first true condition's hotel mapping
3. If no conditions are true, use the default hotel (Qinglan)
4. Ensure all conditions are checked in sequence, with earlier conditions overriding later ones

## Verification
- Confirm the first true condition was evaluated
- Validate the hotel matches the condition's mapping
- Verify the default was used only when all conditions were false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a first)
- Default applies only when all conditions are false
- No conflicting mappings between conditions
- All conditions are mutually exclusive in their application

## Output
A hotel contract selection based on the first true condition from a-f, or the default when none apply.
