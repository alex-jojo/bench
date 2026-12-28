---
name: MX-mx09-h03
description: |
  Evaluates email priority using the shared email-priority-determination framework, delegating to the structured conditional logic for consistent urgency classification.
---

# Email Priority Determination for Executives

## Purpose  
Determine email urgency by delegating to the email-priority-determination skill, ensuring alignment with organizational conditions and priority rules.

## When to Use  
- Emails from executives (e) requiring priority classification.  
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
1. [reuse skill: email-priority-determination | when: all conditions are evaluated | provides: priority P0-P3]  
   - The shared framework checks conditions in sequence: a → d → c → b → e/f → default.  
   - If e is true and no higher-priority conditions apply, the priority is determined by the e/f check.  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
- Validate that the priority aligns with the shared framework's logic.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
