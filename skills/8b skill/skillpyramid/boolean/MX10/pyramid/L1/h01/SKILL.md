---
name: mx-mx10-h01
description: |
  Assigns P3 priority when service failure, customer impact, and workaround conditions are all false, using shared condition evaluation logic.
---

# MX-mx10-h01 Priority Determination

## Purpose
Assigns **P3** priority when service failure (a), customer impact (b), and workaround availability (c) conditions are all false, using shared condition evaluation logic.

## When to Use
- When assessing emails with no service failure, no business impact, and available workarounds
- As a specific case of the general condition evaluation process

## Inputs / Expected Context
- Email content with potential conditions (a, b, c)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: a=false and b=false and c=false | provides: priority level]

## Verification
- Confirm priority defaults to P3 when a, b, and c conditions are false
- Validate shared skill correctly handles condition order and defaults

## Constraints / Guardrails
- Only applies when a, b, and c conditions are explicitly false
- Relies on the shared skill's strict condition evaluation order
- Does not handle cases where d, e, or f conditions might apply

## Output
- Priority level **P3** when a, b, and c conditions are false
