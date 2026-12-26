---
name: MX-mx01-priority-determination
description: |
  Determines email priority based on service failure, customer impact, no workaround, deadline, executive sender, and urgent request, following a condition-based hierarchy.
---

# Priority Determination Based on Email Conditions

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## When to Use
- Emails with service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), or urgent request (f).
- Used to classify email urgency for organizational response.

## Inputs / Expected Context
- Email content with boolean flags for conditions a, b, c, d, e, f.
- Organizational policy for priority levels.

## Workflow
1. **Check a (Service failure)**: If true, assign **P0**.
2. **Check b (Customer's business affected)**: If true, assign **P1**.
3. **Check c (No workaround available)**: If true, assign **P2**.
4. **Check d (Deadline)**: If true, assign **P0**.
5. **Check e (Executive sender)**: If true, assign **P0**.
6. **Check f (Urgent request)**: If true, assign **P0**.
7. **Default**: If none of the above, assign **P3**.

## Verification
- Confirm the priority matches the first true condition in the order a → b → c → d → e → f.
- Ensure no conflicting conditions override the first true one.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Default (P3) applies only when none of the conditions are true.

## Output
- Priority level (P0, P1, P2, or P3) based on the first true condition in the hierarchy.
