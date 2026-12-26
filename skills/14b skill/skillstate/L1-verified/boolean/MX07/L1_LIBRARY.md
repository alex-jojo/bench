# L1 Skill Library

## MX07-001



**Revised Skill:**  
When the service is **not failing** (¬a), a **deadline** (d) is present, and the sender **explicitly requests urgent action** (f), the priority **must not be P1**. This overrides the default rule that d AND f → P1, as the absence of a service failure (¬a) reduces urgency even with deadlines and urgency requests.  

**Target Label:** P1  
**Condition:** If (¬a) AND d AND f are true, then the submitted label **P1 is incorrect**.  
**Predicted Correctness:** For cases where (¬a) AND d AND f are true, the correct label is **not P1** (e.g., P0 or P2). Other combinations (e.g., ¬a, f, ¬d) may require separate rules not covered here.  

**Observations:**  
- The original rule holds in the in_bucket records where (¬a) AND d AND f are true, and P1 is incorrect.  
- Counterexamples in cross_feedback (e.g., ¬a, ¬d, f → P0 correct) suggest the rule does not generalize to all cases where a is false.  
- The revised skill remains focused on the specific condition (¬a AND d AND f) and does not claim to address all scenarios involving a, d, or f.  

**Uncertainty:**  
The revised rule only applies to the exact condition (¬a AND d AND f). Cases where a is false but other combinations (e.g., ¬a AND f AND ¬d) are not addressed here, leaving their priority determination unresolved.

## MX07-002



**Revised Skill:**  
The target label is **P0, P1, or P2**, based on a strict priority hierarchy. The revised conditions are:  

1. **P0 (Most Urgent):**  
   - **d (deadline) AND f (urgent action)**.  
   - *Regardless of sender role (e), if both a deadline and urgent action are explicitly stated, assign P0.*  

2. **P1 (Next Priority):**  
   - **b (customer business affected) AND d (deadline) AND e (executive sender)**.  
   - *If the customer’s work is blocked, a deadline exists, and the sender is an executive, assign P1.*  

3. **P2 (Lower Priority):**  
   - **d (deadline) AND f (urgent action) AND NOT e (non-executive sender)**.  
   - *Only if P0 is not met (e.g., deadline and urgent action exist but sender is non-executive, and P1 is not triggered).*  

4. **Default to P3** if none of the above apply.  

**Predicted Correctness:**  
- **P0** is correctly assigned when **d and f** are explicitly stated (e.g., emails with deadlines and urgent requests, regardless of sender role).  
- **P1** is correctly assigned when **b, d, and e** are true (e.g., executive sender, customer impact, and deadline).  
- **P2** is correctly assigned only when **d, f, and ¬e** are true, and higher priorities (P0/P1) are not met.  

**Key Uncertainties:**  
- Whether **a (service failure)** should override other conditions (e.g., a failed service might justify P0 even without a deadline or urgent action).  
- Whether **b (customer affected)** should elevate P1 over P2 in non-executive cases (e.g., customer impact + deadline + non-executive sender).  

**Conclusion:**  
The revised rule prioritizes **deadlines and urgent action (d + f)** for P0, removing the previous requirement for an executive sender (e). This aligns with counterexamples where non-executives with deadlines and urgency were correctly labeled P0. P1 and P2 are now evaluated based on remaining conditions, ensuring urgency and executive context are appropriately weighted. The original rule’s exclusion of **a (service failure)** remains a potential gap, but its omission is consistent with the provided data.

## MX07-003



**Revised Skill Summary:**  
The priority is determined by the following conditions in order:  

1. **P0** if the email reports a service failure (a) **and** the customer's business is affected (b).  
2. **P1** if the customer's business is affected (b) **and** either no workaround is available (¬c) **or** no deadline is stated (¬d), **or** if the sender explicitly requests urgent action (f) **or** the sender is an executive (e).  
3. **P2** if a deadline is stated (d) **and** neither service failure (a) nor business impact (b) is present **and** no urgent request (¬f) **and** no executive sender (¬e).  
4. **Default to P3** for all other cases.  

**Target Label:** P3 (for the in_bucket records).  

**Condition on Public Facts:**  
- If **a (service failure)** and **b (business impact)** → **P0**.  
- If **b (business impact)** and (**¬c (no workaround)** or **¬d (no deadline)**) **or** **e (executive sender)** or **f (urgent request)** → **P1**.  
- If **d (deadline)** and (**¬a** and **¬b**) and (**¬e** and **¬f**) → **P2**.  
- All other cases → **P3**.  

**Predicted Correctness:**  
- The revised rule explicitly incorporates **e (executive sender)** and **f (urgent request)** into **P1**, resolving prior misclassifications in cross_feedback cases where these factors were present.  
- **Uncertainty:** The rule assumes that **e** and **f** are sufficient to elevate priority to **P1** even without **b** (business impact) or **d** (deadline). However, the original task's conditions did not clarify whether **e** or **f** should override **d** in all cases.  

