---
name: MX-mx02-h01
description: |
  Evaluates email priority using the shared atomic capability of condition-based sequencing, delegating to the Email Priority Evaluation Sequence when applicable.
---

# MX-mx02-h01

## Purpose  
To determine email priority based on condition evaluation, delegating to the Email Priority Evaluation Sequence for standardized processing.

## When to Use  
- When the sender is an executive (e) and no other conditions (a, b, c) apply.  
- When the default priority (P3) needs to be determined via the condition sequence.  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
1. **Check Condition a (Service Failure)**:  
   - If **a** is true, assign **P0**.  
2. **Check Condition b AND c (Customer Affected + No Workaround)**:  
   - If **b** is true and **c** is true, assign **P1**.  
3. **Reuse Email Priority Evaluation Sequence**:  
   [reuse skill: Email Priority Evaluation Sequence | when: e is true and a, b, c are false | provides: priority level based on condition sequence]  
4. **Default (P3)**:  
   - If none of the above conditions are true, assign **P3**.  

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
