---
name: MX-mx09-h13
description: |
  Determines email priority when a deadline is present without other urgent factors
---

# MX-mx09-h13: Deadline-Only Priority Rule

## Purpose
Assigns **P2** to emails with deadlines (d) when no other urgent conditions (a, b, c, e, f) are met.

## When to Use
- When evaluating emails with explicit deadlines (d)
- When no service failure (a), customer impact (b), or workaround absence (c) is reported
- When the sender is not an executive (e) and no urgent request (f) is stated

## Inputs / Expected Context
- Email content with a stated deadline (d)
- Absence of service failure (a), customer impact (b), or workaround absence (c)
- Non-executive sender (e) and no urgent request (f)

## Workflow
1. **Check for deadline (d)**: If present and no other urgent conditions (a, b, c, e, f) are met
2. **Assign P2**: Based on the priority-assignment-conditions skill's evaluation
3. **Reuse Reference**: [reuse skill: priority-assignment-conditions | when: deadline (d) | provides: P2]

## Verification
- Confirm presence of deadline (d) in the email
- Validate absence of a, b, c, e, or f
- Cross-check with historical feedback records

## Constraints / Guardrails
- **No Override**: Deadline (d) alone cannot elevate priority beyond P2
- **Conditional Dependency**: Requires absence of all other urgent conditions (a, b, c, e, f)
- **Non-Executive Context**: Only applies to non-executive senders (e)

## Output
- **P2** when deadline (d) is present and no other urgent conditions (a, b, c, e, f) apply
