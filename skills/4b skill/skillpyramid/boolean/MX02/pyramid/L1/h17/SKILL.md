---
name: MX-mx02-h17
description: |
  **Skill Induction:**
---

The email's priority is determined by evaluating conditions in a strict sequence using the Email Priority Evaluation Sequence skill. This ensures consistent application of the condition order (a → b AND c → d, e, f → default) and resolves ambiguities in priority mapping.

# Skill Induction: Email Priority Determination

## Purpose  
To determine email priority by delegating to a standardized evaluation sequence, ensuring consistent application of condition order and priority mapping.

## When to Use  
- When resolving email priority based on a predefined condition order.  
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
[reuse skill: Email Priority Evaluation Sequence | when: conditions are evaluated | provides: priority determination]  
The skill delegates the priority calculation to the Email Priority Evaluation Sequence, ensuring strict condition order and correct priority mapping.  

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
