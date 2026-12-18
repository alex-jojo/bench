---
name: HT-ht02-h05
description: |
  Selects Qinglan Hotel when condition a is true using condition evaluation priority
---

# Hotel Selection for Condition a

## Purpose
Selects Qinglan Hotel when condition a (early morning meeting) is true, using the standardized condition evaluation priority process.

## When to Use
- When condition a is true and other conditions are irrelevant
- When the lead guest has a meeting strictly before 09:00 on the check-in day

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition evaluation priority skill output

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition a is true | provides: condition order verification]
2. If condition a is the first true condition in the ordered list:
   - Select Qinglan Hotel as per observation H05 (meeting at 08:20)
3. If other conditions override, follow the priority workflow

## Verification
- Confirm condition a is the first true condition
- Validate hotel selection matches Qinglan Hotel for this scenario

## Constraints / Guardrails
- Only applicable when condition a is true and other conditions are false
- Does not handle condition overrides or alternative hotel mappings

## Output
Qinglan Hotel selection when condition a is the first true condition
