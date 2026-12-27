---
name: HT-ht04-h12
description: |
  Delegates hotel selection to shared condition evaluation logic for business trip itineraries
---

# Hotel Selection for Business Trips

## Purpose
Delegates hotel selection decision-making to a shared condition evaluation system that prioritizes specific criteria for business travel

## When to Use
- When selecting hotel contracts for business trips
- When evaluating itinerary conditions for hotel assignments
- When determining hotel options based on travel constraints

## Inputs / Expected Context
- Business trip itinerary details
- Hotel availability information
- Traveler-specific conditions (lead guest status, group size, arrival times)
- Destination city information

## Workflow
[reuse skill: condition-evaluation-hotel-selection | when: evaluating hotel contract for business trip | provides: hotel selection based on priority conditions (a-f) and default]

## Verification
- Confirm the reuse of shared condition evaluation logic
- Validate that the selected hotel matches the condition's specified rule
- Verify that the default is applied when all conditions are false

## Constraints / Guardrails
- Must use the shared condition evaluation system for all hotel selection decisions
- Cannot override the evaluation order of conditions (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition

## Output
- Hotel contract based on first true condition (a-f)
- Default hotel if all conditions are false
