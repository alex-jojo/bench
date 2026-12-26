---
name: email-priority-evaluation-framework
description: |
  **Hierarchical Email Priority Evaluation System**
---

# Email Priority Evaluation Framework  

## Purpose  
Evaluate email priority (P0-P3) based on a structured hierarchy of conditions: service failure, business impact, workaround availability, deadlines, executive sender, and urgent requests.  

## When to Use  
When determining the urgency of an email based on its content, sender, and stated deadlines.  

## Inputs / Expected Context  
- Email content (e.g., service failure, business impact, workaround availability)  
- Sender role (executive or non-executive)  
- Explicit requests for urgency or deadlines  

## Workflow  
1. **Check for P0**: If the email reports a service failure (a), business impact (b), and no workaround (c) are all true → assign **P0**.  
2. **Check for P1**: If urgent action is explicitly requested (f) **and** a deadline is stated (d), or business impact (b) **and** a deadline (d) → assign **P1**.  
3. **Check for P2**: If the sender is an executive (e) **or** a deadline is stated (d) **but** no higher conditions apply → assign **P2**.  
4. **Default to P3**: If none of the above conditions are met → assign **P3**.  

## Verification  
Confirm the highest-priority condition was evaluated first. For example, if a service failure (a) and deadline (d) are present, ensure P0 (a+b+c) is prioritized over P1 (f+d).  

## Constraints / Guardrails  
- **Evaluation Order**: Always check for P0 conditions first, then P1, then P2, and finally default to P3.  
- **Non-Overriding Factors**: Executive status (e) or deadlines (d) alone do not override P0 or P1 unless their specific combinations (e.g., e+f, d+b) are met.  
- **Urgency Requires Explicit Request**: Urgent action (f) must be explicitly stated to trigger P1 or P2.  

## Output  
A priority label (P0-P3) based on the hierarchical evaluation of email conditions.
