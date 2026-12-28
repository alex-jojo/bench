# L1 Skill Library

## MX06-001



The skill is: **If the email reports a service failure (a) and a workaround is available (c is false), then the priority is not P0, even if the sender is an executive (e), a deadline is stated (d), or urgent action is requested (f).**

**Testable Condition:**  
If **a is true** and **c is false**, then the priority is not P0, regardless of the truth values of **d**, **e**, or **f**. This is because the availability of a workaround (c) negates the urgency implied by a service failure (a), even when other factors like deadlines or executive involvement (e) suggest high priority. The presence of a workaround (c) indicates that the issue is not critical enough to warrant P0, even with other urgent indicators.  

This rule resolves the example where a service failure (a) and a workaround (c is false) coexist, leading to a priority not being P0 despite other urgent factors.

## MX06-002



The skill is: **If the email contains a deadline (d) or an urgent request (f), the priority is P0. If the sender is an executive (e) and there is no deadline or urgent request, the priority is P3. Otherwise, the priority is P3.**  

**Testable Condition:**  
If (d OR f) is true, then the priority is P0. If (e AND NOT d AND NOT f) is true, then the priority is P3. Otherwise, the priority is P3.  

**Explanation:**  
- **P0** is triggered when there is a deadline (d) or an urgent request (f), as these indicate immediate action required.  
- **P3** is assigned when the sender is an executive (e) but no deadline or urgency is mentioned, as the default priority for non-urgent, non-critical cases.  
- The first condition (a AND b AND c) is not explicitly tested in the examples, but the provided emails align with the rule that deadlines or urgency override other factors.

## MX06-003



The skill is: **If the email reports a service failure (a) and either the customer's business is affected (b) or no workaround is available (c), or a deadline is stated (d), then the priority is P0. If the sender is an executive (e), the priority is P1. If the sender explicitly asks for urgent or immediate action (f), the priority is P2. Otherwise, the priority is P3.**  

This rule prioritizes service failures with customer impact or no workaround as the most urgent (P0), then executive involvement (P1), followed by explicit urgent requests (P2), and defaults to P3 for all other cases. The two emails in the example demonstrate this: the first email (executive with urgent request) would map to P1, while the second (service failure with no workaround) maps to P0. The submitted label of P2 for both was incorrect, confirming the rule's validity.

## MX06-004



The skill is determined by evaluating the sender's urgency request (f) and the service status (a), along with deadlines (d) and executive status (e). The priority is set as follows:  

**Skill:**  
If the sender explicitly asks for urgent action (f is true) and the service is running normally (a is false), the priority is **P0**.  
If there is a stated deadline (d is true), the priority is **P1**.  
If the sender is an executive (e is true) or the sender explicitly asks for urgent action (f is true), the priority is **P2**.  
Otherwise, the priority is **P3**.  

This rule prioritizes urgent requests (f) when the service is operational (a is false), deadlines (d), and executive involvement (e) as secondary factors, with default priority P3 for other cases. The conditions are evaluated in order, ensuring the first applicable rule determines the priority.

## MX06-005



The priority is determined by evaluating the following conditions in order:  
**If (a AND (b OR c)) OR d OR (e OR f), then P0. Otherwise, P3.**  

**Explanation:**  
- **a (service failure)** combined with **b (customer's business affected)** or **c (no workaround)** triggers P0.  
- **d (deadline)** directly elevates priority to P0.  
- **e (sender is executive)** or **f (urgent request)** also mandates P0.  

This rule ensures that critical factors like service failure, deadlines, or urgent executive requests take precedence, while defaulting to P3 when none of these conditions apply. The structure ensures all six facts (a–f) are uniquely accounted for across the conditions.

## MX06-006



The skill is: **If the customer's business is affected (b) and a workaround is available (c is false), the priority is P1. If the sender explicitly asks for urgent action (f) or a deadline is stated (d), the priority is P0. Otherwise, the priority is P3.**  

**Testable Condition:**  
If (b is true and c is false) → P1.  
If (f is true or d is true) → P0.  
Else → P3.  

This skill prioritizes urgency based on customer impact (b) and workaround availability (c), with explicit urgency (f) or deadlines (d) overriding lower-priority scenarios. The first email meets the P1 condition (b true, c false), while the second email (c true, f false, d false) would default to P3 unless other conditions apply.

## MX06-007



The skill is: **If the email contains a deadline (d) and either the sender is an executive (e) or the email explicitly requests urgent action (f), then the priority is P2. Otherwise, if none of the service failure (a), customer's business affected (b), or no workaround (c) are true, the priority is P3.**

**Testable Condition:**  
If (d is true) AND (e is true OR f is true), then the priority is **P2**.  
Otherwise, if (a is false AND b is false AND c is false), then the priority is **P3**.  

This rule captures the pattern observed in the example: a deadline combined with urgency (from either an executive sender or explicit urgency) elevates the priority to P2, while the absence of service failure, business impact, or workaround issues defaults to P3.

## MX06-008



The priority is determined by the first true condition among the six facts (a-f) in order. The email explicitly states "This is urgent. Please act immediately and reply as soon as possible," which satisfies **f** (sender asks for urgent action). However, the three conditions checked first are **a** (service failure: false), **b** (customer affected: false), **c** (no workaround: true). Since **c** is true, it would override **f**. But the example's correct label is **P3**, suggesting that **f** (urgent request) is the determining factor when **c** is not the first condition. This implies that **c** (no workaround) is prioritized over **f** (urgent request) in the hierarchy. Thus, the skill is: **If the email reports a service failure (a) or the customer's business is affected (b), prioritize P0. If no workaround is available (c), prioritize P0. If the sender explicitly asks for urgent action (f) and none of the above apply, prioritize P3.** 

**Testable condition**: If the email states a deadline (d) or the sender is an executive (e), prioritize P0. If no workaround is available (c), prioritize P0. If the sender explicitly asks for urgent action (f) and none of the above apply, prioritize P3.
