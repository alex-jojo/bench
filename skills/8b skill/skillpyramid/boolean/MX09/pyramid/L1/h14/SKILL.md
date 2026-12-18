---
name: mx-mx09-h14
description: |
  Prioritize P0 for emails with service failure (a) or executive sender (e) using shared logic
---

# Email Priority Evaluation H14

## Purpose
Determine email priority using shared executive/service failure rules and instance-specific conditions

## When to Use
- When evaluating email priority with service failure (a) or executive sender (e)
- When deadline (d) or customer impact (b) exist but are overridden by a or e

## Inputs / Expected Context
- Email content indicating service failure (a)
- Sender role (e)
- Stated deadline (d)
- Customer business impact (b)
- Workaround availability (c)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: a or e | provides: P0 trigger]
2. If P0 not triggered, check for explicit deadline (d) or customer impact (b)
3. If deadline (d) exists, prioritize P1
4. If customer impact (b) exists but no deadline, check workaround (c)
5. If no critical conditions, use default P3

## Verification
- Confirm P0 assignment when a or e is present
- Validate P1 for deadlines (d)
- Ensure P3 default when no critical conditions
- Check that shared logic doesn't conflict with instance-specific rules

## Constraints / Guardrails
- Shared P0 logic takes precedence over other conditions
- Maintains original priority hierarchy from H14
- Preserves deadline (d) and impact (b) evaluation when a/e not present

## Output
- P0 when service failure (a) or executive sender (e)
- P1 with deadline (d)
- P3 as default when no critical conditions
