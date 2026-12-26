---
name: ht-ht09-h06
description: |
  Rules out Songting Hotel when conditions a, e, and f are satisfied using standardized condition evaluation
---

# HT-HT09-H06: Songting Hotel Exclusion Rule

## Purpose
Rules out Songting Hotel in scenarios where conditions a (meeting time), e (first visit), and f (multiple travelers) are all true, leveraging standardized condition evaluation.

## When to Use
- Hotel selection requires exclusion of Songting Hotel under specific conditions
- Conditions a, e, and f are all true

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition e status (lead guest's first visit)
- Condition f status (at least two people)
- Condition evaluation order from shared logic

## Workflow
1. [reuse skill: condition-evaluation-order | when: a, b, c are evaluated in sequence | provides: standardized condition-checking process]
2. If condition **a** is true AND condition **e** is true AND condition **f** is true:
   - Exclude **Songting Hotel** from consideration
   - Apply specific mapping rule for this condition combination

## Verification
- Confirm exclusion of Songting Hotel when a, e, and f are true
- Validate integration with standardized condition evaluation process
- Ensure no condition overrides another in the sequence

## Constraints / Guardrails
- Must be used with condition-evaluation-order for consistent logic
- Only applies when a, e, and f are all true
- Does not override other condition mappings

## Output
- **Songting Hotel** excluded from consideration under specified conditions
- Standardized condition evaluation process applied
