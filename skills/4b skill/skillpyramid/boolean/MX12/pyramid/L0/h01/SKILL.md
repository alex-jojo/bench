---
name: MX-mx12-h01
description: |
  **Skill:**
---

**Skill:**  
Evaluate the email's conditions to determine priority. If the email reports a service failure (a), the customer's business is affected (b), or no workaround is available (c), prioritize accordingly (P0 for a, P1 for b, P2 for c). If none of these are true, delegate to the specialized logic for deadlines and urgent requests.

# Priority Determination Logic

## Purpose
Provide a structured workflow for evaluating email priorities based on service failures, customer impact, and urgent requests.

## When to Use
- Emails with service failure (a), customer impact (b), or no workaround (c)  
- Emails with deadlines (d) or urgent requests (f) when the three conditions (a, b, c) are not met  

## Inputs / Expected Context
- Email content containing facts: a (service failure), b (customer affected), c (no workaround), d (deadline), e (executive), f (urgent request)  

## Workflow
1. Evaluate the three primary conditions in order:  
   - If **a (service failure)** is true → P0  
   - If **b (customer affected)** is true → P1  
   - If **c (no workaround)** is true → P2  
2. If none of the three conditions are true, delegate to [reuse skill: MX-mx12-h02 | when: deadline (d) or urgent request (f) | provides: priority determination based on d and f].  

## Verification
- Confirm the priority level matches the first true condition in the workflow.  
- Validate that the reuse reference correctly applies when the three conditions are false.  

## Constraints / Guardrails
- The three conditions (a, b, c) are evaluated first.  
- Deadlines (d) and urgent requests (f) only override the default (P3) if they are the first true condition.  
- The reuse reference ensures specialized logic for d/f cases is applied when needed.  

## Output
- Priority level (P0, P1, P2, or P3) based on the email's content and conditions.
