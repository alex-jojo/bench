# L1 Skill Library

## MX10-001



The skill is to evaluate the email's content against three priority-assigning conditions in sequence:  
1. **If the email reports a service failure (a)**, assign **P0**.  
2. **If the customer's business is affected (b) and no workaround is available (c)**, assign **P0**.  
3. **If the sender is an executive (e), and a deadline (d) or workaround (c) is agreed, and the sender explicitly requests urgent action (f)**, assign **P0**.  

If none of these conditions are met, default to **P3**.  

**Key logic**:  
- **P0** is triggered by critical service issues, customer impact with no workaround, or executive-driven urgency.  
- **P3** applies when none of the high-priority triggers are present, such as when the service is normal, the customer is unaffected, and no deadline or urgent request is mentioned.  

**Counterexample**: In the provided email, the service is normal (a = false), the customer is unaffected (b = false), no workaround exists (c = true), but the sender is an executive (e = true) and explicitly requests a usual schedule (f = false). Since **(b AND c)** is false and **(d AND e AND f)** is false, the default **P3** applies.

## MX10-002



The skill is: **If the email reports a service failure (a) and there is no workaround available (c), the priority is P0. Otherwise, if the customer's business is affected (b), the priority is P1. If no workaround is available (c), the priority is P2. Otherwise, the priority is P3.**  

This rule prioritizes service failures (a) and no workarounds (c) as the highest urgency (P0 and P2), with customer impact (b) as mid-priority (P1). Deadlines (d) and urgent requests (f) are not explicitly considered in this rule due to conflicting evidence in the examples. The default (P3) applies when none of the conditions a, b, or c are met.

## MX10-003



The skill is: **If the email reports a service failure (a) and the customer's business is affected (b), or if there is a deadline (d) and urgent request (f), then the priority is P0. If no workaround is available (c), then the priority is P2. If the sender is an executive (e), then the priority is P3. Otherwise, the priority is P3.**

**Testable Condition:**  
If (a AND b) is true OR (d AND f) is true → P0.  
If c is true → P2.  
If e is true → P3.  
Else → P3.  

This rule leverages the six public facts (a-f) exactly once across the three conditions and the default. It prioritizes urgency (P0) for service failures with customer impact or deadlines with urgent requests, assigns P2 for no workaround, and defaults to P3 for executives or other cases.

## MX10-004



The testable condition is: **If the sender is an executive (e) and there is a stated deadline (d), and the customer's business is not affected (b is false), then the priority is P2.**  

This rule captures the first email's scenario (executive, deadline, customer unaffected) as P2, which aligns with the feedback that the submitted P3 was incorrect. It also applies to the third email (executive, deadline, urgent request) by prioritizing urgency (f) over the deadline and executive factors, but the rule explicitly excludes urgency in this condition. The rule ensures that when a deadline exists with an executive sender and no customer impact, the priority is P2, while other conditions (e.g., customer impact or urgency) override this.

## MX10-005



The priority is determined by evaluating the following ordered conditions:  

1. **If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c)** → **P0**.  
2. **If there is a stated deadline for completing the work (d)** → **P0**.  
3. **If the sender is an executive (e) or explicitly asks for urgent/immediate action (f)** → **P0**.  
4. **Default: P3**.  

**Key Insight**: The presence of a deadline (d) or a request for urgent action (f) overrides other factors, ensuring critical tasks with time-sensitive requirements are prioritized. The customer’s business being affected (b) and lack of workaround (c) further elevate urgency, but deadlines and explicit urgency are the primary triggers for P0.

## MX10-006



The reusable skill is: **If the email reports a service failure (a) and the customer's business is affected (b), and a workaround is available (c is false), then the priority is P1.**  

**Testable Condition:**  
If **a** (service failure) is true, **b** (customer's business is affected) is true, and **c** (no workaround) is false, then the priority is **P1**.  

This rule applies when a service failure is confirmed, the customer's operations are blocked, and a workaround exists, which reduces urgency compared to scenarios with no workaround (c true) or deadlines (d true). The absence of a deadline and no executive involvement (e/f false) further supports a lower priority than P0.

## MX10-007



The skill is: **If the customer's business is affected (b) and there is no workaround available (c), then the priority is P2.**  

**Testable Condition:**  
If the email reports that the customer's business is affected (b) and no workaround is available (c), then the priority is P2. This rule applies when both conditions are true, as seen in the first and third emails, where the correct label is P2. The presence of additional factors (e.g., deadlines or executive sender) does not override this priority when b and c are true.

## MX10-008



The priority is determined by the following testable condition: **If the email reports a service failure (a), the priority is P0. If the customer's business is affected (b) or no workaround is available (c), the priority is P1. If a deadline (d) is stated, the priority is P1. Otherwise, the priority is P3.** 

This structure ensures that critical issues (service failure) are prioritized highest (P0), followed by urgent customer impact or no workaround (P1), and deadlines (P1). If none of these conditions apply, the default priority is P3. The conditions are evaluated in order, and the first applicable condition determines the priority. This aligns with the observed priorities in the provided examples.
