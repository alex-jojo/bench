---
name: Service-Failure-Business-Impact-No-Workaround-P0
description: |
  **When a service failure, business impact, and no workaround exist, assign P0 immediately.**
---

# Service-Failure-Business-Impact-No-Workaround-P0  

## Purpose  
Assign **P0** priority when a service failure (a), customer business impact (b), and no available workaround (c) are all confirmed.  

## When to Use  
- **a (service failure)** is confirmed.  
- **b (business impact)** is confirmed.  
- **c (no workaround)** is confirmed.  

## Inputs / Expected Context  
- Observations of **a**, **b**, and **c** being explicitly true.  
- No conflicting conditions (e.g., workaround availability, deadlines, or sender urgency).  

## Workflow  
1. Verify **a (service failure)** is confirmed.  
2. Confirm **b (business impact)** is active.  
3. Ensure **c (no workaround)** is explicitly true.  
4. If all three are true, assign **P0** immediately.  
5. Ignore other factors (deadlines, sender role, or urgency requests) as this condition overrides them.  

## Verification  
- Check that **a**, **b**, and **c** are all explicitly true in the email.  
- Confirm that the assigned priority is **P0** and no other conditions were evaluated.  

## Constraints / Guardrails  
- This condition must be evaluated **first** in any prioritization logic.  
- Only applicable if **a**, **b**, and **c** are explicitly true.  
- Do not consider deadlines (d), sender role (e), or urgency requests (f) if this condition is met.  

## Output  
- Priority **P0** assigned immediately.
