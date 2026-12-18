---
name: HT-ht05-h04
description: |
  Selects Songting Hotel when condition `a` is true by delegating to the standardized condition evaluation process.
---

# HT-ht05-h04 - Condition A Hotel Selection

## Purpose
Selects **Songting Hotel** when condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true, leveraging the standardized condition evaluation workflow.

## When to Use
When evaluating hotel selection for a trip where condition `a` is true and other conditions are irrelevant.

## Inputs / Expected Context
- A single condition `a` to evaluate.
- The default hotel option for fallback.

## Workflow
1. Check if condition **a** is true.
2. [reuse skill: condition-evaluation-process | when: `a` is true | provides: hotel selection via condition prioritization]
3. Output **Songting Hotel** as the mapped result for condition `a`.

## Verification
Confirm that **Songting Hotel** is selected exclusively when condition `a` is true, with no overrides.

## Constraints / Guardrails
- Only applicable when condition `a` is explicitly true.
- Does not evaluate other conditions (`b`, `c`, `d`, `e`, `f`).
- Requires the `condition-evaluation-process` to be available for delegation.

## Output
**Songting Hotel** when condition `a` is true.
