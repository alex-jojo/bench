---
name: mx-mx10-h18
description: |
  Determines priority for emails reporting service failures using shared condition evaluation logic
---

# Priority Assignment for Service Failures

## Purpose
Identifies P0 priority for emails that report service failures (a) through delegated condition evaluation

## When to Use
- When handling emails with confirmed service failures (a)
- When prioritizing emails according to organizational policies

## Inputs / Expected Context
- Email content confirming service failure (a)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: service failure detected | provides: structured priority determination]
1. Confirm service failure (a) in email content
2. Return priority level determined by shared evaluation framework

## Verification
- Confirm P0 assignment when service failure (a) is explicitly reported
- Validate condition evaluation follows shared workflow rules

## Constraints / Guardrails
- Must only be used when service failure (a) is confirmed
- Relies on shared condition evaluation order (a → b → c → d → e → f)
- Maintains priority hierarchy where service failures override other conditions

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation
