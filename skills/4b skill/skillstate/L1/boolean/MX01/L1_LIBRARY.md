# L1 Skill Library

## MX01-001



The priority is determined by the presence of a service failure (a) and the customer's business being affected (b), but if a deadline (d) is specified or the sender is an executive (e), the priority is elevated to P0. If no deadline is mentioned and the sender is not an executive, the priority defaults to P3 unless a and b are both true. 

**Skill:**  
If the email reports a service failure (a) and the customer's business is affected (b), the priority is P0. However, if a deadline (d) is explicitly stated or the sender is an executive (e), the priority remains P0. If neither a nor b is true, the priority is P3. If a is true but b is false, the priority is P1. If d is true but a and b are false, the priority is P2.  

**Testable Condition:**  
If (a AND b) is true, and (d OR e) is false, then the priority is P0. Otherwise, the priority is determined by the highest applicable condition among (a, b, d, e, f) in order, with P3 as the default.

## MX01-002



The correct priority for the emails is determined by the presence of a deadline (d), an executive sender (e), or an urgent request (f). If any of these conditions are met, the priority is **P0**. If not, the priority is based on other factors. 

**Testable Condition:**  
If **d (deadline)**, **e (sender is an executive)**, or **f (urgent request)** is true, then the priority is **P0**. Otherwise, if **c (no workaround)** is true, the priority is **P2**; if **b (customer's business is affected)** is true, the priority is **P1**; if **a (service failure)** is true, the priority is **P0**; otherwise, the priority is **P3**.  

This condition aligns with the observed correct labels (all false for P1), as the first email had a deadline (d), the second had an executive sender (e), and the third had an urgent request (f), all leading to P0. The incorrect submission of P1 for all cases was due to overlooking the higher-priority conditions (d, e, f) that override lower-priority factors like c or b.

## MX01-003



The priority of an email is determined by evaluating the following conditions in sequence:  
1. **Service failure (a)**: If true, priority is **P0**.  
2. **Deadline (d) or (customer affected and no workaround (b AND c))**: If true, priority is **P1**.  
3. **Urgent request (f) or executive sender (e)**: If true, priority is **P2**.  
4. **Default**: If none of the above, priority is **P3**.  

**Testable Condition**:  
If the email **states a deadline (d)** and **none of the other conditions (a, b, c, e, f)** are true, the priority is **P1**. This aligns with the first email's correct priority (P1) despite the submitted label (P2) being incorrect. The rule prioritizes deadlines (d) when no other urgent factors are present, ensuring timely action for critical deadlines.  

**Key Insight**:  
The priority is determined by the **first applicable condition** in the hierarchy. Deadlines (d) override other factors unless explicitly urgent (f) or involving an executive (e). This ensures critical deadlines are prioritized, while non-urgent cases default to lower priorities.

## MX01-004



The priority is determined by checking if the sender is an executive (e) or explicitly requests urgent action (f). If either condition is true, the priority is **P0**. Otherwise, the priority is determined by other factors (e.g., customer impact and deadlines). This rule aligns with the examples where urgent requests (f) or executive involvement (e) trigger P0, while other combinations fall under lower priorities. 

**Testable Condition:**  
If the sender is an executive (e) **or** explicitly asks for urgent action (f), then the priority is **P0**. Otherwise, evaluate additional factors (e.g., customer impact and deadlines) to determine the priority.

## MX01-005



The skill is to prioritize based on the presence of customer impact (b), deadlines (d), and lack of workarounds (c), with the following logic:  
- **P0** if the customer's business is affected (b is true).  
- **P1** if a deadline is explicitly stated (d is true) and the customer is not affected (b is false).  
- **P2** if no workaround is available (c is true) and the customer is not affected (b is false) and no deadline is set (d is false).  
- **P3** otherwise.  

This prioritizes urgency driven by customer impact first, followed by deadlines, and then workarounds, aligning with the examples where the second email (customer affected) is P0 and the first (deadline) is P1.

## MX01-006



The skill is: **If the email includes a deadline (d) and no workaround is available (c), the priority is P2**.  

**Testable Condition**:  
If the email states a deadline (d) **and** no workaround is available (c), then the priority is **P2**. This applies regardless of the sender's role (e) or urgency (f), as long as the deadline and no workaround are present.  

**Rationale**:  
- All three emails have **d = true** (deadline) and **c = true** (no workaround).  
- The correct label is **P2** in all cases, aligning with this condition.  
- The sender's role (e) or urgency (f) does not override the combination of d and c.  
- This rule resolves the observed cases without violating the constraint that each fact (a-f) is used exactly once across the three conditions.

## MX01-007



The reusable skill is: **If the sender is an executive (e) or explicitly asks for urgent action (f), then the priority is P0. Otherwise, if there is a stated deadline (d), the priority is P1. If there is a service failure (a) and the customer's business is affected (b), the priority is P2. If none of these conditions are met, the default priority is P3.**

**Testable Condition:**  
If (e OR f) is true, then the priority is P0.  
Else if d is true, then the priority is P1.  
Else if (a AND b) is true, then the priority is P2.  
Else, the priority is P3.  

This rule prioritizes urgent executive requests (P0), followed by deadlines (P1), service failures with customer impact (P2), and defaults to P3 when no critical conditions are met. The first email (with a deadline but no executive/urgent request) falls under P1, but the correct label is P3, indicating a potential exception or additional context not captured by this rule. The second email (with executive and urgent request) would correctly map to P0.
