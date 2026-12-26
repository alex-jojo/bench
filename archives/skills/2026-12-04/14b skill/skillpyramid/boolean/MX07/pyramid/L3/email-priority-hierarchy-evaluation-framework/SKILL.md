---
name: email-priority-hierarchy-evaluation-framework
description: |
  **High-level pattern for determining email priority through sequential condition checks with strict precedence rules**
---

# Email Priority Hierarchy Evaluation Framework  

## Purpose  
Define the overarching logic for classifying email priority (P0-P3) by sequentially evaluating conditions (a-f) in a strict hierarchical order, where higher-priority conditions override lower ones. This framework unifies all instance-specific skills (MX-mx07-hXX) and the existing `email-priority-hierarchy-evaluation` skill.  

## When to Use  
When establishing the structural logic for evaluating email urgency based on explicit content (service failures, deadlines, urgency requests) and metadata (sender role). This applies to all email prioritization workflows within the organization.  

## Inputs / Expected Context  
- A standardized set of boolean flags for conditions:  
  - a: Service failure  
  - b: Business impact  
  - c: No workaround  
  - d: Deadline stated  
  - e: Executive sender  
  - f: Explicit urgency request  
- A strict evaluation sequence (1–7) as defined in the framework  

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
A unified priority classification system (P0-P3) that all instance-specific skills (MX-mx07-hXX) and the `email-priority-hierarchy-evaluation` skill compose into, ensuring consistency across email prioritization workflows.
