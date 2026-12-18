---
name: condition-priority
description: |
  Determines condition priority order for hotel selection (a → b → c → default) by reusing the canonical condition-evaluation-priority skill
---

# Condition Priority Evaluation

## Purpose
Identifies the first true condition from the ordered list: a (early meeting), b (train arrival), c (three nights), or default.

## When to Use
- When establishing condition evaluation priority sequence
- When conditions a, b, c, and default must be checked in strict order

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
[reuse skill: condition-evaluation-priority | when: condition priority evaluation | provides: ordered condition checking]

## Verification
- Confirm strict evaluation order (a → b → c → default)
- Validate return value matches first true condition

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence
- No condition overrides priority order
- Returns condition identifier, not hotel mapping

## Output
Condition identifier ("a", "b", "c", or "default") indicating evaluation priority
