# L1 Skill Library

## MX09-001



The skill is: **If the customer's business is affected (b is true) and the sender explicitly asks for urgent action (f is true), the priority is P0 only if the sender's urgent request is the first true condition in the evaluation order. However, in this case, the customer's business being affected (b) is the first true condition, leading to a priority of P1, which contradicts the submitted P0 label. Thus, the correct priority is determined by the first true condition in the sequence, with b taking precedence over f.** 

**Testable Condition:**  
If the email reports a service failure (a) or the sender explicitly asks for urgent action (f), the priority is P0. If the customer's business is affected (b) and no other conditions apply, the priority is P1. If none of these conditions are true, the priority is P3.  

**Explanation:**  
The email includes both b (customer's work blocked) and f (urgent request), but the priority is determined by the first true condition in the evaluation order. Since b is checked before f, the priority is P1. The submitted P0 is incorrect, indicating that the customer's business impact (b) overrides the urgent request (f) in this context. This aligns with the policy that the customer's business being affected (b) is a higher priority than the sender's urgency (f) when both are true.

## MX09-002



The skill is: **If the customer's business is affected (b is true), but there is a workaround available (c is false), and no deadline is stated (d is false), and the sender is not an executive (e is false) and did not request urgent action (f is false), then the priority is P3.**  

This condition captures the scenario where the customer's business is blocked (b), but the issue is resolved with a workaround (c is false), no deadline is imposed (d is false), and the sender does not escalate urgency (e and f are false). The priority defaults to P3 because none of the higher-priority conditions (a, (b AND c) OR d, e OR f) are met. This aligns with the example where the submitted label P1 was incorrect, and the correct priority is P3.

## MX09-003



The priority of an email is determined by evaluating the following conditions in order:

1. **Deadline or Urgency**: If the email mentions a deadline (d) or the sender explicitly requests urgent/immediate action (f), the priority is **P0**.  
2. **Service Failure or Executive Request**: If the email reports a service failure (a) or the sender is an executive (e), the priority is **P0**.  
3. **Customer Impact and No Workaround**: If the customer's business is affected (b) and no workaround is available (c), the priority is **P1**.  
4. **Customer Impact Only**: If the customer's business is affected (b) but no workaround is available (c) is not true, the priority is **P2**.  
5. **Default**: If none of the above apply, the priority is **P3**.  

**Skill**:  
The priority is **P0** if the email includes a deadline (d), an executive sender (e), or explicit urgent action (f). If the email reports a service failure (a), the priority is also **P0**. If the customer's business is affected (b) and no workaround is available (c), the priority is **P1**. If the customer's business is affected (b) but no workaround is available (c) is false, the priority is **P2**. Otherwise, the priority is **P3**.  

This prioritization ensures critical deadlines, executive involvement, or service failures are addressed immediately (P0), while customer impact without a workaround (P1) or isolated business impact (P2) are handled next, with default priority (P3) for all other cases.

## MX09-004



The skill is: **If the sender is an executive (e) or the service failure is confirmed (a) with the customer unaffected (b is false), then the priority is P0. If a deadline (d) is explicitly stated, the priority is P3. Otherwise, the priority is P3.**

**Testable Condition:**  
If (e is true) OR (a is true AND b is false) → P0.  
If d is true → P3.  
Default: P3.  

**Explanation:**  
- **P0** applies when the sender is an executive (e) or when the service failure (a) is confirmed but the customer is unaffected (b is false).  
- **P3** applies when a deadline (d) is explicitly stated.  
- The default (P3) covers cases where none of the above conditions are met.  

This condition aligns with the three emails:  
1. **Email 1:** e is true → P0.  
2. **Email 2:** a is true and b is false → P0 (but correct is false, indicating a possible exception or additional rule).  
3. **Email 3:** e is true → P0.  

The rule prioritizes executive involvement or customer non-impact in service failures for P0, while deadlines trigger P3.

## MX09-005



The priority is determined by the first true condition in the ordered sequence of facts (a to f). The key insight is that **if the customer's business is affected (b is true)**, the priority is **P1**, as this is the first true condition in the sequence. This overrides other factors like deadlines (d), urgency (f), or executive status (e) when b is true. 

**Skill:**  
If the customer's business is affected (b is true), the priority is **P1**, regardless of other conditions. This is because the first true condition in the ordered sequence (a → b → c → d → e → f) directly maps to P1 when b is true. Even if other conditions (e.g., deadlines or executive status) are also true, the priority is determined by the earliest true condition in the hierarchy. 

**Testable Condition:**  
If **b (customer's business is affected)** is true, then the priority is **P1**. This applies even if other conditions (e.g., deadlines, executive sender) are also true, as the priority is determined by the first true condition in the sequence.

## MX09-006



The skill is: **If the email does not report a service failure (a is false), the customer's business is not affected (b is false), and no workaround is not available (c is false), and the email states a deadline (d), or the sender is an executive (e), or the sender explicitly asks for urgent action (f), then the priority is P2.**

**Testable Condition:**  
If **(a is false) AND (b is false) AND (c is false) AND (d OR e OR f is true)**, then the priority is **P2**.  

This rule captures the pattern where the third condition (deadline, executive, or urgent request) overrides lower-priority factors (service failure, customer impact, or no workaround) when the higher-priority conditions are absent. The example emails align with this logic, as all three emails meet the third condition without triggering the first two (a, b/c).

## MX09-007



The skill is: **If the email contains a service failure (a) and the customer's business is not affected (NOT b), and there is no workaround (c), and no deadline (NOT d), and the sender is an executive (e), and the sender explicitly requests urgent action (f), then the priority is P0. Otherwise, the priority defaults to P3.**  

However, based on the provided emails and their correct labels (P3), the conditions that would trigger higher priorities (e.g., f: urgent action) are not sufficient to override the default. This suggests that the three conditions in the policy may prioritize other factors (e.g., the absence of a deadline or customer impact) over urgent requests from executives. The skill emphasizes that the default priority (P3) is used unless specific combinations of facts (a, b, c, d, e, f) meet the criteria for higher priorities, which are not triggered in the given examples.  

**Testable Condition:**  
If the email satisfies **(a AND (NOT b) AND (NOT d) AND (NOT e) AND (NOT f))**, then the priority is P3. Otherwise, the priority is determined by the first true condition among the three defined in the policy. If none apply, the default is P3.
