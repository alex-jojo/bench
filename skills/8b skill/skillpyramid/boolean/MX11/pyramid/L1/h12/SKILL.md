---
name: mx-email-priority-check
description: |
  Determines email priority by delegating executive urgency detection to a specialized skill and applying fallback logic
---

# MX-Email Priority Check

## Purpose
Assigns priority based on executive sender (e) or urgent request (f) using a shared atomic skill for consistent P2 classification. Falls back to original condition hierarchy when e/f conditions are not met.

## When to Use
- Email requires priority assessment
- Executive sender (e) or urgent request (f) detected
- Other priority conditions (a, b, c, d) need evaluation

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Service failure status (a)
- Customer impact (b)
- Deadline (d)
- Workaround availability (c)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If above condition fails:
   - Check if service failure (a) → P0
   - Check if customer business affected (b) → P1
   - Check if deadline (d) or no workaround (c) → P2
   - Default to P3 if all conditions fail

## Verification
- Confirm P2 priority when e/f conditions are met via reuse
- Validate fallback logic matches original condition hierarchy
- Ensure no priority overrides when higher-priority conditions (a, b, d) are met

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Preserves original condition order for non-e/f cases
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions
- Requires proper context for all condition evaluations

## Output
Priority level P2 (when e/f true) or original priority calculation based on fallback conditions
