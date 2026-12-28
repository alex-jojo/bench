---
name: MX-mx09-h13
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email's priority is determined by checking conditions a (service failure), b (customer affected), and c (no workaround). If all are false, the default (P2) is used. A stated deadline (d) or urgent request (f) overrides the default if present. In this case, the email includes a deadline (d) but no urgent request (f), so the default P2 applies.  

**Instance-Specific Guidance:**  
- **Deadline (d):** If a deadline is explicitly stated, it overrides the default (P2) and sets priority to P0 (if urgent) or P1/P2 (if not).  
- **Urgent Request (f):** A direct request for immediate action (e.g., "act immediately") raises priority to P0, even if a deadline is near.  
- **Workaround (c):** If a workaround is available, it reduces urgency, but a deadline still overrides.  

**Unresolved Alternative:**  
If the email includes both a deadline and an urgent request, the priority is determined by the urgency (f) over the deadline (d).  

# Email Priority Induction  

## Purpose  
Evaluate email urgency by delegating to a standardized priority determination framework.  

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
1. **Check service failure (a):**  
   [reuse skill: condition-a | when: a is true | provides: priority P0]  
2. **Else check deadline (d):**  
   [reuse skill: condition-d | when: d is true | provides: priority P0]  
3. **Else check no workaround (c):**  
   [reuse skill: condition-c | when: c is true | provides: priority P2]  
4. **Else check customer impact (b):**  
   [reuse skill: condition-b | when: b is true | provides: priority P1]  
5. **Else check executive sender (e) or urgent request (f):**  
   [reuse skill: condition-e-f | when: e or f is true | provides: priority P0 or P3]  
6. **Default:**  
   [reuse skill: email-priority-determination | when: none of the above | provides: priority P3]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
- Validate that the priority aligns with the first applicable condition.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
