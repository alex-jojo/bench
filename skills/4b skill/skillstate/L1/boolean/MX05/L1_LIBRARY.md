# L1 Skill Library

## MX05-001



The reusable skill is: **If the email reports a service failure (a) and no workaround is available (c), or the customer's business is affected (b) and no workaround is available (c), or a deadline is explicitly stated (d) and the sender is an executive (e), then the priority is P0. Otherwise, the priority is determined by the absence of these conditions.**

**Testable Condition:**  
If (a is true AND c is true) OR (b is true AND c is true) OR (d is true AND e is true), then the priority is P0. Otherwise, the priority is not P0.  

**Explanation:**  
The four emails all have correct labels as false, indicating the priority was not P0. This suggests that the conditions for P0 (service failure with no workaround, customer impact with no workaround, or deadline with executive sender) were not met in any of the cases. The skill generalizes that P0 is only assigned when these specific combinations of facts are present, and otherwise defaults to lower priorities. The absence of these conditions (e.g., service running normally, customer unaffected, no deadline, or non-executive sender) excludes P0.

## MX05-002



The skill is to prioritize an email based on the presence of the most urgent conditions first. The priority is determined by evaluating the email for the following in order:  
1. **Service failure (a)**: If the email reports a service failure, assign **P0** (most urgent).  
2. **Customer's business is affected (b)**: If the service failure impacts the customer’s operations, assign **P0**.  
3. **Deadline (d)**: If the email states a strict deadline for resolution, assign **P0**.  
4. **Sender is an executive (e)**: If the sender is an executive, assign **P0**.  

If none of these conditions are met, default to **P3** (least urgent).  

**Key logic**:  
- **Service failure (a)** and **customer business impact (b)** are the highest-priority triggers.  
- **Deadline (d)** and **executive sender (e)** are secondary but still urgent.  
- **Workaround availability (c)** and **request for usual schedule (f)** are not conditions in this framework.  

**Testable condition**:  
If the email reports a service failure (a) or the customer’s business is affected (b), or a deadline is stated (d), or the sender is an executive (e), then the priority is **P0**. Otherwise, the priority is **P3**.  

**Rationale**: The email in the example includes a service failure (a), customer business impact (b), and a deadline (d), all of which are high-priority factors. The sender is an executive (e), further reinforcing urgency. The correct priority would be **P0**, as the submission of **P1** was incorrect.

## MX05-003



**Skill:**  
If the email reports a service failure (a is true), the priority is **P0**. If the customer's business is affected and no workaround is available (b AND c), the priority is **P1**. If the email states a deadline (d), is from an executive (e), or explicitly requests urgent action (f), the priority is **P2**. Otherwise, the priority is **P3**.  

**Rationale:**  
The priority is determined by evaluating the conditions in order:  
1. **a (service failure)** takes precedence, leading to **P0**.  
2. **b AND c (customer affected and no workaround)** leads to **P1**.  
3. **d (deadline), e (executive), or f (urgent request)** leads to **P2**.  
4. All other cases default to **P3**.  

This aligns with the examples:  
- First email (a true) → **P0** (correct label is not P2).  
- Second email (d and f true) → **P2**.  
- Third email (a true) → **P0**.  

The skill accounts for conflicting factors (e.g., a true overrides d/f) and ensures the most urgent conditions (service failure) are prioritized.

## MX05-004



The skill is determined by evaluating the email's content against specific conditions in order of urgency. The priority is assigned based on the first true condition among the following:  

1. **Service failure (a)** → P0  
2. **Customer's business is affected (b)** → P1  
3. **No workaround available (c)** → P2  
4. **Deadline (d)** → P0  
5. **Sender is an executive (e)** → P0  
6. **Sender explicitly asks for urgent action (f)** → P0  
7. **Default (none of the above)** → P3  

**Testable Condition**:  
If the email reports a service failure (a), the priority is **P0**. If not, check if the customer’s business is affected (b) → **P1**. If not, check if no workaround is available (c) → **P2**. If none of these, check for a deadline (d), an executive sender (e), or an explicit urgent request (f) → **P0**. If none apply, the priority defaults to **P3**.  

This rule prioritizes urgency based on the email’s content, with service failures, deadlines, and executive involvement overriding lower-level conditions.

## MX05-005



The priority is determined by the presence of a service failure (a) and a deadline (d). If both are true, the priority is P0. This is supported by the two emails, where both have a service failure and a deadline, leading to P0. The customer's status (b) and other factors (c, e, f) do not override this rule in these cases. 

**Skill:**  
If the email reports a service failure (a) and includes a stated deadline (d), then the priority is P0. This condition accounts for both the critical nature of the service failure and the time-sensitive requirement to meet the deadline.

## MX05-006



The priority is determined by the presence of any of the following conditions:  
- **a**: The email reports a service failure.  
- **b**: The customer's business is affected.  
- **c**: No workaround is available.  

If any of these conditions is true, the priority is **P1**. If none are true, the default priority is **P3**.  

**Skill**:  
If the email reports a service failure (a), the customer's business is affected (b), or no workaround is available (c), then the priority is **P1**. Otherwise, the priority is **P3**.  

This approach ensures that urgent scenarios (service failure, customer impact, or no workaround) are prioritized over non-urgent cases. The conditions are evaluated in order of their urgency, but the priority level is consistently set to **P1** for any of these factors, reflecting the observed correct labels in the examples.

## MX05-007



The priority of an email is determined by the following rule:  
**If the sender explicitly asks for urgent or immediate action (f is true), then the priority is P0.**  
If the sender is an executive (e is true) and there is no urgent request (f is false), then the priority is P2.  
Otherwise, the priority defaults to P3.  

This rule accounts for the critical factors of urgency (f) and executive authority (e), which directly influence the urgency of the email. The first email, from an executive without an urgent request, is labeled P2, while the second email, with an explicit urgent request, is labeled P0. The absence of a deadline (d) or service failure (a) or customer impact (b) does not override these conditions.

## MX05-008



The priority is **P3** when the customer's business is affected (b) and there is no workaround (c), but there is no deadline (d) and no explicit urgent request (f). This is the default priority unless conditions like a service failure (a), a deadline (d), or an urgent request (f) are present. 

**Skill Condition:**  
If the customer's business is affected (b) and there is no workaround (c), and there is no deadline (d) and no urgent request (f), then the priority is P3. Otherwise, higher priority (P0-P2) applies based on the presence of a service failure (a), a deadline (d), or an urgent request (f). 

**Testable Rule:**  
If (b AND c) AND (NOT d) AND (NOT f), then priority is P3. Otherwise, use the first true condition among (a, d, f) to determine priority.
