---
name: priority-evaluation-ordered-conditions
description: |
  Evaluate email priority using ordered condition checks: (a AND b AND NOT c) → P0, (c OR d) → P1, (e OR f) → P2, else P3.
---

# Priority Evaluation Based on Ordered Conditions  

## Purpose  
Determine email priority by sequentially evaluating conditions (a-f) against a structured hierarchy, assigning the first matching priority level (P0-P3).  

## When to Use  
- When assessing email urgency based on service failure, business impact, deadlines, sender role, or explicit urgency requests.  
- When conditions (a-f) are explicitly stated in the email.  

## Inputs / Expected Context  
- Observations of conditions a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request).  
- No conflicting or overriding policies beyond the defined condition hierarchy.  

## Workflow  
1. Check if **a (service failure)**, **b (business impact)**, and **¬c (workaround exists)** are all true → assign **P0**.  
2. If not, check if **c (no workaround)** or **d (deadline)** is true → assign **P1**.  
3. If not, check if **e (executive sender)** or **f (urgent request)** is true → assign **P2**.  
4. If none apply, assign **P3** (default).  
5. Ensure no lower-level skills override this hierarchy (e.g., specific cases where e/f might escalate priority despite lower conditions).  

## Verification  
- Confirm the email explicitly states the conditions triggering the assigned priority.  
- Validate that higher-priority conditions (e.g., a/b/¬c) are evaluated before lower ones (e.g., c/d).  

## Constraints / Guardrails  
- Evaluation must follow the strict order: P0 → P1 → P2 → P3.  
- Lower-level skills (e.g., Service-Failure-Business-Impact-No-Workaround-P0) must not bypass this hierarchy.  
- Do not assume urgency (e/f) overrides all conditions; only apply when no higher-priority conditions are met.  

## Output  
- A priority label (P0-P3) assigned based on the first true condition in the evaluation sequence.
