---
name: HT-ht05-h06
description: |
  Determines the correct hotel when condition a is true by reusing the standardized condition evaluation process.
---

# Hotel Selection for Condition a

## Purpose
Identify the correct hotel when condition a (meeting before 09:00 on check-in day) is true, by reusing the standardized condition evaluation process.

## When to Use
When condition a is true and the condition-evaluation-process confirms "Songting Hotel" is invalid.

## Inputs / Expected Context
- Condition a being true
- Access to the condition-evaluation-process skill

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition a is true | provides: sequential condition assessment]
2. If condition a is true, exclude "Songting Hotel" from consideration.
3. Use the condition-evaluation-process output to select from remaining hotels (Yunbo, Hechuan, Qinglan).

## Verification
Confirm "Songting Hotel" is excluded when condition a is true. Validate hotel selection aligns with the condition-evaluation-process outcome.

## Constraints / Guardrails
- Only applicable when condition a is true
- Relies on the condition-evaluation-process for final hotel selection
- Cannot override process outcomes

## Output
Hotel selection from Yunbo, Hechuan, or Qinglan when condition a is true
