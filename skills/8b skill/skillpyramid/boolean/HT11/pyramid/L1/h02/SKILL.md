---
name: hotel-selection-delegation
description: |
  Delegates hotel selection to shared condition evaluation logic for trip itinerary analysis
---

# Hotel Selection Delegation

## Purpose
Streams the hotel selection process by delegating condition evaluation to a shared logic skill, ensuring consistent decision-making across different trip scenarios.

## When to Use
- When resolving hotel selection based on trip itinerary details
- When conditions a-f are part of the decision-making framework

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: first true condition result]
1. Invoke shared condition evaluation logic to determine the first true condition
2. Directly use the output hotel name from the shared logic as the selection result

## Verification
- Confirm the shared condition evaluation logic is correctly invoked
- Validate hotel selection matches the output from the shared logic

## Constraints / Guardrails
- Relies on strict condition evaluation order (a > b > c > d > e > f) defined in the shared logic
- No local condition checking implemented - fully delegates to shared skill
- Output is strictly determined by the shared logic's result

## Output
Hotel name corresponding to the first true condition in the evaluation sequence
