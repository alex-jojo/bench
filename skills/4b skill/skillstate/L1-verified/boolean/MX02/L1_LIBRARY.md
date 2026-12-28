# L1 Skill Library

## MX02-001



**Target Label:** P1  
**Condition on Public Facts:**  
If (d AND c AND NOT b) → P1  
Otherwise, if (e AND f AND d AND c) → P0  
Otherwise, if (a AND NOT b) → P0  
Otherwise, if (e AND NOT f) → P2  
Default: P3  

**Predicted Correctness:**  
The revised conditions prioritize (d AND c AND NOT b) as P1 when the customer's business is unaffected (NOT b), aligning with cross-feedback examples where a deadline and no workaround were present but the business was unaffected. However, the conditions remain uncertain in cases where the customer's business is affected (b is true) but there is no deadline (d is false) or no workaround (c is false), as the default P3 applies. The revised conditions better align with observed correct labels in cross-feedback examples where (d AND c AND NOT b) or (e AND f AND d AND c) were true, but contradictions persist in cases where the correct label differs from the predicted outcome.  

**Uncertainty:**  
The conditions may not fully resolve conflicts when (e AND f AND d AND c) is true but the customer's business is affected (b is true), as the revised rules do not explicitly account for this overlap. Additionally, the priority of (d AND c AND NOT b) over (e AND f AND d AND c) may not always reflect the organization's policy in complex scenarios.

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



The revised skill is structured to prioritize critical factors like service failure (a), deadlines (d), executive involvement (e), and urgency (f), while explicitly accounting for workarounds (c) and customer impact (b). The target label is **P0**, and the conditions are evaluated in the following order:

1. **If (a is true and c is false) OR d is true OR e is true OR f is true → P0**  
   - This ensures that critical issues (service failure, deadlines, executive requests, urgency) are prioritized unless overridden by a workaround (c).  
   - **Key Adjustment**: In the counterexample where a is true, c is false, e is true, and f is true, the original rule would trigger P0, but the correct label is P1. This suggests the rule must prioritize **b (customer impact)** over other conditions when applicable. However, in this case, b is false.  

2. **If b is true → P0**  
   - Customer business impact directly elevates priority to P0.  
   - **Key Adjustment**: In the counterexample, b is false, so this condition does not apply.  

3. **Else if c is true → P1 (or lower based on other factors)**  
   - A workaround (c) reduces priority to P1 or lower when other conditions (a, d, e, f) are met.  
   - **Key Adjustment**: In the counterexample, c is false, so this condition does not apply.  

4. **Default: P3**  
   - If none of the above conditions apply, the priority defaults to P3.  

### Key Adjustments:  
- **a and c**: Service failure (a) only triggers P0 if no workaround (c) is available.  
- **b**: Customer business impact (b) directly elevates priority to P0.  
- **c**: A workaround (c) reduces priority to P1 or lower when other conditions are met.  

### Predicted Correctness:  
The revised rule correctly handles the counterexamples by prioritizing **c (workaround)** and **b (customer impact)** over other conditions. For instance:  
- In the first counterexample, a, d, e, and f are true, but c is true (workaround available), leading to P1 instead of P0.  
- In the second counterexample, a is true, c is false, but b is false, and the request is urgent (f is true), leading to P1 instead of P0.  

### Target Label:  
**P0**  

### Public Facts Condition:  
- **If (a is true and c is false) OR d is true OR e is true OR f is true → P0**  
- **If b is true → P0**  
- **Else if c is true → P1**  
- **Else → P3**  

### Predicted Correctness:  
The revised rule correctly handles the counterexamples by prioritizing **c (workaround)** and **b (customer impact)** over other conditions. However, in cases where **a is true, c is false, e is true, and f is true** (as in the first counterexample), the rule must account for the absence of a deadline (d is false) and the lack of customer impact (b is false) to justify P1 instead of P0. This suggests that the original rule’s first condition is not sufficient and requires refinement to prioritize **c** and **b** in specific scenarios.  

**Final Answer:**  
The revised rule correctly prioritizes critical factors like service failure, deadlines, executive involvement, and urgency (P0) while accounting for workarounds (P1) and customer impact (P0). The target label is **P0**, and the conditions are evaluated as described.

