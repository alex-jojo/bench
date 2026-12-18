---
name: mx-mx10-h19
description: |
  Determines email priority for service failure scenarios using shared condition evaluation logic
---

# Skill for H19

## Purpose
Identifies email priority by triggering structured condition evaluation specifically for service failure reports, delegating complex logic to a reusable component.

## When to Use
- When determining priority for emails with confirmed service failure (a = true)
- When service failure takes precedence over other conditions

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: service failure detected | provides: structured priority assessment]
When service failure (a = true) is confirmed, immediately invoke the shared condition evaluation framework. This triggers the full condition evaluation process with service failure taking precedence over all other factors.

## Verification
- Confirm priority is determined by the shared evaluation logic when service failure is present
- Validate that service failure (a) overrides all other conditions in the evaluation sequence

## Constraints / Guardrails
- Must use the shared condition evaluation logic for priority determination
- Service failure (a) always takes precedence over other conditions when present
- No local condition evaluation logic should be implemented

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation
