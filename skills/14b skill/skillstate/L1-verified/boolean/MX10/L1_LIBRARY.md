# L1 Skill Library

## MX10-001



**Revised Skill:**  
If the email lacks a service failure (¬a), business impact (¬b), deadline (¬d), and explicit urgency request (¬f), **and** the sender is an executive (e), then **P0 is incorrect**. This overrides the default assumption that executive status alone justifies P0.  

**Target Label:** P0  
**Condition on Public Facts:** (¬a AND ¬b AND ¬d AND ¬f) AND e → P0 is **not** correct.  
**Predicted Correctness:** In the in_bucket case, the model correctly identified that P0 was incorrect (submitted P0, expected false). The cross_feedback counterexample involves urgency triggers (d and f), which fall outside this rule’s scope, leaving other cases unresolved.  

**Uncertainty:** The rule applies only when all urgency triggers are absent. Cases with any of a, b, d, or f may require separate evaluation, as shown in the cross_feedback example.

## MX10-002



**Revised Skill:**  
Assign **P0** when the email reports a service failure (a) and there is a deadline (d), **regardless of workaround availability (c)**. If **a** is true but **d** is false, and the sender explicitly requests urgent action (f), assign **P1** unless the sender is an executive (e), in which case assign **P0**. Otherwise, default to **P3**.  

**Target Label:** P0  
**Condition on Public Facts:**  
If **(a AND d)** is true, label **P0**.  
If **a** is true, **d** is false, and **f** is true, label **P1** (unless **e** is true, then **P0**).  
Otherwise, default to **P3**.  

**Predicted Correctness:**  
The revised condition addresses counterexamples where **a** and **d** are true even with a workaround (c = false), assigning **P0** as correct. It also resolves cases where **a** and **f** are true but **d** is false, prioritizing urgency (P1) unless **e** (executive) overrides to **P0**. The original rule's reliance on **c** for **P0** was invalidated by feedback, so **c** is no longer required.  

**Uncertainty:**  
The revised rule assumes that **a** and **d** alone justify **P0**, but this may not align with organizational policy if workarounds (c) are explicitly excluded. Further validation is needed to confirm if **a** and **d** are sufficient for **P0** without **c**.

## MX10-003



**Revised Skill:**  
Assign **P0** if the email reports a service failure (**a**). Otherwise, assign **P1** if there is a stated deadline (**d**) **and** the sender explicitly requests urgent action (**f**). If neither **a** nor **d/f** applies, assign **P2** if the sender is an executive (**e**) **and** explicitly requests urgent action (**f**). Otherwise, assign **P3**.  

**Target Label:**  
- **P0** if **a** is true.  
- **P1** if **d AND f** is true (and **a** is false).  
- **P2** if **e AND f** is true (and **a** and **d** are false).  
- **P3** otherwise.  

**Predicted Correctness:**  
- Resolves inconsistencies by prioritizing **a** (service failure) first.  
- Ensures **d AND f** (deadline + urgency) takes precedence over **e AND f** (executive + urgency) when **a** is false.  
- Correctly assigns **P1** in cases where **d/f** are true, even if **e** is also true.  
- Historical errors (e.g., assigning **P2** when **d/f** were true) are addressed.  

**Uncertainty:**  
- Cases where **a** is false, **d/f** is false, and **e/f** is true (e.g., executive urgency without deadline) are valid **P2**.  
- Unobserved combinations (e.g., **a** with **d/f** but no **e**) are handled by **P0**.  

**Final Rule:**  
`If a → P0; else if (d AND f) → P1; else if (e AND f) → P2; else P3`  

**Observed Outcomes:**  
- **P0** is correct when **a** is true (e.g., service failure).  
- **P1** is correct when **d AND f** are true (deadline + urgency) and **a** is false.  
- **P2** is correct when **e AND f** are true and **a/d** are false.  
- **P3** applies to all other cases.

## MX10-004



**Skill:**  
If the email contains **(a service failure AND customer business affected)** OR **(a deadline AND sender is an executive)** OR **explicit urgent request**, then the correct priority is **P0**, not P3.  

**Testable Condition:**  
When **(a ∧ b) ∨ (d ∧ e) ∨ f** is true, the submitted label **must be P0**. If the submitted label is **P3** in such cases, it is **incorrect**.  

