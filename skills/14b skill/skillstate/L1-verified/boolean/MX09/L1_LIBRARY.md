# L1 Skill Library

## MX09-001



**Skill Identified:**  
When the sender explicitly requests urgent action (fact **f** is true), the priority should be **P2**, not **P0**, unless a higher-priority condition (e.g., service failure with no workaround, a deadline, or an executive sender) is also met.  

**Testable Condition:**  
If **f** is true and **a**, **b**, **c**, **d**, and **e** are false, the correct priority is **P2**, not **P0**.  

**Explanation:**  
In the provided example, the sender explicitly asked for urgent action (**f** = true), but the email did not confirm a service failure (**a** = false), no workaround (**c** = false), or a deadline (**d** = false). The sender was not an executive (**e** = false). Thus, the priority should be **P2** (based on condition 3: **e OR f**), not **P0**. The incorrect submission of **P0** violates the rule that **f** alone (without higher-priority conditions) maps to **P2**.  

**Counterexample Rejection:**  
If **f** is true and **a**, **b**, **c**, **d**, and **e** are false, **P0** is invalid. Only **P2** or **P3** (if all conditions fail) are valid.

## MX09-002



**Skill:** If the customer's business is affected (b is true) and a workaround is available (c is true), assign P1. Otherwise, if b is true and c is false, do not assign P1 (default to P3 unless higher conditions apply).  

**Testable Condition:** When **b is true** and **c is false**, the priority should not be **P1** (i.e., the label P1 is invalid here). This avoids incorrectly elevating urgency when a workaround exists, even if the customer is blocked.  

**Rationale:**  
- In the provided example, **b = true** (customer affected) and **c = false** (workaround exists). The submission of **P1** was incorrect, suggesting that the presence of a workaround (even if not used) reduces urgency.  
- The rule aligns with the policy: **P1** should only apply when **b is true** and **c is false** (no workaround), but in this case, **c is false** (workaround exists), so **P1** is invalid. The default **P3** applies unless a stricter condition (e.g., a deadline or executive request) is met.  

**Counterexample Check:**  
- If **c = false** (no workaround) and **b = true**, then **P1** is valid.  
- If **c = true** (workaround exists) and **b = true**, **P1** is invalid (default to P3 unless higher conditions apply).

## MX09-003



**Testable Condition:**  
If **a** (service failure) is true → **P0**.  
Else, if **(b AND c) OR d** (business affected with no workaround or a deadline) → **P1**.  
Else, if **e OR f** (executive sender or urgent request) → **P2**.  
Default to **P3** if none apply.  

**Skill Explanation:**  
Prioritize emails based on severity:  
1. **P0** for service failures (a).  
2. **P1** for business impact with no workaround (b AND c) or deadlines (d).  
3. **P2** for urgent requests (f) or executive senders (e).  
4. **P3** if none of the above apply.  

**Rejection Rule:**  
If an email meets **a**, **(b AND c) OR d**, or **e OR f**, but was labeled **P3**, reject the label.

## MX09-004



**Inferred Skill:**  
If the email contains a service failure (a), no workaround (c), a deadline (d), or is from an executive (e), then label as **P0**. This rule applies even if only one of these conditions is met, as all three examples with correct **P0** labels satisfy at least one of these facts.  

**Testable Condition:**  
If (a OR c OR d OR e) is true, then the submitted label **P0** is correct. Rejection of this rule would require an example where (a OR c OR d OR e) is true, but the label was not **P0**.  

**Rationale:**  
- **Example 1:** e (executive) is true → P0.  
- **Example 2:** a (service failure), c (no workaround), d (deadline) are true → P0.  
- **Example 3:** c (no workaround), e (executive) are true → P0.  
All correct **P0** submissions share at least one of these facts, while other combinations (e.g., only b or f) were not tested in these cases.

## MX09-005



**Revised Skill:**  
**Target Label:** P1  
**Condition on Public Facts:**  
- **P1** is assigned **if and only if** both **b (customer business affected)** and **d (deadline stated)** are true, **regardless of other factors**.  
- **P0** is assigned **if a (service failure)** is true, **even if b/d are also true**.  
- **P0** is assigned **if e (executive sender)** or **f (urgent request)** is true, **but only when b/d are false**.  
- **P3** is the default for all other cases.  

**Predicted Correctness:**  
- **P1** is correctly assigned when **b and d** are both true (as in the `in_bucket` examples).  
- **P0** is assigned when **a** is true (e.g., service failure), overriding other conditions.  
- **P0** is also assigned when **e/f** are true **and** **b/d** are false.  
- **P3** is the default for all other scenarios.  

**Uncertainties:**  
- **Edge Cases:** The rule does not explicitly address scenarios where **e/f** are true **and** **b/d** are also true. For example, if an executive (e) requests urgent action (f) **while** the customer’s business is affected (b) and a deadline exists (d), the rule would assign **P1** (since b/d are true). However, the feedback indicates that **a (service failure)** always takes priority over **b/d**, but it is unclear whether **e/f** should override **b/d** in such cases.  
- **P2 Ambiguity:** The rule does not define conditions for **P2**, but some cross-feedback examples suggest **P2** is valid in cases where **none of a, b, d, e, or f** are explicitly true (e.g., no service failure, no deadline, no urgent request, and no executive sender). This implies the rule may need a condition for **P2** when **c (no workaround)** is true **and** other factors are absent.  

**Conclusion:**  
The revised rule prioritizes **a > b/d > e/f > default (P3)**, aligning with feedback that **a (service failure)** is the highest priority. However, **P2** and edge cases involving **e/f + b/d** remain unaddressed and require further validation.

## MX09-006



**Skill:**  
If the email contains an urgent request (f is true) but the customer's business is unaffected (b is false) and a workaround is available (c is true), then the priority is P2. This is because the presence of an urgent request (f) does not override the lower priority determined by the absence of service failure (a is false), unaffected business (b is false), and availability of a workaround (c is true), which together map to P2 under the default condition hierarchy.  

**Testable Condition:**  
When f is true (urgent request), b is false (business unaffected), and c is true (workaround exists), the submitted label P2 is correct. This rule excludes cases where a (service failure) or b (business impact) is true, which would trigger higher priorities (P0 or P1).

## MX09-007



**Skill:**  
If the customer's business is **not** affected (¬b) and **no deadline** is stated (¬d), **even with a service failure (a)** and an **urgent request from an executive (e AND f)**, the priority remains **P3**.  

**Testable Condition:**  
When **b is false** and **d is false**, **regardless of a, c, e, or f**, the label **P3** is correct.  

**Rejection:**  
This rule excludes labels **P0, P1, P2** in cases where **b is false** and **d is false**, even if other urgent factors (a, e, f) are present.  

**Rationale:**  
Both examples had **a = true** (service failure), **e = true** (executive), and **f = true** in one case (urgent request). However, **b = false** (business unaffected) in the first case and **d = false** (no deadline) in both. Despite these urgent factors, the label **P3** was correct in both, indicating that **b and d** are critical for higher priorities.
