---
name: condition-evaluation-process
description: |
  Evaluates conditions a, b, c, d, e, f in sequence to select the first true condition's hotel mapping.
---

# Condition Evaluation Process

## Purpose
Determine the correct hotel by sequentially evaluating conditions a, b, c, d, e, f and applying the first true condition's mapping.

## When to Use
When selecting a hotel based on the evaluation of conditions a, b, c, d, e, f in order.

## Inputs / Expected Context
- Three conditions (a, b, c, d, e, f) to evaluate in sequence.
- A default hotel option for when all conditions are false.

## Workflow
1. Evaluate condition **a** (meeting before 09:00 on check-in day). If true, apply its mapped hotel.
2. If **a** is false, evaluate **b** (train intercity leg). If true, apply its mapped hotel.
3. If **b** is false, evaluate **c** (three consecutive nights). If true, apply its mapped hotel.
4. If **c** is false, evaluate **d** (arrival at or after 22:00). If true, apply its mapped hotel.
5. If **d** is false, evaluate **e** (first visit). If true, apply its mapped hotel.
6. If **e** is false, evaluate **f** (at least two people). If true, apply its mapped hotel.
7. If all conditions are false, use the default hotel.

## Verification
Confirm that the first true condition's hotel is selected. Validate that the default is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- The first true condition determines the selection; no overrides are allowed.
- The default hotel is only used if all conditions are false.

## Output
The selected hotel based on the first true condition or the default option.

[reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: sequential condition-checking framework]
