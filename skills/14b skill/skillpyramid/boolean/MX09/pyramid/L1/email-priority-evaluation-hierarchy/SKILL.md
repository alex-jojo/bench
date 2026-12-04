---
name: email-priority-evaluation-hierarchy
description: |
  Determine email priority via hierarchical condition evaluation: service failure + business impact + no workaround > deadline/executive sender > urgent request > default.
---

# Email Priority Evaluation Hierarchy  

## Purpose  
Evaluate email priority by sequentially checking conditions in order of precedence: (1) service failure + business impact + no workaround → P0; (2) deadline or executive sender → P1; (3) urgent request → P2; (4) default to P3.  

## When to Use  
When assessing email urgency based on predefined organizational criteria involving service status, business impact, deadlines, sender role, and explicit urgency requests.  

## Inputs / Expected Context  
- Observations: service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), urgent request (f).  
- Task state: email content and metadata.  

## Workflow  
1. **Check for P0**: If **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true → assign **P0**.  
2. **Check for P1**: If **d (deadline)** or **e (executive sender)** is true → assign **P1**.  
3. **Check for P2**: If **f (urgent request)** is true → assign **P2**.  
4. **Default to P3**: If none of the above conditions apply → assign **P3**.  

## Verification  
- Confirm the first true condition in the hierarchy is applied.  
- Ensure no higher-priority condition is overlooked before assigning a lower priority.  

## Constraints / Guardrails  
- Evaluation stops at the first true condition.  
- Urgent requests (f) only trigger P2 if higher conditions (a+b+c, d/e) are false.  
- Deadlines (d) or executive senders (e) override lower conditions (e.g., f) but not P0.  

## Output  
Priority label (P0, P1, P2, or P3) based on hierarchical condition evaluation.
