# L1 Skill Library

## MX11-001



The skill is: **If the email contains (a AND b) OR (e AND f) OR (d AND e AND f), then the priority is P0. Otherwise, the priority is P3.**

**Explanation:**  
The priority is determined by evaluating three conditions in order:  
1. **(a AND b)**: Service failure and customer business affected → P0.  
2. **(e AND f)**: Sender is an executive and explicitly asks for urgent action → P0.  
3. **(d AND e AND f)**: Deadline exists, sender is an executive, and urgent action is requested → P0.  
If none of these conditions are met, the default priority is **P3**.  

**Key Evidence:**  
- The first email fails all three conditions (no service failure, customer unaffected, no deadline/urgent action), so the default **P3** is correct.  
- The third email satisfies **(a AND b)** (service failure and customer blocked), leading to **P0**.  
- The second email satisfies **(e AND f)** (executive and urgent request), leading to **P0**.  
- The fourth email satisfies **(e AND f)** (urgent request, even though the sender is not an executive), but the condition **(e AND f)** is still valid, leading to **P0**.  

This rule ensures that urgent, critical, or time-sensitive scenarios are prioritized, while non-urgent cases default to lower priority.

## MX11-002



The skill is: **If the sender is an executive (e) or the email explicitly requests urgent action (f), the priority is P0. Otherwise, if the service failure is reported (a), the priority is P0. If the customer's business is affected (b), the priority is P1. If no workaround is available (c), the priority is P3. If a deadline is stated (d), the priority is P0. If none of these apply, the priority is P3.**  

**Testable Condition:**  
If (e is true) OR (f is true) → P0.  
Else if a is true → P0.  
Else if b is true → P1.  
Else if c is true → P3.  
Else if d is true → P0.  
Else → P3.  

This rule aligns with the two emails:  
- **First email**: Sender is an executive (e: true) → P0 (correct label is not P1, confirming this rule).  
- **Second email**: Urgent action requested (f: true) → P0 (matches the submitted label and likely correct priority).

## MX11-003



The skill is: **If either a (service failure) or b (customer's business is affected) is true, then the priority is P0. Otherwise, if c (no workaround) or d (deadline) is true, then P1. If e (executive) or f (urgent request) is true, then P2. Else, P3.**

**Testable Condition:**  
If (a OR b) is true → P0.  
Else if (c OR d) is true → P1.  
Else if (e OR f) is true → P2.  
Else → P3.  

This rule prioritizes urgency from service failures or customer impact (P0), then deadlines/workarounds (P1), followed by executive involvement or explicit urgency (P2), with default P3 for all other cases. The conditions use each of the six facts (a-f) exactly once across the three checks.

## MX11-004



The skill is: **If the email includes a deadline (d) and the sender is an executive (e), the priority is P0.**  

**Testable condition:**  
If (d is true AND e is true), then the priority is P0.  

**Rationale:**  
The email includes a deadline (d: "delivery must be completed by 09:00 on November 10") and the sender is an executive (e: "Chief Operating Officer"). These two facts (d and e) directly trigger the highest priority (P0) under the organization's policy, as the deadline and executive authority indicate urgency and criticality. The example where this condition was met (correct label P0) confirms this rule. Other conditions (e.g., customer impact or workaround availability) do not override this when both d and e are true.

## MX11-005



The skill is: **If the email reports a service failure (a) or the customer's business is affected and there's no workaround (b and c) or a deadline exists (d), or the sender is an executive (e) or explicitly requests urgent action (f), then the priority is P0. Otherwise, the priority is P3.**  

This rule captures the prioritization logic by evaluating the most critical factors first (service failure, deadlines, executive involvement, or explicit urgency) and defaults to the lowest priority (P3) when none of these conditions are met. The conditions are ordered to prioritize urgency and impact over less critical factors.

## MX11-006



The skill is: **If the email reports a service failure (a) → P0; else if the customer's business is affected (b) or no workaround is available (c) → P1; else P3.**  

This is derived from the example where the email explicitly states "no workaround is available (c)" and "This is urgent" (f), but the first true condition among a, b, c is **c**, which maps to P1. The priority is determined by the first true condition in the ordered checks (a → b → c), with the default being P3. The condition accounts for the example's correct label (P1) and aligns with the three conditions (a, b, c) and default (P3) as per the problem's structure.  

**Testable condition:**  
If **a** is true → P0;  
else if **b** is true → P1;  
else if **c** is true → P1;  
else → P3.  

This rule rejects P0 only when **a** is true, P1 when **b** or **c** is true, and P3 otherwise. It resolves the example's case by prioritizing **c** (no workaround) over **b** (customer affected), even though both are true in the email.

## MX11-007



The priority is determined by the presence of specific conditions that indicate urgency or criticality. The key factors are:

1. **Service Failure (a)**: If the service is down, the priority is **P0**.  
2. **Deadline (d)**: If a deadline is explicitly stated, the priority is **P0**.  
3. **Executive Urgency (e and f)**: If the sender is an executive and explicitly requests urgent action, the priority is **P0**.  
4. **Customer Impact with No Workaround (b and c)**: If the customer's work is affected and no workaround is available, the priority is **P1**.  
5. **Default**: If none of the above conditions apply, the priority defaults to **P2**.  

**Skill**:  
If the email reports a service failure (a), states a deadline (d), or is from an executive requesting urgent action (e and f), the priority is **P0**. If the customer's work is blocked and no workaround is available (b and c), the priority is **P1**. Otherwise, the priority is **P2**.  

This rule prioritizes critical issues (service failure, deadlines, executive urgency) over less urgent scenarios (customer impact without a workaround).

## MX11-008



The priority is determined by evaluating the email's content against specific conditions. If none of the three conditions (related to service failure, customer impact, deadlines, executive involvement, or urgency) are met, the default priority is **P3**. 

**Skill:**  
If none of the following conditions are true:  
1. **(a AND b) OR (c AND d) OR (e AND f)** (service failure + customer impact, no workaround + deadline, or executive urgency),  
2. **(a AND d) OR (b AND c) OR (e AND d)** (service failure + deadline, customer impact + no workaround, or executive deadline),  
3. **(a AND f) OR (b AND d) OR (c AND e)** (service failure + urgency, customer impact + deadline, or no workaround + executive),  
then the priority is **P3**.  

This rule ensures that only emails meeting specific critical criteria (e.g., service failure with a deadline, urgent executive request) are prioritized higher (P0-P2), while all others default to P3.
