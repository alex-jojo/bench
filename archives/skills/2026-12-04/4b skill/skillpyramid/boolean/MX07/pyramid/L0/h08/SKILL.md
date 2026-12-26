---
name: MX-mx07-h08
description: |
  The email has a deadline (d is true) and the sender is an executive (e is true). According to the conditions, the three conditions are evaluated in order. The first true condition determines the priority. Here, the deadline (d) is true, so the priority is **P0**. The submitted label of P2 was incorrect because the deadline (d) takes precedence over other factors like the customer's business being affected (b).
---

# Priority Determination Based on Executive and Deadline Triggers

## Purpose
This skill determines the priority of an email when a deadline (d) or executive sender (e) is present, overriding lower-priority conditions.

## When to Use
- To prioritize emails with a stated deadline or executive sender.
- When the first true condition (a → b → c) is false, but d or e is true.

## Inputs / Expected Context
- An email with the following facts: 
  - a (service failure)
  - b (customer's business affected)
  - c (no workaround available)
  - d (deadline for completion)
  - e (sender is an executive)
  - f (explicit urgent request)

## Workflow
1. Check if **a (service failure)** is true → assign **P0**.
2. If **a** is false, check if **b (customer's business affected)** is true → assign **P1**.
3. If **b** is false, check if **c (no workaround available)** is true → assign **P2**.
4. If none of **a, b, c** are true, [reuse skill: MX-mx07-h02 | when: deadline (d) or executive (e) | provides: priority determination based on d, e, f].

## Verification
- Confirm the priority by checking the first true condition in the ordered list (a → b → c) or the reuse reference to h02 for d/e triggers.
- Validate that the reuse reference correctly applies d, e, or f as per h02's logic.

## Constraints / Guardrails
- Conditions are evaluated in strict order (a → b → c) before default conditions.
- **e (executive sender)** and **d (deadline)** take precedence over other conditions if they are true.
- The reuse reference to h02 ensures consistent handling of d, e, and f.

## Output
- A priority level (P0, P1, P2, or P3) determined by the email's content and the organizational policy.
