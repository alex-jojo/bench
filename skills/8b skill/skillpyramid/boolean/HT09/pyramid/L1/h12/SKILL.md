---
name: ht-ht09-h12
description: |
  Selects "Yunbo Hotel" when condition e is the first true condition in the sequential evaluation.
---

## Purpose
Selects "Yunbo Hotel" when condition e is the first true condition in the sequential evaluation.

## When to Use
When evaluating conditions a, b, c in sequence and condition e is the first true condition.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Lead guest's first visit status (e)

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: e is the first true condition in a → b → c evaluation | provides: hotel selection based on condition order]
2. Map the first true condition (e) to "Yunbo Hotel" via the shared selection logic.

## Verification
Confirm the selected hotel matches "Yunbo Hotel" when e is the first true condition in the sequence.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Must be paired with condition-to-hotel-selector for proper mapping.
- Only applicable when e is the first true condition.

## Output
"Yunbo Hotel" when e is the first true condition in the sequence.
