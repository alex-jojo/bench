---
name: HT-ht02-h20
description: |
  Selects Songting Hotel when condition **a** is true, using shared condition evaluation logic
---

# Hotel Selection for Condition a

## Purpose
Selects Songting Hotel when a meeting starts strictly before 09:00 on the day after check-in, using standardized condition evaluation logic

## When to Use
- When evaluating hotel selection based on trip conditions
- When condition **a** is the first true condition in the priority order

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition evaluation priority: a → b → c → default

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition a is true | provides: priority identifier]
2. If condition a is true, select **Songting Hotel** as per mapped result

## Verification
- Confirm condition a is true (meeting before 09:00)
- Validate hotel selection matches Songting Hotel for condition a

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Requires proper condition evaluation priority order
- Does not override other condition mappings

## Output
**Songting Hotel** when condition **a** is true in the evaluation priority
