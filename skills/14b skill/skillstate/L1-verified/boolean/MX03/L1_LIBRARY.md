# L1 Skill Library

## MX03-001



**Skill:** Assign P0 only when a service failure (a), business impact (b), and no workaround (c) are all present **and** an explicit deadline (d) is stated. Otherwise, defer to P1 or P2 based on urgency (f) or deadlines (d).  

**Testable Condition:**  
If (a AND b AND c AND d) → P0.  
If (d OR e) AND f → P1.  
If b AND d → P2.  
Default: P3.  

**Explanation:**  
- In the first email, a, b, c, and f are present, but no deadline (d) is stated. The submitted P0 was incorrect, suggesting that a deadline (d) is required for P0.  
- The second email includes a, b, c, d, and f, but the submitted P0 was still incorrect. This implies that the presence of a deadline alone may not suffice without additional constraints (e.g., executive involvement or urgency).  
- The third email has d and e but lacks a service failure (a), so P3 is correct. The submitted P0 was wrong, confirming that executive status (e) and deadlines (d) without service failure (a) do not justify P0.  

**Rejection Rule:**  
- A submission of P0 is rejected if a, b, c, and d are not all explicitly present.

## MX03-002



**Inferred Skill:**  
If the sender explicitly requests urgent or immediate action (f) and a service failure is reported (a), the priority is **P0**, regardless of other factors like deadlines or workarounds.  

**Testable Condition:**  
When **a** (service failure) and **f** (urgent request) are both true, the correct priority is **P0**. This overrides other conditions like deadlines (**d**) or sender role (**e**).  

**Counterexample Check:**  
- If **f** is false but **a** and **d** are true, the priority might be **P1**.  
- If **f** is true but **a** is false, the priority would not be **P0**.  

This rule aligns with the observation where the email triggered **f** (urgent request) and **a** (service failure), warranting **P0**, but the incorrect submission was **P1**.

## MX03-003



**Revised Skill:**  
**Target Label:** P2  
**Condition:**  
- If the sender is an executive (e) **and** explicitly requests urgent action (f), the priority is **P0**.  
- **Else if** the customer's business is affected (b) **and** no workaround is available (c), the priority is **P2**.  
- **Else if** a deadline is stated (d), the priority is **P1**.  
- **Else**, default to **P3**.  

**Predicted Correctness:**  
The revised condition prioritizes (e AND f) > (b AND c) > d > default. However, in the in_bucket records, the model submitted P2 for cases where (e AND f) were true (e.g., COO requesting urgent action), which should have triggered P0. This indicates the model incorrectly applied lower-priority rules when higher-priority conditions were met. Additionally, the model failed to apply (b AND c) → P2 in cases where the customer’s work was blocked and no workaround existed, defaulting to P3 instead. The d → P1 rule may still be necessary in isolated cases (e.g., deadlines without higher-priority factors), but its inclusion remains ambiguous due to conflicting policy interpretations.  

**Uncertainty:**  
The revised skill assumes (e AND f) > (b AND c) > d > default, but the in_bucket and cross_feedback examples show inconsistencies in applying these conditions. For instance, (e AND f) was present in some P2 submissions, and (b AND c) was ignored in others. Without explicit policy clarification on how deadlines (d) interact with business impact (b AND c), the prioritization remains ambiguous. The model’s failure to enforce strict condition ordering (e.g., checking (e AND f) first) may explain the incorrect P2 submissions in cases where P0 was warranted.

## MX03-004



**Revised Skill:**  
Assign **P0** if (a is true AND (d is false OR c is false)) OR (e is true AND f is true). Assign **P1** if (d is true AND c is true). Default to **P3** otherwise.  

**Target Label:** P3 (as per in_bucket records)  
**Condition on Public Facts:**  
- **P0** is assigned if (a is true AND (d is false OR c is false)) OR (e is true AND f is true).  
- **P1** is assigned if (d is true AND c is true).  
- **P3** is the default otherwise.  

**Predicted Correctness:**  
The revised rule addresses counterexamples where service failures (a) with deadlines (d) and no workaround (c) were incorrectly assigned P0. By requiring **a** to be true **only when** (d and c are not both true), P1 takes precedence in such cases. This aligns with the feedback that deadlines and no workaround (d AND c) often override service failures (a) for P1. The original P0 condition was too broad, and this adjustment ensures urgency is prioritized correctly.  

**Uncertainty:**  
The rule assumes that (d AND c) always warrants P1, even if a is true. However, scenarios where a, b, d, and c are all true might still require further clarification. The revised rule excludes these edge cases from P0, but their correct labeling remains unobserved.

