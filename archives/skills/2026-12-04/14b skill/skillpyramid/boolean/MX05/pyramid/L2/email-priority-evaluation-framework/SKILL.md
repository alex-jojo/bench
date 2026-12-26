---
name: email-priority-evaluation-framework
description: |
  Determine email priority via hierarchical condition checks: (a ∧ b ∧ ¬c) → P0, (c ∨ d) → P1, (e ∨ f) → P2, else P3.
---

# Email Priority Evaluation Framework  

## Purpose  
Establish a structured hierarchy for assigning email priorities (P0-P3) based on explicit conditions (a-f), ensuring strict sequential evaluation of urgency factors.  

## When to Use  
- When assessing email urgency using service failure (a), business impact (b), workaround status (c), deadlines (d), sender role (e), and urgency requests (f).  
- When conditions are explicitly stated in the email and no overriding policies exist.  

## Inputs / Expected Context  
- Observations of conditions a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request).  
- No conflicting policies or exceptions to the defined condition hierarchy.  

## Workflow  
1. **Check for P0**: If **a (service failure)**, **b (business impact)**, and **¬c (workaround exists)** are all true → assign **P0**.  
2. **Check for P1**: If **c (no workaround)** or **d (deadline)** is true → assign **P1**.  
3. **Check for P2**: If **e (executive sender)** or **f (urgent request)** is true → assign **P2**.  
4. **Default to P3**: If none of the above apply → assign **P3**.  
5. **Strict Order**: Higher-priority conditions must be evaluated before lower ones; lower-level skills (e.g., specific cases) must not bypass this hierarchy.  

## Verification  
- Confirm the email explicitly states the conditions triggering the assigned priority.  
- Validate that higher-priority conditions (e.g., a/b/¬c) are evaluated before lower ones (e.g., c/d).  
- Ensure no lower-level skills override the hierarchy (e.g., e/f do not escalate priority if a/b/¬c is met).  

## Constraints / Guardrails  
- **Strict Evaluation Order**: P0 → P1 → P2 → P3.  
- **No Overriding**: Lower-level skills (e.g., Service-Failure-Business-Impact-No-Workaround-P0) must not bypass this hierarchy.  
- **No Assumptions**: Urgency (e/f) does not override conditions unless no higher-priority conditions are met.  

## Output  
- A priority label (P0-P3) assigned based on the first true condition in the evaluation sequence.
