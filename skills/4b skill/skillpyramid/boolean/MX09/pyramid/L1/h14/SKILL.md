---
name: MX-mx09-h14
description: |
  Determines email priority using the shared conditional evaluation framework for service failure, customer impact, and other factors.
---

# MX-mx09-h14: Email Priority Determination

## Purpose  
Evaluate email urgency by delegating to the shared conditional evaluation framework for service failure, customer impact, and other factors.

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
1. [reuse skill: email-priority-determination | when: a is true | provides: priority P0]  
2. [reuse skill: email-priority-determination | when: d is true | provides: priority P0]  
3. [reuse skill: email-priority-determination | when: c is true | provides: priority P2]  
4. [reuse skill: email-priority-determination | when: b is true | provides: priority P1]  
5. [reuse skill: email-priority-determination | when: e or f is true | provides: priority P0 or P3]  
6. [reuse skill: email-priority-determination | when: none of the above | provides: priority P3]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f) is correctly evaluated.  
- Validate that the priority aligns with the framework's rules.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
