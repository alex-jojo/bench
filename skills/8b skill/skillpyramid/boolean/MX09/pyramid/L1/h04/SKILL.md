---
name: mx-mx09-h04
description: |
  Prioritize emails based on executive sender, service failure, urgent request, or no workaround.
---

# Email Priority Evaluation (H04)

## Purpose
Determine email priority by checking for executive sender, service failure, urgent request, or no workaround.

## When to Use
- The email contains a sender role (e), service failure (a), urgent request (f), or no workaround (c).

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)
- Explicit urgent request (f)
- No workaround available (c)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 priority]
2. If step 1 returns false, check if no workaround (c) is true. If yes, assign **P1**.
3. If step 2 returns false, check if urgent request (f) is true. If yes, assign **P0**.
4. If none of the above, default to **P3**.

## Verification
- Confirm executive status (e) or service failure (a) via the shared skill.
- Validate **P0** when either e/a is true or f is true.
- Ensure **P1** is assigned when c is true and no higher conditions apply.

## Constraints / Guardrails
- The shared skill (e/a → P0) takes precedence over other conditions.
- Urgent request (f) overrides no workaround (c) when both are true.
- Does not handle deadlines (d) or business impact (b) directly.

## Output
- **P0** if sender is executive (e) or service failure (a) is reported.
- **P1** if no workaround (c) is present and no higher conditions apply.
- **P3** as default if none of the conditions are met.
