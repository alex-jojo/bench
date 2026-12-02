---
name: Priority-Determination-Email-Conditions
description: |
  A high-level skill that encapsulates the hierarchical evaluation of email priorities based on conditions (a, b, c, d, e, f) and their interactions.
---

# Priority Determination Based on Email Conditions

## Purpose
This skill provides a structured approach to determining the priority of an email by evaluating specific conditions in a defined order and applying default rules when necessary.

## When to Use
- To assess the urgency of an email based on predefined conditions.
- When an email contains multiple factors (e.g., service failure, customer impact, deadline, executive sender, urgent request) that influence priority.

## Inputs / Expected Context
- An email with the following facts: 
  - a (service failure)
  - b (customer's business affected)
  - c (no workaround available)
  - d (deadline for completion)
  - e (sender is an executive)
  - f (explicit urgent request)

## Workflow
1. **Evaluate Main Conditions in Order**:
   - Check if **a (service failure)** is true → assign **P0**.
   - If **a** is false, check if **b (customer's business affected)** is true → assign **P1**.
   - If **b** is false, check if **c (no workaround available)** is true → assign **P2**.
   - If none of **a, b, c** are true, proceed to default conditions.

2. **Apply Default Conditions**:
   - If **e (sender is an executive)** is true → assign **P0**.
   - If **d (deadline)** is true → assign **P0**.
   - If **f (explicit urgent request)** is true → assign **P0**.
   - If none of **e, d, f** are true → assign **P3**.

3. **Override Logic**:
   - If **d (deadline)** or **f (urgent request)** are true, they override lower-priority conditions (e.g., **c** or **b**) if they are part of the default evaluation.
   - **e (executive sender)** always elevates priority to **P0** regardless of other conditions.

## Verification
- Confirm the priority by checking the first true condition in the ordered list (a → b → c) or the first true default condition (e → d → f).
- Validate that overrides (e.g., **d** or **f**) are applied correctly when they are explicitly stated.

## Constraints / Guardrails
- Conditions are evaluated in strict order (a → b → c) before default conditions (e → d → f).
- **e (executive sender)** and **f (urgent request)** take precedence over other conditions if they are true.
- The default priority (**P3**) is only applied when none of the main or default conditions are met.

## Output
- A priority level (P0, P1, P2, or P3) determined by the email's content and the organizational policy.
