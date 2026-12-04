---
name: email-priority-hierarchy-evaluation
description: |
  **High-level framework for evaluating email priority through sequential condition checks**
---

# Email Priority Hierarchy Evaluation  

## Purpose  
Determine the priority (P0-P3) of an email by sequentially evaluating conditions for service failures, deadlines, executive urgency, business impact, and workarounds, following a predefined hierarchical order.  

## When to Use  
When assessing the urgency of an email based on explicit content (e.g., service failures, deadlines, urgency requests) and metadata (e.g., sender role).  

## Inputs / Expected Context  
- Email content with explicit statements about service failures (a), business impact (b), workarounds (c), deadlines (d), sender role (e), and urgency requests (f).  
- Boolean flags for conditions: a, b, c, d, e, f.  

## Workflow  
1. **P0 Check**: If **a (service failure)**, **b (business impact)**, **c (no workaround)**, and **d (deadline)** are all true → assign **P0**.  
2. **P1 Check**: If **e (executive sender)**, **d (deadline)**, or **f (urgent request)** is true → assign **P1**.  
3. **P1 Check**: If **b (business impact)** and **c (no workaround)** are true → assign **P1**.  
4. **P0 Check**: If **f (urgent request)** is true (even without other conditions) → assign **P0**.  
5. **P1 Check**: If **c (no workaround)** and **d (deadline)** are true → assign **P1**.  
6. **P1 Check**: If **b (business impact)** is true (regardless of other factors) → assign **P1**.  
7. **Default**: If none of the above apply → assign **P3**.  

## Verification  
Confirm the assigned priority matches the first condition in the sequence that evaluates to true, with higher-priority conditions overriding lower ones.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict sequence (1–7).  
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d).  
- Explicit urgency (f) overrides lower-priority conditions unless explicitly constrained by sender directives.  
- Deadlines (d) are always counted but may be overridden by higher conditions.  

## Output  
Priority label (P0-P3) based on the evaluated conditions and their hierarchical precedence.  

---  

This abstract skill encapsulates the shared hierarchical evaluation logic across all instance-specific skills (MX-mx07-hXX) and the existing `priority-evaluation-framework`. It avoids merging or replacing lower-level skills, instead describing how they compose into a unified priority classification system.
