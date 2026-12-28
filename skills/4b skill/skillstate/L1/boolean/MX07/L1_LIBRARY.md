# L1 Skill Library

## MX07-001



The skill is that **if the email states a deadline (d) or the sender explicitly asks for urgent/immediate action (f), the priority is P0**. 

**Testable Condition**:  
If **d** (deadline) is true **or** **f** (urgent request) is true, then the priority is **P0**. This accounts for cases where either a strict deadline or an explicit urgency overrides other factors, ensuring critical tasks are prioritized. 

**Rationale**:  
- The first email has a deadline (d) and urgent request (f), triggering P0.  
- The second email has an urgent request (f), also triggering P0.  
- Both cases were incorrectly labeled as P1 in submissions, confirming that P0 is the correct priority when either d or f applies.  
- This rule aligns with the policy of prioritizing urgency (f) and deadlines (d) over other factors like service failures (a) or workarounds (c).

## MX07-002



The skill is: **If the email contains a deadline (d) and the sender explicitly requests urgent or immediate action (f), the priority is P0.**  

This is derived from the pattern that when both a deadline and an urgent request are present, the priority is highest (P0), as seen in cases where the sender is an executive (e) and the request is urgent (f), or when a service failure (a) is confirmed alongside a deadline and urgent action. The presence of a deadline (d) and urgent request (f) consistently overrides other factors like workaround availability (c) or customer impact (b) in determining the highest priority.  

**Testable Condition:**  
If (d AND f) is true, then the priority is P0.  
Otherwise, evaluate subsequent conditions (e.g., service failure or customer impact) in order, with the default being P3.

## MX07-003



The skill is that the priority is determined by the first of the following conditions that is true:  
1. **P0** if (a AND b) OR (c AND d) OR e is true.  
2. **P1** if (a AND c) OR (b AND d) OR (e AND f) is true.  
3. **P2** if (a AND d) OR (b AND e) OR (c AND f) is true.  
4. **P3** otherwise.  

This prioritizes urgency based on the combination of service failure, customer impact, deadlines, and executive involvement, with the first applicable condition dictating the priority. The rule accounts for cases where deadlines (d) or lack of workarounds (c) override other factors, as seen in the first email (P0) and the second email (P3).

## MX07-004



The priority is determined by evaluating the following conditions in order:  
1. **If (a OR b) is true** (service failure or customer affected), set priority to **P0**.  
2. **Else, if (c OR d) is true** (no workaround or deadline), set priority to **P0**.  
3. **Else, if (e OR f) is true** (executive sender or explicit urgent request), set priority to **P0**.  
4. **Otherwise**, default to **P3**.  

This rule prioritizes urgency based on critical factors like service failures, customer impact, deadlines, or high-level requests (executives/urgent demands), ensuring the most critical cases are addressed first.

## MX07-005



The skill is: **If the email reports no service failure (a is false) and the sender is an executive (e is true), and the customer's business is unaffected (b is false), and there is no deadline (d is false), and a workaround is available (c is false), then the priority is P1.** 

However, this is specific to the first email. A more general rule derived from the three emails is that **when the service is not failing (a is false) and the sender is an executive (e is true), the priority is P1**. This aligns with the first and third emails, where the sender is an executive and the service is functioning normally, but the priority is P1. The second email, which has a deadline and no workaround, also results in P1, suggesting that the presence of a deadline (d) and no workaround (c) may not override the executive sender (e) in this context. Thus, the key factor is the sender being an executive (e) when the service is not failing (a is false), leading to P1. 

**Testable Condition:** If the sender is an executive (e) and the service is not failing (a is false), then the priority is P1.

## MX07-006



The priority is determined by the presence of a service failure (a), customer business impact (b), and no workaround (c). When all three are true, the priority is **P2**. This is supported by the first email, where these conditions are met and the correct label is P2. While other factors like deadlines (d) or executive sender (e) might influence priority, the provided data confirms that a, b, and c being true consistently map to P2. 

**Skill:**  
If the email reports a service failure (a), the customer's business is affected (b), and there is no workaround available (c), then the priority is **P2**.

## MX07-007



The skill is: **If the sender is an executive (e) and there is a deadline (d), then the priority is P3.**  

This is derived from the observation that both emails have a deadline (d) and the sender is an executive (e), and both are correctly labeled as P3. While other factors like the presence of a workaround (c) or urgent action (f) vary, the combination of a deadline and an executive sender consistently leads to P3 in both cases. The conditions a (service failure), b (customer affected), and c (no workaround) are not triggered in either email, but the default (P3) applies when none of these are true. However, the presence of d and e overrides this, ensuring P3 is assigned when both are true.  

**Testable condition:**  
If (d is true) AND (e is true), then the priority is P3.  
This rule accounts for the two examples and aligns with the observed outcomes.
