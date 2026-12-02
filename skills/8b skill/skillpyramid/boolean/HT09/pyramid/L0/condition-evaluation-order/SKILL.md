---
name: condition-evaluation-order
description: |
  Evaluates hotel selection conditions in sequence and applies default logic
---

# Condition Evaluation Order

## Purpose
Determines hotel selection by evaluating conditions a (meeting time), b (train arrival), and c (consecutive nights) in sequence, applying the first true condition or default logic.

## When to Use
- Hotel selection requires condition-based prioritization
- Multiple conditions (a, b, c) exist with defined evaluation order
- Default logic must be applied when all conditions fail

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option

## Workflow
1. Evaluate condition a: If true, use associated hotel
2. If a is false, evaluate condition b: If true, use associated hotel
3. If b is false, evaluate condition c: If true, use associated hotel
4. If all conditions are false, apply default hotel

## Verification
- Confirm condition evaluation order (a → b → c)
- Validate default logic application when all conditions fail
- Ensure no condition overrides another in the sequence

## Constraints / Guardrails
- Must be used with condition-to-hotel mappings
- Evaluation order cannot be modified without revalidation
- Default logic must be explicitly defined for each use case

## Output
- Selected hotel based on first true condition or default logic

[reuse skill: condition-evaluation-order | when: condition evaluation required | provides: sequential condition checking]
