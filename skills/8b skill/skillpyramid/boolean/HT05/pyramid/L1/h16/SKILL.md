---
name: HT-ht05-h16
description: |
  Selects **Yunbo Hotel** when the lead guest's intercity leg is a train (fact b is true), leveraging the standardized condition evaluation process.
---

# HT-ht05-h16: Train Arrival Hotel Selection

## Purpose
Selects **Yunbo Hotel** when the lead guest's intercity leg is a train (fact b is true), using the standardized condition evaluation process.

## When to Use
When the lead guest's intercity leg is a train (fact b is true) and the condition evaluation process confirms this as the first true condition.

## Inputs / Expected Context
- Fact b (train intercity leg) must be true.
- Access to the condition-evaluation-process skill for sequential condition checking.

## Workflow
1. [reuse skill: condition-evaluation-process | when: fact b is true | provides: sequential condition checking]
2. If condition **b** is true, return **Yunbo Hotel** as the selected option.

## Verification
Confirm that **Yunbo Hotel** is selected exclusively when fact b is true and no higher-priority condition (a, b) is already satisfied.

## Constraints / Guardrails
- Only applicable when fact b is true.
- Assumes condition-evaluation-process correctly prioritizes conditions (a → b → c → d → e → f).

## Output
**Yunbo Hotel** when fact b is true and no higher-priority condition is met.
