---
name: Priority-Determination-Email-Urgency
description: |
  Provides a high-level framework for evaluating email urgency based on service failures, customer impact, deadlines, and urgent requests.
---

# Priority Determination Logic for Email Urgency Assessment

## Purpose
Define a structured workflow to assess email urgency by evaluating service failures, customer impact, workarounds, deadlines, executive involvement, and urgent requests, assigning priority levels (P0-P3).

## When to Use
- Emails requiring urgent attention based on service failures, customer impact, or deadlines
- Emails with executive involvement or explicit urgent requests
- Emails where no clear priority condition is met

## Inputs / Expected Context
- Email content containing facts: a (service failure), b (customer affected), c (no workaround), d (deadline), e (executive), f (urgent request)

## Workflow
1. **Evaluate primary conditions in order**:  
   - **a (service failure)**: If true → P0  
   - **b (customer affected)**: If true → P1  
   - **c (no workaround)**: If true → P2  
2. **If none of the above are true**:  
   - Check **d (deadline)** or **e (executive)** or **f (urgent request)**:  
     - If any of these are true → P0  
   - Default to **P3** if no conditions are met  

## Verification
- Confirm priority aligns with the first true condition in the workflow.  
- Validate that deadlines/urgent requests override lower-priority conditions when applicable.  

## Constraints / Guardrails
- **a, b, c** are evaluated first, overriding later conditions if true.  
- **d, e, f** only override if they are the first true condition after **a, b, c**.  
- **f (urgent request)** explicitly overrides other conditions if true.  

## Output
- Priority level (P0, P1, P2, or P3) based on email content and condition evaluation.
