---
name: MX-mx02-h12
description: |
  **Skill Induction:**
---

This skill leverages the Email Priority Evaluation Sequence to determine email priority based on condition evaluation order. It delegates the core logic of checking conditions (a → b AND c → d, e, f → default) to the shared atomic skill, ensuring consistency with organizational policy.

# MX-mx02-h12: Email Priority Induction

## Purpose  
To determine email priority by delegating the condition evaluation process to the Email Priority Evaluation Sequence, ensuring adherence to the specified condition order and priority mapping.

## When to Use  
- When assessing email priority based on organizational condition evaluation rules.  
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
[reuse skill: Email Priority Evaluation Sequence | when: condition order evaluation | provides: priority level]

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
