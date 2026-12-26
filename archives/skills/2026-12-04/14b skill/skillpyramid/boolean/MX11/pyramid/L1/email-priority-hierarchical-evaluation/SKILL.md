---
name: email-priority-hierarchical-evaluation
description: |
  Determine email priority by evaluating conditions in a strict hierarchical order, applying the first matching rule to assign P0-P3.
---

# Email Priority Hierarchical Evaluation  

## Purpose  
Assign urgency levels (P0-P3) to emails based on a structured evaluation of six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a predefined order.  

## When to Use  
When processing emails requiring priority classification under organizational policies with explicit condition-based rules.  

## Inputs / Expected Context  
- Email content with explicit mentions of service status, business impact, deadlines, sender role, and urgency requests.  
- A defined set of conditions (a-f) and their hierarchical evaluation order.  

## Workflow  
1. **Check Condition 1 (a AND b AND c):**  
   - If service failure (a), business impact (b), and no workaround (c) are all true → Assign **P0**.  
2. **Check Condition 2 (d OR (b AND c) OR (e OR f)):**  
   - If a deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) is present → Assign **P1**.  
3. **Check Condition 3 (e OR f OR d):**  
   - If sender is executive (e), urgent request (f), or deadline (d) is present → Assign **P2**.  
4. **Default (all conditions false):**  
   - Assign **P3** if none of the above conditions are met.  

## Verification  
- Confirm that the first true condition in the hierarchy was applied.  
- Validate that no higher-priority condition was overlooked (e.g., P0 overrides P1/P2).  

## Constraints / Guardrails  
- **Order matters:** Lower conditions (P0) must be checked before higher ones (P1/P2).  
- **Deadline (d) ambiguity:** A stated deadline always counts, regardless of proximity.  
- **Urgent request (f) exclusion:** A request to "follow the usual schedule" negates f.  

## Output  
A priority label (P0, P1, P2, or P3) based on the first matching condition in the hierarchy.
