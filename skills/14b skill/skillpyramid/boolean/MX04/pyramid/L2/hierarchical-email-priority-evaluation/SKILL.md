---
name: hierarchical-email-priority-evaluation
description: |
  Determine email priority through hierarchical evaluation of service failure, business impact, deadlines, and sender urgency
---

# Hierarchical Email Priority Evaluation  

## Purpose  
Assign priority (P0-P3) to emails using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency, with higher conditions overriding lower ones.  

## When to Use  
When evaluating email priority according to organizational policy with explicit condition precedence rules, ensuring strict hierarchical evaluation of:  
- Service failure (a)  
- Business impact (b)  
- No workaround (c)  
- Deadline (d)  
- Executive sender (e)  
- Urgent request (f)  

## Inputs / Expected Context  
- Email content containing:  
  - Service failure (a)  
  - Business impact (b)  
  - Workaround availability (c)  
  - Deadline (d)  
  - Executive sender (e)  
  - Urgent request (f)  

## Workflow  
1. **Check for P0**: If service failure (a) + business impact (b) + no workaround (c) → assign **P0**.  
2. **Check for P1**: If business impact (b) OR no workaround (c) OR deadline (d) → assign **P1**.  
3. **Check for P2**: If deadline (d) OR executive sender (e) OR urgent request (f) → assign **P2**.  
4. **Default to P3**: If none of the above conditions are met → assign **P3**.  

## Verification  
Confirm that conditions are evaluated in strict hierarchical order and higher-priority conditions (P0/P1) override lower ones (P2/P3). Validate that the default P3 is only applied when **no conditions** (a-f) are met.  

## Constraints / Guardrails  
- Conditions must be evaluated in **exact sequence**: P0 > P1 > P2 > P3.  
- Higher conditions (P0/P1) **override** lower ones (P2/P3).  
- Default P3 only applies when **no conditions** (a-f) are met.  

## Output  
Assigned priority level (P0-P3) based on hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.
