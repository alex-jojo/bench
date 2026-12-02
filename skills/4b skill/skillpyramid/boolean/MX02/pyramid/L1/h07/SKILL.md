---
name: MX-mx02-h07
description: |
  **Skill:**
---

**Skill:**  
Uses the Email Priority Evaluation Sequence to determine priority based on the specified condition order. Overrides other conditions if a deadline (d) is explicitly stated.

# MX-mx02-h07

## Purpose  
To determine email priority using the standardized condition evaluation sequence, with a focus on deadline (d) as a critical override.

## When to Use  
- When an email explicitly states a deadline (d).  
- When the priority depends on the first true condition in the sequence (a → b AND c → d, e, f → default).  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
1. [reuse skill: Email Priority Evaluation Sequence | when: deadline stated | provides: priority determination]  
2. If the deadline (d) is explicitly stated, the priority is **P0**.  
3. If no deadline is stated, follow the standard condition order (a → b AND c → d, e, f → default).  

## Verification  
- Confirm the priority by checking the first true condition in the evaluation sequence.  
- Validate that deadlines (d) unambiguously override other conditions.  

## Constraints / Guardrails  
- The Email Priority Evaluation Sequence must be used for condition evaluation.  
- Deadlines (d) take precedence over other conditions unless explicitly overridden.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence, with deadlines (d) setting P0.
