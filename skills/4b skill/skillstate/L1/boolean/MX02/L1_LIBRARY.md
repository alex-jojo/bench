# L1 Skill Library

## MX02-001



The skill is: **If the sender is an executive (e) and the sender explicitly asks for urgent action (f), and the customer's business is unaffected (b is false), and there is a deadline (d), and there is no workaround available (c is true), then the priority is P0. Otherwise, the priority is determined by the first true condition among (a AND NOT b), (d AND NOT c), or (e AND NOT f), with the default being P3.**  

**Testable Condition:**  
If (e AND f AND NOT b AND d AND c), then P0.  
Otherwise, check:  
- If (a AND NOT b) → P0  
- If (d AND NOT c) → P1  
- If (e AND NOT f) → P2  
Default: P3.  

**Explanation:**  
The first email (correct: false) has e, f, NOT b, d, and NOT c (workaround available), so the condition fails. The second email (correct: false) has e, NOT f, and NOT b, but lacks d and c, so it falls under the default. The third email (untested) may trigger P0 if it meets the first condition. This skill resolves conflicts by prioritizing urgent executive requests with deadlines and no workaround, while defaulting to lower priorities when conditions are ambiguous.

## MX02-002



The skill is: **If the sender is an executive (e) or the email explicitly asks for urgent/immediate action (f), then the priority is P0. If a deadline (d) is stated and there is no urgent request (f), the priority is P1. If no workaround (c) is available, the priority is P1. Otherwise, the default priority is P3.**

**Testable condition:**  
If **(e is true) OR (f is true)**, then **P0**.  
Else if **(d is true) AND (f is false)**, then **P1**.  
Else if **(c is true)**, then **P1**.  
Else, **P3**.  

This rule prioritizes urgency (executive sender or explicit urgency) as the highest priority (P0), followed by deadlines with no urgency (P1), then lack of a workaround (P1), and defaults to P3 when none of these conditions apply.

## MX02-003



The reusable skill is: **If the sender explicitly requests urgent or immediate action (fact f), the priority is P0 regardless of other conditions.**  

**Testable Condition:**  
If the email contains a statement like "This is urgent. Please act immediately..." (fact f), then the priority is **P0**, overriding other factors such as service failures (a), customer impact (b), or lack of workarounds (c).  

**Rationale:**  
The email explicitly asks for urgent action (f is true), which directly triggers P0. Despite the absence of a service failure (a), customer impact (b), or workaround (c), the urgency in the sender’s request (f) overrides these conditions. This aligns with the example where the correct priority is not P3, indicating that the urgent request (f) is the decisive factor.

## MX02-004



The priority is determined by checking if any of the following conditions are true:  
- **a (service failure)**: If the service is down or failed, the priority is P0.  
- **d (deadline)**: If the email states a deadline for completing the work, the priority is P0.  
- **e (sender is executive)**: If the sender is an executive (e.g., Chief Operating Officer), the priority is P0.  

If none of these conditions are met, the priority is determined by whether the sender explicitly requests urgent action (**f**). If **f** is true, the priority is P0. Otherwise, the priority defaults to lower levels based on remaining conditions.  

**Testable Condition**:  
If **a**, **d**, or **e** is true, the priority is **P0**. If **f** is true, the priority is **P0**. Otherwise, the priority is determined by other factors (e.g., customer impact, workaround availability).  

This skill prioritizes urgent scenarios involving service failures, deadlines, or executive involvement, ensuring critical issues are addressed first.

## MX02-005



The priority of an email is determined by evaluating three conditions in sequence:  
1. **If the email reports a service failure (a) and either the customer's business is affected (b) or a workaround is available (c), then the priority is P0.**  
2. **If the email includes a deadline (d) or the sender is an executive (e), then the priority is P1.**  
3. **If the sender explicitly asks for urgent or immediate action (f), then the priority is P0.**  
4. **If none of the above conditions are met, the default priority is P1.**  

This rule prioritizes urgency from service failures with customer impact or explicit requests, while defaulting to P1 for cases without clear urgency factors.

## MX02-006



The priority is determined by the sender's role (executive) and the presence of urgent requests (f). If the sender is an executive (e) and the email is urgent (f), the priority is **P2**. However, if the service is failing (a) and the customer is unaffected (b is false), the priority is **P0**. Otherwise, the default priority is **P2**. 

**Skill:**  
If the sender is an executive (e) and the email is urgent (f), the priority is **P2**. If the service is failing (a) and the customer is unaffected (b is false), the priority is **P0**. Otherwise, the priority is **P2**.  

This skill accounts for the examples where the sender's role and urgency influence the priority, while service failures with unaffected customers trigger higher priority (P0).

## MX02-007



The skill is: **If the email reports a service failure (a), the customer's business is affected (b), there is no workaround (c), and no deadline (d), and the sender is not an executive (e), and the sender does not ask for urgent action (f), then the priority is P3.**  

This condition captures the first email's scenario where all critical factors (service failure, blocked business, no workaround, no deadline, non-executive sender, no urgent request) collectively result in the lowest priority (P3). The absence of a deadline or urgent action overrides higher-priority triggers like service failure, while the presence of a deadline or urgent action (as in the second email) would elevate the priority to P0. The rule ensures that only when all high-impact factors are present without overriding urgency, the priority defaults to P3.
