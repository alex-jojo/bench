---
name: HT-ht02-h06
description: |
  Determines hotel selection based on condition evaluation priority and specific constraints
---

# Hotel Selection with Condition Priority

## Purpose
Selects the appropriate hotel by first evaluating condition priority (a → b → c → default) and applying specific exclusion rules for certain condition combinations.

## When to Use
- When conditions a, b, c, d, e, and f apply to a trip itinerary
- When determining hotel selection requires both priority evaluation and specific constraint checks

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Condition d: Arrival time ≥22:00 on check-in date
- Condition e: First visit to destination
- Condition f: At least two people on trip

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a, b, c, default | provides: first true condition]
2. If the first true condition is **b** (train intercity leg):
   - Check if **condition d** (arrival ≥22:00) is true
   - If true, exclude **Songting Hotel** from consideration
3. Apply remaining hotel selection logic based on the first true condition and other applicable constraints

## Verification
- Confirm the first true condition is evaluated correctly via the shared skill
- Validate that **Songting Hotel** is excluded when **b** and **d** are both true
- Ensure hotel selection aligns with all applicable conditions

## Constraints / Guardrails
- Must use the shared condition evaluation priority (a → b → c → default) via reuse
- Specific exclusion rules (like Songting Hotel exclusion) are task-specific and not defined in the shared skill
- Requires accurate tracking of all six conditions (a, b, c, d, e, f)

## Output
Hotel selection based on condition priority evaluation and specific constraints