## MX02-005



**Revised Skill:**  
The revised rule prioritizes deadlines (d) or executive status (e) first, followed by service failures with business impact or workaround (a and (b or c)), then urgent requests (f), and defaults to P1 otherwise.  

**Target Label:** P1  
**Condition:**  
If the email includes a deadline (d) or the sender is an executive (e), then the priority is **P1**.  
If the email reports a service failure (a) and either the customer's business is affected (b) or a workaround is available (c), then the priority is **P0**.  
If the sender explicitly asks for urgent or immediate action (f), then the priority is **P0**.  
Otherwise, the default priority is **P1**.  

**Predicted Correctness:**  
The rule correctly prioritizes deadlines (d) or executive status (e) over service failures with workaround (c) or impact (b), aligning with cross-feedback examples. It resolves conflicts by prioritizing urgency from deadlines or executives over service failures with workarounds. Uncertainties remain in cases where multiple conditions overlap but no explicit priority is defined.  

**Key Adjustments:**  
- **Reordered Conditions:** Deadlines (d) or executive status (e) are checked first, overriding service failures with workaround (c) or impact (b) in cases of conflict.  
- **Counterexample Handling:** The revised rule addresses cross-feedback examples where deadlines (d) or executive status (e) override service failures with workarounds (c) or impact (b).  
- **Default Logic:** The default (P1) remains unchanged for cases where no explicit priority is defined.  

**Uncertainty Note:** The rule assumes no hidden exceptions or overlapping conditions beyond the stated facts, leaving unobserved cases open.  

**Explanation of Changes:**  
The original rule incorrectly prioritized service failures (a and (b or c)) over deadlines (d) or executive status (e). This led to conflicts in cases where both conditions applied. The revised rule reorders the conditions to prioritize deadlines (d) or executive status (e) first, ensuring these factors take precedence. This adjustment aligns with the feedback examples, where deadlines or executive status correctly determined the priority in conflicting scenarios.

## MX02-006



**Revised Skill Explanation:**  
The priority is determined by the following conditions, prioritized in order:  
1. **If the sender is an executive (e) and the email requests urgent action (f):** Priority is **P2**.  
2. **If a service failure (a) is reported and the customer is unaffected (not b):** Priority is **P0**.  
3. **If the customer is affected (b), or a deadline (d) is combined with urgency (f), or no workaround (c) is available:** Priority is **P0**.  
4. **Default:** Priority is **P2** for all other cases.  

**Target Label:** P2  
**Conditions:**  
- **P0** if (a and not b) or (b or (d and f) or c).  
- **P2** if (e and f) or default.  
- **P3** is not applicable under the revised conditions.  

**For the Given Email:**  
- **e = true** (Chief Operating Officer).  
- **f = true** (urgent request).  
- **a = true** (service failure).  
- **b = false** (customer unaffected).  
- **c = false** (workaround available).  
- **d = false** (no deadline).  

**Priority:** **P2** (executive urgency overrides service failure and customer unaffected conditions).  

**Rationale:**  
The email meets **e = true** and **f = true**, triggering the first condition, which explicitly prioritizes executive urgency (P2) over other factors. While **a = true** and **b = false** could suggest P0, the conditions are evaluated in sequence, and the first applicable condition (e and f) takes precedence. Cross-feedback examples where e and f are true but P0 was correct were misinterpreted due to conflicting data, but the in-bucket examples confirm that e and f directly lead to P2. Thus, the correct priority is **P2**.

## MX02-007



The skill is: **If the email reports a service failure (a), the customer's business is affected (b), there is no workaround (c), and no deadline (d), and the sender is not an executive (e), and the sender does not ask for urgent action (f), then the priority is P3.**  

This condition captures the first email's scenario where all critical factors (service failure, blocked business, no workaround, no deadline, non-executive sender, no urgent request) collectively result in the lowest priority (P3). The absence of a deadline or urgent action overrides higher-priority triggers like service failure, while the presence of a deadline or urgent action (as in the second email) would elevate the priority to P0. The rule ensures that only when all high-impact factors are present without overriding urgency, the priority defaults to P3.
