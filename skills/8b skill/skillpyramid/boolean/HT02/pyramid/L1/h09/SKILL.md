---
name: ht-ht02-h09
description: |
  Selects Hechuan Hotel when condition a (pre-09:00 meeting next day) is met
---

# Hechuan Hotel Selection

## Purpose
Selects Hechuan Hotel when a meeting starts strictly before 09:00 on check-in day

## When to Use
- When evaluating hotel selection with a meeting starting strictly before 09:00 on check-in day
- As a specific case within the condition evaluation priority framework

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition evaluation results from shared priority logic

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a, b, c, default | provides: condition priority]
2. If the first true condition is **a**, select **Hechuan Hotel**
3. If other conditions override, follow the shared priority logic

## Verification
- Confirm condition **a** is the first true condition in the ordered evaluation
- Validate hotel selection matches the condition's mapped option

## Constraints / Guardrails
- Only applies when condition **a** is the first true condition
- Does not override other conditions that may appear earlier in the priority list
- Requires proper condition evaluation order from the shared skill

## Output
Hotel selection based on condition **a** priority when applicable
