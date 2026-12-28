---
name: MX-mx09-h20
description: |
  Email priority determination using a shared conditional evaluation framework.
---

# MX-mx09-h20: Service Failure with Deadline

## Purpose  
Determine email priority by evaluating service failure (a) and deadline (d) conditions through a shared priority determination skill.

## When to Use  
- Emails reporting service failures with associated deadlines.  
- When conditions (a, d) are explicitly stated.  

## Inputs / Expected Context  
- Boolean flags for:  
  - `a`: Service failure (true/false)  
  - `d`: Deadline stated (true/false)  

## Workflow  
[reuse skill: email-priority-determination | when: a or d is true | provides: priority P0 or P3]  
The email reports a service failure (a) and includes a deadline (d). The first true condition is **a** (service failure), which is the most urgent. However, the email also includes **d** (deadline), which would be P3. But since **a** is checked first and is true, it overrides the deadline. The sender is not an executive (e is false), and there is no explicit urgent request (f is false). The correct priority is **P0**.  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
- Validate that the priority aligns with the shared priority determination skill's logic.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P3**: None of the conditions apply.
