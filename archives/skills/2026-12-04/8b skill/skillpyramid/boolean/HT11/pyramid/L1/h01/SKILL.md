---
name: ht11-h01-hechuan-hotel
description: |
  Selects Hechuan Hotel when condition c (three consecutive nights) is the first true condition in the evaluation sequence using shared logic.
---

# HT-ht11-h01: Hechuan Hotel Selection

## Purpose
Selects **Hechuan Hotel** when condition c (three consecutive nights) is the first true condition in the evaluation sequence using shared condition-evaluation-logic.

## When to Use
- When evaluating hotel options based on trip itinerary details
- Specifically when condition c (three consecutive nights) is true and no higher-priority condition (a > b) is met

## Inputs / Expected Context
- Observations about stay duration (c)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition c | provides: hotel selection]
2. If condition c is true and no higher-priority condition (a > b) has been met, select **Hechuan Hotel**

## Verification
- Confirm condition c is true and no higher-priority condition (a > b) is met
- Validate hotel selection matches **Hechuan Hotel**

## Constraints / Guardrails
- Only applies when condition c is true and no higher-priority condition (a > b) is met
- Does not override hotel selections from other conditions in the evaluation framework
- Relies on condition-evaluation-logic to handle condition prioritization and mapping

## Output
**Hechuan Hotel** when condition c is the first true condition in the evaluation sequence
