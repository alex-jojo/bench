# L1 Skill Library

## MX03-001



The priority of an email is determined by the presence of specific conditions involving service failure, customer impact, deadlines, executive involvement, and urgent requests. The testable condition is:  
**If the email includes both a stated deadline (d) and the sender is an executive (e), the priority is P0. If the sender explicitly requests urgent action (f), the priority is P1. If the email reports a service failure (a), customer business impact (b), and no workaround (c), the priority is P2. Otherwise, the priority is P3.**  

This rule prioritizes deadlines and executive involvement as the highest urgency (P0), followed by explicit urgent requests (P1), then service failures with no workaround (P2), and defaults to P3 for other cases. The first true condition in this order determines the priority.

## MX03-002



The priority of the email is determined by the first true condition among the three ordered conditions. The email reports a service failure (a = true), which is the highest priority (P0). While other factors like the deadline (d = true) and the sender being an executive (e = true) are relevant, the service failure (a) takes precedence. The correct label for this email is **P0**. 

**Skill:**  
If the email reports a service failure (a = true), prioritize it as P0 regardless of other factors like deadlines or executive involvement. This is because the service failure is the most urgent condition according to the organization's policy.

## MX03-003



The skill is to prioritize an email based on the first true condition among the six facts (a-f), with the following mapping:  
- **P0** if **a (service failure)**, **b (customer affected)**, **d (deadline)**, **e (executive)**, or **f (urgent request)** is true.  
- **P1** if **c (no workaround)** is true.  
- **P3** if none of the above conditions are true.  

This prioritization ensures that critical issues (service failures, deadlines, executive involvement, or urgent requests) are addressed first, while the absence of a workaround (c) or other non-urgent factors defaults to the lowest priority (P3).  

**Testable Condition:**  
If **a, b, d, e, or f** is true, the priority is **P0**. If **c** is true, the priority is **P1**. Otherwise, the priority is **P3**.  

This rule accounts for the first true condition in the ordered list (a, b, c, d, e, f), aligning with the organization’s policy to escalate urgency based on the most critical factors first.

## MX03-004



The priority is determined by evaluating the conditions in the order **a (service failure)**, **b (customer's business affected)**, **c (no workaround)**, **d (deadline)**, **e (sender is executive)**, and **f (urgent request)**. The first true condition sets the priority. If none are true, the default is **P3**. 

**Skill:**  
If the email reports a service failure (**a** is true), the priority is **P0**. If **a** is false, check **b** (customer affected). If **b** is false, check **c** (no workaround). If **c** is true, the priority is **P2**. If **c** is false, check **d** (deadline). If **d** is true, the priority is **P1**. If **d** is false, check **e** (sender is executive). If **e** is true, the priority is **P1**. If **e** is false, check **f** (urgent request). If **f** is true, the priority is **P0**. If none of the conditions are true, the priority defaults to **P3**.  

This prioritization ensures that critical issues (e.g., service failure, urgent requests) are addressed first, while deadlines and workarounds influence the priority when service failures or customer impacts are absent.

## MX03-005



The priority is determined by evaluating the following conditions in order:  
1. **Service failure (a) and customer unaffected (not b)**: If true, priority is **P0**.  
2. **No workaround available (c)**: If true, priority is **P0**.  
3. **Deadline (d) or executive urgency (e AND f)**: If true, priority is **P0**.  

If none of these conditions apply, the default priority is **P3** (least urgent).  

**Skill**:  
The priority is **P0** if the email reports a service failure and the customer is unaffected, or if no workaround is available, or if a deadline is specified or the sender is an executive requesting urgent action. Otherwise, the priority defaults to **P3**.  

This rule prioritizes urgency based on service failure, lack of workaround, deadlines, and executive requests, ensuring critical issues (e.g., service outages, urgent deadlines) are addressed immediately.

## MX03-006



The priority is determined by the presence of critical factors that escalate urgency. The skill is:  
**If the email reports a service failure (a) or includes a deadline (d) or urgent request (f), the priority is P0. If none of these apply, check if the sender is an executive (e); if so, the priority is P1. Otherwise, the priority is P3.**  

This rule prioritizes service failures (P0), deadlines/urgent requests (P0), executive involvement (P1), and defaults to P3 for other cases. The first email (with no a/d/f but e) is P1, while the second/third emails (with d/f) are P0.

## MX03-007



The skill is: **If the email states a deadline (d is true), prioritize P0. If a service failure (a) is reported and no workaround (c) is available, prioritize P2. If the sender is an executive (e) or explicitly requests urgent action (f), prioritize P0. Otherwise, default to P3.**

**Testable Condition:**  
If **d is true**, then **P0**.  
Else, if **a is true and c is true**, then **P2**.  
Else, if **e is true or f is true**, then **P0**.  
Otherwise, **P3**.  

This condition prioritizes deadlines (P0) and urgent requests (P0), while addressing service failures with no workaround (P2) when no deadline or urgent action is present. The default (P3) applies when none of the above conditions are met.

## MX03-008



The skill is: **If the customer's business is affected (b) and a deadline is set (d), but the sender is not an executive (e is false) and a workaround is available (c is false), then the priority is P3. Otherwise, use the default priority P3.**

**Testable Condition:**  
If (b is true AND d is true AND e is false AND c is false), then the priority is P3. Otherwise, the priority is P3.  

**Explanation:**  
The two emails both have the customer's business affected (b) and a deadline (d), but the sender is not an executive (e is false) and a workaround is available (c is false). Despite these factors, the correct priority is P3, indicating that the presence of a deadline and customer impact does not elevate the priority when a workaround exists and the sender is not an executive. This aligns with the default priority P3 when none of the higher-priority conditions (a, b, c) are met.
