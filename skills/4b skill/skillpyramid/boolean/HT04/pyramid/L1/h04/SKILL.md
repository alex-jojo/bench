---
name: ht-ht04-h04-reused
description: |
  Delegates hotel selection logic to shared condition evaluation skill for priority-based contract assignment
---

# Reused Hotel Selection Logic

## Purpose
Delegates hotel selection logic to a shared condition evaluation skill for priority-based contract assignment, ensuring strict condition order enforcement and default fallback

## When to Use
- When selecting hotel contracts based on business trip conditions
- When evaluating itinerary requirements for group travel
- When determining hotel assignments through condition-based prioritization

## Inputs / Expected Context
- Business trip itinerary with check-in dates, meeting times, and travel details
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Priority conditions (a-f) for hotel selection

## Workflow
[reuse skill: condition-evaluation-hotel-selection | when: evaluating hotel selection conditions | provides: hotel contract based on first true condition]
- The shared skill evaluates conditions a-f in sequence
- Applies the first true condition's hotel rule
- Defaults to fourth hotel option if all conditions are false
- Returns selected hotel contract for booking

## Verification
- Confirm the first true condition in the sequence
- Validate that the selected hotel matches the condition's specified rule
- Verify that the default is applied when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
Hotel contract based on first true condition (a-f) or default option
