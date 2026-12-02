---
name: MX-mx02-h04
description: |
  Evaluates email priority using the Email Priority Evaluation Sequence skill for condition-based prioritization.
---

# MX-mx02-h04

## Purpose  
To determine email priority by delegating condition evaluation to a standardized atomic skill.

## When to Use  
- When the email's priority depends on a strict condition evaluation sequence.  
- When the email has a deadline (d) but no conditions (a, b, c) are met, defaulting to P3.  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
[reuse skill: Email Priority Evaluation Sequence | when: conditions a→b AND c→d, e, f→default | provides: priority level P0–P3]  

## Verification  
- Confirm the priority by checking the first true condition in the evaluation sequence.  
- Validate against organizational policy and example cases (e.g., deadline (d) does not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