## MX03-005



**Revised Skill:**  
Assign **P0** **only** if the sender is an executive (**e**) **and** explicitly requests urgent/immediate action (**f**). This combination overrides all other factors (e.g., service status, deadlines, workarounds).  

- **Target Label:** P0  
- **Condition on Public Facts:**  
  - **e (executive sender)** is true **AND**  
  - **f (explicit urgent request)** is true  

**Predicted Correctness:**  
- **True** for cases where both **e** and **f** are true (as in the three in_bucket records).  
- **False** for cases where **e** is true but **f** is false (e.g., the cross_feedback counterexample where the executive requested routine action, leading to a correct P2 label).  
- **Uncertain** for cases where **f** is true but **e** is false (e.g., cross_feedback examples where urgency was requested but the sender was not an executive, requiring evaluation of other conditions like service failure, deadlines, or workarounds).  

**Uncertainty:**  
- Cases where **f** is true but **e** is false are not explicitly addressed by this rule. These require evaluating other conditions (e.g., service failure, deadlines, or workarounds) to determine the correct priority.  

**Key Insight:**  
The rule explicitly prioritizes **e AND f** for P0, but other conditions (a, b, c, d) only apply when **e** is false or **f** is false. The counterexample confirms that **e** alone (without **f**) does not justify P0.

## MX03-006



**Inferred Skill:**  
If an email contains a deadline (d) and an urgent request (f), or if the sender is an executive (e), assign **P1**. Otherwise, check for a service failure (a) and business impact (b) with or without a workaround (c) to determine higher priorities.  

**Testable Condition:**  
If **(d AND f)** OR **e** is true, label as **P1** (and mark as correct). If **a AND b AND c** is true, label as **P0**. If **a AND b AND d** is true, label as **P1**. If **e OR f** is true, label as **P2**. Default to **P3**.  

**Explanation:**  
The three emails in the bucket share **P1** as the correct label. Two emails trigger **d AND f** (deadline + urgent request), while the first email triggers **e** (executive sender). This suggests **P1** is assigned when either **d AND f** or **e** is true. Other conditions (e.g., **a AND b AND c** for **P0** or **a AND b AND d** for **P1**) are not met in these cases. The presence of **e** alone (first email) or **d AND f** (second/third emails) consistently leads to **P1**, aligning with the observed outcomes.

## MX03-007



**Skill:**  
If the email reports a service failure (a) **and** no workaround is available (c), the priority is **P2**, regardless of other factors like deadlines (d), business impact (b), or sender role (e/f). This holds even if the sender is an executive (e) but does not explicitly request urgency (f), or if the customer’s business is unaffected (b) and no deadline is stated (d).  

**Testable Condition:**  
When **a (service failure)** and **c (no workaround)** are both true, the submitted label should be **P2** and is **correct**. This rule applies even if other conditions (b, d, e, f) are present or absent, as long as they do not override the priority logic.  

**Counterexample Check:**  
- If **a** and **c** are true but **b** or **d** is also true (e.g., business impact or deadline), the rule still applies (as seen in the second example, where P2 was correct).  
- If **a** or **c** is false, the rule does not apply (e.g., if a workaround exists, priority would depend on other conditions).

## MX03-008



**Revised Skill:**  
The priority is **P3** if the email contains a deadline (d) and the sender is not an executive (¬e), **and** the customer's business is affected (b). This overrides other urgency signals. If d and ¬e are true but b is false (customer's work unaffected), the priority is not P3. The original rule failed to account for the customer's business status (b), leading to incorrect predictions in cases where b was false.  

**Target Label:** P3  
**Condition:** When **d** is true, **e** is false, and **b** is true, the submitted label **P3** is correct. Rejection applies if **d** is false, **e** is true, or **b** is false.  

**Predicted Correctness:**  
- The in_bucket records align with the revised condition (d, ¬e, and b true → P3).  
- Counterexamples in cross_feedback (e.g., d and ¬e but b false) show that the original rule was incomplete.  
- Uncertainty remains about whether other factors (e.g., f or c) interact with this condition in unobserved cases.  

**Key Adjustments:**  
- Added **b** (customer's business affected) as a required condition alongside **d** and **¬e**.  
- The original rule (ignoring **b**) was invalid for cases where **b** was false, even with **d** and **¬e**.  
- The revised rule now correctly excludes P3 when **b** is false, resolving the counterexamples.
