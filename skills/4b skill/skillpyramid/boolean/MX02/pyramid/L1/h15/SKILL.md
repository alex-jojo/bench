---
name: MX-mx02-h15
description: |
  **Skill Induction:**
---

The email's priority is determined by the first true condition among **a (service failure)**, **b (customer affected)**, and **c (no workaround)**. If none are true, the default applies. In this case, **a is true** (service failure reported), so the priority is **P0**.  

# Skill Induction

## Purpose  
To determine email priority by evaluating conditions in a strict sequence, delegating to a shared atomic capability for condition-based prioritization.

## When to Use  
- When determining priority based on a predefined condition order (a → b AND c → d, e, f → default).  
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
[reuse skill: Email Priority Evaluation Sequence | when: a → b AND c → d, e, f → default | provides: priority level P0-P3]

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
