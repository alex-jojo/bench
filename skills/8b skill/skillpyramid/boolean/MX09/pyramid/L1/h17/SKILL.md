---
name: mx09-h17-deadline-priority
description: |
  Assign P2 priority to emails with deadlines unless overridden by executive sender or service failure
---

# Deadline-Driven Priority Assignment (with Overrides)

## Purpose
Assign **P2** priority to emails with stated deadlines (d) unless overridden by executive sender (e) or service failure (a), which trigger **P0** priority.

## When to Use
- The email contains a stated deadline (d)
- No override conditions (e or a) are present

## Inputs / Expected Context
- Email content with a stated deadline (d)
- Verification of override conditions (e or a) via a dedicated skill

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0]: Check for executive sender (e) or service failure (a). If true, assign **P0**.
2. If no override is detected, check for a stated deadline (d). If true, assign **P2**.
3. If neither condition is met, evaluate remaining factors (b, c, f) or use default priority.

## Verification
- Confirm the reuse skill returns false when no executive sender (e) or service failure (a) is detected.
- Verify that a stated deadline (d) is present and no override conditions are met.

## Constraints / Guardrails
- Deadline (d) takes precedence over urgent requests (f) but is overridden by executive sender (e) or service failure (a).
- Does not handle cases where multiple override conditions (e, a, f) are simultaneously true.

## Output
- **P0** if executive sender (e) or service failure (a) is detected.
- **P2** if a stated deadline (d) is present and no override conditions are met.