**Key Observations:**  
- The in_bucket records (submitted as P3) meet **P2** (deadline with ¬a and ¬b), but the target label remains **P3**, indicating a data discrepancy or rule conflict.  
- Cross_feedback confirms that **e** and **f** now trigger **P1** when present, even without **b** or **d**, aligning with cases where urgency or executive involvement warranted higher priority.  

**Conclusion:** The revised rule now accounts for **e** and **f**, addressing prior omissions. It prioritizes service failure (a) and business impact (b) first, then urgency or executive involvement (e/f) for **P1**, and finally deadlines (d) for **P2**. This better aligns with cross_feedback examples but may require further refinement for edge cases involving overlapping conditions.

## MX07-004



**Reusable Skill:**  
If the sender explicitly requests urgent or immediate action (fact f is true), regardless of other conditions, assign the highest priority (P0).  

**Testable Condition:**  
When fact f ("The sender explicitly asks for urgent or immediate action") is true, the submitted label is P0 and is predicted to be correct.  

**Rationale:**  
All three observations in the provided records have fact f explicitly stated ("This is urgent. Please act immediately..."), leading to the correct P0 label. While other facts (e.g., deadlines, sender role, workaround availability) vary, the presence of f consistently triggers P0. This suggests that urgency requests from the sender override other factors in priority assignment. Counterexamples (e.g., a non-urgent request with a deadline) would reject this rule, but no such cases are present here.

## MX07-005



**Skill:**  
If the sender is an executive (e) **or** the email indicates the customer's business is affected (b), no workaround is available (c), and a deadline is stated (d), then the priority is **P1**.  

**Testable Condition:**  
When (e) OR (b AND c AND d) is true, the submitted label **P1** is correct.  

**Rationale:**  
- In the first and third examples, the sender is an executive (e), and no higher-priority conditions (a, b, c, d, f) are met, justifying **P1**.  
- In the second example, the combination of **b (business affected)**, **c (no workaround)**, and **d (deadline)** triggers **P1**, even without an executive sender.  
- This rule avoids over-prioritizing (e.g., not assuming **P0** unless a service failure is explicitly reported).

## MX07-006



**Revised Skill:**  
The priority is **P2** if **(e AND d AND (a OR b) AND c)** OR **(e AND d AND (a OR b) AND NOT c)** OR **(b AND c AND NOT e)**. This ensures P2 is assigned when:  
1. An executive (e) specifies a deadline (d), there's a service failure (a) or blocked work (b), and either a workaround exists (NOT c) or no workaround exists (c).  
2. Customer work is blocked (b) with no workaround (c) and the sender is not an executive (NOT e).  

**Target Label:** P2  
**Condition:**  
If **(e AND d AND (a OR b) AND (c OR NOT c))** (covering all combinations of c) OR **(b AND c AND NOT e)**, then **P2**.  

**Predicted Correctness:**  
This rule now includes the second in_bucket example (e, d, a, b, c) via the first condition. It avoids assigning P2 in cases where service is normal or a workaround exists (e.g., cross_feedback examples where P0/P1 is correct). However, the exact mapping of the default (P0–P3) for unobserved cases remains unclear.  

**Uncertainty:**  
- The revised rule may still over-assign P2 in edge cases (e.g., e, d, and b without a or c).  
- The default priority (P0–P3) is not explicitly defined, leaving ambiguity for unobserved scenarios.  

**Key Improvements:**  
- Covers the in_bucket example where **e, d, a, b, and c** coexist.  
- Avoids incorrect P2 assignments in cross_feedback examples where service is normal or a workaround exists.  

**Conclusion:**  
The revised rule addresses the critical gap in the original condition while maintaining alignment with observed examples. Further refinement may be needed for edge cases and default priority clarity.

## MX07-007



**Reusable Skill:**  
If the customer's business is **not** affected (b is false), the priority is **P3**, regardless of other factors like deadlines (d), sender role (e), or urgency requests (f).  

**Testable Condition:**  
When **b = false** (customer's business unaffected), the label **P3** is correct, even if other conditions (e.g., d = true, e = true, f = true) suggest higher urgency.  

**Rationale:**  
In both examples, **b = false** (customer work unaffected) despite **d = true** (deadline) and **e = true** (executive sender). The correct label was **P3**, indicating that **b = false** overrides other urgency signals. This aligns with the policy that unresolved business impact (b = false) reduces priority, even with deadlines or executive involvement.  

**Counterexample Check:**  
If **b = true** (business affected) and **d = true** (deadline), the priority would likely be **P0/P1** instead of **P3**, confirming **b = false** as the critical factor.
