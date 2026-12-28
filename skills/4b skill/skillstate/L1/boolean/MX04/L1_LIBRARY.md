# L1 Skill Library

## MX04-001



The skill is: **If the sender is an executive (e) and the email does not explicitly request urgent or immediate action (f is false), then the priority is not P0.**  

This condition accounts for the first email, where the sender is an executive (e) and the email instructs to follow the usual schedule (f is false), leading to a correct label of P2 or P3 instead of P0. The second email, with f true, would trigger P0 as expected. This resolves the discrepancy in the first email's correct label by prioritizing the sender's role and the absence of urgency.

## MX04-002



The skill is: **If the sender explicitly requests urgent action (f) or a deadline (d) is stated, or the email reports a service failure (a), customer business impact (b), and no workaround (c) are all true, then the priority is P0. Otherwise, the priority is P3.**  

This condition prioritizes urgency based on explicit requests (f), deadlines (d), or critical failure scenarios (a, b, c). The three conditions are evaluated in order, with the first true condition determining the priority. If none apply, the default is P3.  

**Testable logic:**  
1. **If f is true → P0** (explicit urgent request).  
2. **Else if d is true → P0** (deadline specified).  
3. **Else if (a AND b AND c) is true → P0** (service failure, business impact, no workaround).  
4. **Else → P3** (default).  

This aligns with the feedback: the first email’s f and the second’s d both trigger P0, while the submitted labels (P1) are incorrect.

## MX04-003



The reusable skill is: **If the email reports a service failure (a), has a deadline (d), or is from an executive (e), the priority is P0. If the customer's business is affected (b), the priority is P1. If no workaround is available (c), the priority is P2. Otherwise, the priority is P3.**

**Testable Condition:**  
If **(a OR d OR e)** is true, then the priority is **P0**.  
If **b** is true, then the priority is **P1**.  
If **c** is true, then the priority is **P2**.  
Otherwise, the priority is **P3**.  

This rule prioritizes urgent issues (service failure, deadlines, executive involvement) as P0, followed by customer impact (P1), lack of workarounds (P2), and defaults to P3 for other cases. The conditions are ordered to ensure that the most critical factors (service failure, deadlines, executive requests) override less urgent ones.

## MX04-004



The skill is: **If the email explicitly states that there is currently no workaround available (fact c), then the priority is P0**. This is because the absence of a workaround (c) directly indicates a critical issue requiring immediate attention, overriding other factors like deadlines (d) or executive involvement (e). 

**Testable Condition**:  
If the email includes the statement "There is currently no workaround available for this request" (fact c), then the priority is **P0**. This rule applies regardless of other facts (a, b, d, e, f) because the lack of a workaround (c) is the most urgent factor under the organization's policy. 

**Rationale**:  
In the provided example, both emails include fact c ("no workaround available"), leading to P0. The first email's submitted label (P3) was incorrect, confirming that c takes precedence. The second email, with an added deadline (d) and urgency (f), still defaults to P0 because c is the first true condition. This skill ensures that critical issues without workarounds are prioritized immediately.

## MX04-005



The priority is determined by evaluating the following conditions in sequence:  
1. **If the email reports a service failure (a)**: P0.  
2. **If the customer's business is affected (b) or there is no workaround (c) or a deadline exists (d)**: P0.  
3. **If the sender is an executive (e) or explicitly requests urgent action (f)**: P0.  
4. **Default**: P3.  

**Skill**:  
The priority is **P0** if **a is true**, or **(b AND c) OR d is true**, or **e OR f is true**. Otherwise, the priority is **P3**. This captures scenarios where service failure, customer impact, deadlines, or executive/urgent requests trigger higher urgency.

## MX04-006



The priority is determined by evaluating the following conditions in order:  
1. **Service failure (a)** or **customer's business affected (b)** or **no workaround (c)** → **P0**.  
2. **Deadline (d)** or **executive sender (e)** → **P1**.  
3. **Urgent request (f)** → **P0**.  
4. **Default (P3)** if none of the above apply.  

**Skill:**  
If the email reports a service failure (a), indicates the customer’s business is affected (b), or states no workaround is available (c), the priority is **P0**. If a deadline (d) or an executive sender (e) is involved, the priority is **P1**. If the sender explicitly asks for urgent action (f), the priority is **P0**. Otherwise, the priority is **P3**.  

This prioritization balances urgency from service failures, customer impact, deadlines, executive involvement, and explicit urgency requests, ensuring critical issues (e.g., service outages, deadlines) are addressed first.

## MX04-007



The skill is: **If the email states that no workaround is available (fact c), then the priority is P2.**  

This is derived from the example where the email explicitly mentions "There is currently no workaround available for this request," which triggers condition c. The correct label (P2) aligns with this fact, as the absence of a workaround (c) overrides other factors like deadlines (d) or customer impact (b) in this case. The skill rejects other labels (P0, P1, P3) when c is true, ensuring prioritization based on the lack of a workaround.  

**Testable condition:**  
If fact `c` (no workaround available) is true, then the priority is **P2**.  
This rule applies regardless of other facts (a, b, d, e, f) being true or false, as the presence of c directly determines the priority.

## MX04-008



The priority is determined by evaluating three specific conditions in order. If none of these conditions are met, the default priority is **P3**. The conditions are:

1. **Service failure (a) is true**, and the customer's business is unaffected (b is false), no workaround is available (c is true), no deadline (d is false), the sender is not an executive (e is false), and the sender does not explicitly ask for urgent action (f is false).  
2. **A deadline (d) is true**, and the service failure (a) is false, the customer's business is unaffected (b is false), no workaround is available (c is false), the sender is not an executive (e is false), and the sender does not explicitly ask for urgent action (f is false).  
3. **The sender explicitly asks for urgent action (f) is true**, and the service failure (a) is false, the customer's business is unaffected (b is false), no workaround is available (c is false), no deadline (d is false), and the sender is not an executive (e is false).  

If none of these conditions are met, the default priority is **P3**. This rule ensures that only specific combinations of facts (e.g., service failure without a deadline or urgent request) trigger higher priorities, while most cases default to **P3**.
