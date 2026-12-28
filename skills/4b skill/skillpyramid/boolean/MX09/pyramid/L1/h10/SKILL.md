---
name: MX-mx09-h10
description: |
  Determines email priority based on the email-priority-determination framework, prioritizing deadlines (d) as per the shared conditional logic.
---

# Email Priority Determination (MX-mx09-h10)

## Purpose  
Delegate email priority evaluation to the email-priority-determination skill, ensuring adherence to the shared conditional logic and deadline prioritization.

## When to Use  
- Emails requiring urgent priority classification.  
- When conditions (a, b, c, d, e, f) are explicitly stated.  

## Inputs / Expected Context  
- Boolean flags for:  
  - `a`: Service failure (true/false)  
  - `b`: Customer's business affected (true/false)  
  - `c`: No workaround available (true/false)  
  - `d`: Deadline stated (true/false)  
  - `e`: Sender is an executive (true/false)  
  - `f`: Explicit urgent request (true/false)  

## Workflow  
[reuse skill: email-priority-determination | when: a, b, c, d, e, f are provided | provides: priority P0-P3 based on first true condition]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
- Validate that the priority aligns with the email-priority-determination framework.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
