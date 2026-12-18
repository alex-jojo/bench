---
name: hotel-selection-condition-priority
description: |
  Selects hotel based on condition evaluation priority using shared logic
---

# Hotel Selection via Condition Priority

## Purpose
Determines the appropriate hotel by evaluating conditions in the fixed order (a → b → c → default) and applying task-specific mappings.

## When to Use
- When selecting a hotel based on trip conditions
- When condition evaluation order is standardized

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
[reuse skill: condition-evaluation-priority | when: conditions evaluated | provides: ordered condition check]
1. Evaluate conditions a, b, c in sequence using shared logic
2. Apply task-specific hotel mapping based on the first true condition
3. Return selected hotel for the trip

## Verification
- Confirm condition order enforcement via shared skill
- Validate hotel selection matches condition-specific mapping

## Constraints / Guardrails
- Must use shared condition evaluation order
- Hotel mappings are task-specific and not defined in this skill
- Conditions must be checked in sequence without overrides

## Output
Hotel selection based on first true condition and task-specific mapping
