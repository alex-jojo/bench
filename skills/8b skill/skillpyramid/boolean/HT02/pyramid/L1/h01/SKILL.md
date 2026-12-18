---
name: HT-ht02-h01
description: |
  Selects Qinglan Hotel when condition **a** is true, leveraging shared condition evaluation priority logic
---

# Hotel Selection Based on Condition A

## Purpose
Selects Qinglan Hotel when condition **a** (early meeting) is true, leveraging shared condition evaluation priority logic.

## When to Use
- When evaluating hotel selection for trips where condition **a** is true
- When prioritizing early meeting conditions over other factors

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Shared condition evaluation priority logic from `condition-evaluation-priority`

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition a is true | provides: priority-based hotel selection]
2. If condition **a** is the first true condition, select **Qinglan Hotel**
3. If other conditions override **a**, follow the shared priority logic for hotel selection

## Verification
- Confirm condition **a** is true and evaluated before other conditions
- Validate hotel selection matches Qinglan Hotel for condition **a**

## Constraints / Guardrails
- Only applies when condition **a** is the first true condition
- Relies on shared priority logic for condition ordering
- Does not handle hotel mappings for other conditions

## Output
Hotel selection based on condition **a** priority, defaulting to shared logic if overridden
