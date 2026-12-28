---
name: MX-mx09-h18
description: |
  Determines email priority using the standardized email-priority-determination framework.
---

# Email Priority Determination (MX-mx09-h18)

## Purpose  
Delegate email priority evaluation to the standardized framework defined in email-priority-determination.

## When to Use  
- Emails requiring priority classification based on service failure, customer impact, no workaround, deadline, executive sender, or urgent request conditions.

## Inputs / Expected Context  
- Boolean flags for:  
  - `a`: Service failure (true/false)  
  - `b`: Customer's business affected (true/false)  
  - `c`: No workaround available (true/false)  
  - `d`: Deadline stated (true/false)  
  - `e`: Sender is an executive (true/false)  
  - `f`: Explicit urgent request (true/false)  

## Workflow  
[reuse skill: email-priority-determination | when: all conditions are provided | provides: priority classification]  

## Verification  
- Confirm the priority aligns with the standardized framework's condition evaluation.  
- Validate that the priority is assigned based on the first true condition in the sequence (a → d → c → b → e/f).  

## Constraints / Guardrails  
- Delegates to email-priority-determination for consistent priority classification.  
- Follows the strict condition order: a > d > c > b > e/f.  
- Deadlines (d) and executive status (e) override lower-priority factors if applicable.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
