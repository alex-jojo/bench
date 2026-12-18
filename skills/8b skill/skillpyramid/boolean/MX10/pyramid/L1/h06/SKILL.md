---
name: mx-mx10-h06
description: |
  Determines P0 priority for emails with service failure and customer impact using shared condition-evaluation logic.
---

# MX-mx10-h06: Service Failure & Customer Impact Priority

## Purpose
Identifies P0 priority for emails reporting service failure (a) and customer business impact (b) using shared condition-evaluation logic.

## When to Use
- When email contains service failure (a) and customer impact (b)
- When prioritizing emails with critical service disruptions

## Inputs / Expected Context
- Email content containing service failure (a) and customer impact (b)
- Priority evaluation context from condition-evaluation-for-priority-assignment

## Workflow
1. [reuse skill: condition-evaluation-for-priority-assignment | when: a and b | provides: P0 determination]
2. Confirm priority aligns with service failure (a) and customer impact (b) conditions

## Verification
- Validate P0 assignment when both a and b are true
- Ensure condition-evaluation logic correctly identifies P0 as first true condition

## Constraints / Guardrails
- Only applicable when both a and b conditions are explicitly met
- Maintains strict condition evaluation order from shared skill

## Output
- Priority level P0 for service failure (a) and customer impact (b) cases
