---
name: ht-ht04-abstract-condition-eval
description: |
  Abstract pattern for hotel selection via ordered condition evaluation in business trip itineraries
---

# Hotel Selection via Ordered Condition Evaluation

## Purpose
Define the procedural schema for selecting a contract hotel by evaluating three ordered conditions (a, b, c) and their combinations with auxiliary facts (d, e, f) in sequence, choosing the first matching hotel from a fixed set of four options.

## When to Use
When processing business trip itineraries to determine the appropriate contract hotel based on pre-defined condition priorities and fact mappings.

## Inputs / Expected Context
- Business trip itinerary with explicit values for conditions a-f
- Fixed set of four available hotels: Songting, Yunbo, Hechuan, Qinglan
- Default fallback hotel when all conditions fail

## Workflow
1. Evaluate condition a (meeting before 09:00) first
2. If false, evaluate condition b (train arrival) with auxiliary facts
3. If false, evaluate condition c (3+ consecutive nights) with auxiliary facts
4. If all three conditions fail, apply the default hotel selection
5. For each condition, use the first true condition to select the corresponding hotel from the fixed set

## Verification
Confirm that:
- Conditions are evaluated in strict priority order (a → b → c)
- The first true condition determines the hotel selection
- Default is applied only when all conditions are false
- Hotel mappings align with the specific instance rules

## Constraints / Guardrails
- Conditions must be evaluated in the exact sequence a → b → c
- Hotel options are fixed and cannot be modified
- Default hotel must be explicitly defined in the instance rules
- No condition evaluation may skip or reorder the priority sequence
- Auxiliary facts (d, e, f) must be evaluated within their respective condition contexts

## Output
A selected hotel from the fixed set {Songting, Yunbo, Hechuan, Qinglan} based on the first true condition in the ordered evaluation sequence.
