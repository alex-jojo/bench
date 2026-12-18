---
name: ht-ht05-h13
description: |
  Selects Qinglan Hotel when condition **b** (train intercity leg) is true, delegating condition evaluation to a standardized process.
---

# HT-ht05-h13: Train Arrival Hotel Selection

## Purpose
Selects **Qinglan Hotel** when the lead guest arrives by train (condition **b = true**), using a standardized condition evaluation process.

## When to Use
When the lead guest's intercity travel to the destination city involves a train (condition **b = true**), and the first true condition in the evaluation sequence is **b**.

## Inputs / Expected Context
- The lead guest's intercity travel method (train, flight, bus, or car).
- The condition evaluation sequence from the shared process.

## Workflow
[reuse skill: condition-evaluation-process | when: condition b = true | provides: hotel selection via condition priority]

1. Trigger the standardized condition evaluation process.
2. If condition **b** (train intercity leg) is true:
   - Directly map to **Qinglan Hotel** as the contract hotel.
3. If **b** is false, allow the shared process to evaluate remaining conditions.

## Verification
Confirm that **Qinglan Hotel** is selected when **b = true** and no higher-priority condition (a, c, d, e, f) is also true.

## Constraints / Guardrails
- Only applies when **b = true** and no earlier condition (a, c, d, e, f) is true.
- Does not override the shared process's priority order for conditions.

## Output
**Qinglan Hotel** when condition **b** is the first true condition in the evaluation sequence.