**Counterexample Check:**  
- In all three records, **(a ∧ b)** or **(d ∧ e)** or **f** is true (e.g., deadline + executive in first/second emails, explicit urgency in third).  
- The incorrect **P3** submissions violate this rule, confirming the skill.  

**Unresolved Alternatives:**  
No other rules apply here, as all three records meet the **P0** criteria.

## MX10-005



**Skill:**  
When a service failure (a) is reported and either a deadline (d) is specified or an urgent request (f) is explicitly made, the priority is P0. This condition overrides other factors like the sender's role (e) or the presence of a workaround (c), as long as a and (d OR f) are true.  

**Testable Condition:**  
If **a** is true **AND** (**d** is true **OR** **f** is true), then the submitted label is **P0** and is **correct**.  

**Rejection Case:**  
If **a** is true but **d** and **f** are both false, the label **P0** is **incorrect**, and the priority should be determined by lower conditions (e.g., P1, P2, or P3).

## MX10-006



**Revised Skill:**  
If an email reports a service failure (a), the customer's business is affected (b), a workaround is available (c), and there is no deadline (¬d), urgent request (¬f), or executive sender (¬e), then the priority is **P1**.  

**Target Label:** P1  
**Condition:** (a AND b AND c) AND (¬d AND ¬f AND ¬e)  
**Predicted Correctness:** True  

**Explanation:**  
The in_bucket example aligns with the condition: service failure (a), business impact (b), workaround available (c), no deadline (¬d), no urgent request (¬f), and non-executive sender (¬e) → P1 is correct.  

The cross_feedback example does not contradict this rule because its premises (a, b) are false (service is normal, business unaffected), so the condition is not triggered. The counterexample likely involves other rules or unobserved factors not covered by this specific condition. The original rule remains valid for cases where (a, b, c) are true and (¬d, ¬f, ¬e) are true.

## MX10-007



**Revised Skill:**  
If the email reports a service failure (a) **and** the customer's business is affected (b), assign **P0**, regardless of other factors. Otherwise, if the customer's business is affected (b) **and** the sender is an executive (e), assign **P2**. If neither condition applies, use the default priority based on other factors like deadlines (d) or urgency (f).  

**Target Label:** P2  
**Condition:** When **b** (customer's business affected) **and** **e** (sender is executive) are both true, the correct label is **P2**. However, if **a** (service failure) is also true, the label should be **P0** instead.  

**Predicted Correctness:**  
- **P2** is correct when **b** and **e** are true, and **a** is false.  
- **P0** is correct when **a** and **b** are true (even if **e** is also true).  
- Other cases (e.g., **d** with **e** false) remain uncertain due to insufficient data.  

**Observations:**  
- The original rule (b AND e → P2) fails when **a** is also true, as seen in counterexamples where **a**, **b**, and **e** are all true, but **P0** is correct.  
- **a** (service failure) introduces a higher priority than **e** when **b** is true.  
- Cases where **e** is false but **d** is present (e.g., P0 or P3) lack a clear rule and require further refinement.

## MX10-008



**Revised Skill:**  
Assign **P3** if **a, b, c, and d are all false** (i.e., service is functioning normally, customer work is unaffected, a workaround exists, and no deadline is specified). Otherwise, evaluate the three priority conditions in order and assign the first applicable priority (P0, P1, or P2).  

**Target Label:** P3  
**Condition on Public Facts:**  
- **a (service failure)** = false  
- **b (customer affected)** = false  
- **c (no workaround)** = false  
- **d (deadline specified)** = false  

**Predicted Correctness:**  
- If **a, b, c, and d are all false**, the label **P3** is correct.  
- If **any of a, b, c, or d are true**, **P3 is excluded** (higher priority applies).  

**Key Adjustments:**  
- The revised rule focuses on **a, b, c, and d** as the core criteria for defaulting to P3, rather than requiring **all six facts (a–f)** to be false. This aligns with the in_bucket examples where **e (executive)** or **f (urgent)** were true but **a, b, c, d** were false, leading to **P3** being correct.  
- The cross_feedback counterexample (service failure + deadline + executive/urgent) would trigger a higher priority (e.g., P0 for **a**), resolving the mismatch.  
- **Uncertainty remains** about how **e and f** interact with the three priority conditions if **a, b, c, d** are false, but the examples suggest they do not override the default P3.
