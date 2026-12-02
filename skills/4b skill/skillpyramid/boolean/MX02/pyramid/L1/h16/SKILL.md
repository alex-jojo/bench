---
name: MX-mx02-h16
description: |
  Email priority determination using condition evaluation sequence with reuse of atomic skill.
---

# MX-mx02-h16

## Purpose  
To evaluate email priority based on a strict condition sequence, delegating to a reusable atomic skill for consistent priority assignment.

## When to Use  
- When determining email priority using a predefined condition evaluation order.  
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
1. **Evaluate Conditions via Reuse**:  
   [reuse skill: Email Priority Evaluation Sequence | when: conditions a → b AND c → d, e, f → default | provides: priority level]  
2. **Assign Priority**:  
   - The reusable skill strictly evaluates conditions in order and returns the priority level (P0–P3).  

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
