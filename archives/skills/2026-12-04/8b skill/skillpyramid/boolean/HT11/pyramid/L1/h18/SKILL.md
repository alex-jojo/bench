---
name: ht-ht11-h18
description: |
  Selects the correct hotel based on trip conditions by reusing shared evaluation logic
---

# HT-HT11-H18 Hotel Selection

## Purpose
Determines the appropriate hotel for a business trip by reusing standardized condition evaluation logic.

## When to Use
- When selecting a hotel for a trip with known intercity transport, stay duration, and arrival timing
- When conditions a-f are part of the decision-making framework

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are available | provides: hotel selection]
2. Return the hotel name from the evaluation result

## Verification
- Confirm the shared logic was invoked with complete condition data
- Validate hotel selection matches the evaluation's output

## Constraints / Guardrails
- Relies entirely on the shared logic's condition priority and mapping
- Preserves all constraints from the original evaluation logic
- Maintains exclusion of Songting Hotel for b = true scenarios

## Output
Hotel name determined by the shared condition evaluation logic
