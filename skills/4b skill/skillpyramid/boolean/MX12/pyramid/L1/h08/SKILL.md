---
name: MX-mx12-h08
description: |
  Determines email priority by delegating to a shared condition evaluation skill, ensuring correct condition ordering.
---

# MX-mx12-h08: Email Priority with Condition Ordering

## Purpose
Assigns email priority (P0-P3) by delegating to a shared condition evaluation skill, ensuring conditions are checked in the correct order.

## When to Use
- Emails with deadlines, urgent requests, or service failures
- Priority determination requiring strict condition ordering

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority evaluation]
