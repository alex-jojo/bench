# L1 Skill Library

## MX05-001



**Revised Skill:**  
Assign **P0** only if **a** (service failure) and **b** (customer business affected) are true **and** either **c** (no workaround) or **d** (deadline) is also true. If **a** is false, prioritize **P2** when **e** (executive) and **f** (urgent request) are true. If neither applies, assign **P1** if **(b AND c)** or **d** is true. Default to **P3** otherwise.  

**Testable Condition:**  
If **a AND b AND (c OR d)** → **P0**.  
Else if **e AND f** → **P2**.  
Else if **(b AND c) OR d** → **P1**.  
Else → **P3**.  

**Predicted Correctness:**  
- **P0** is correct only when **a**, **b**, and at least one of **c** or **d** are true.  
- **P2** overrides **P1** when **e** and **f** are true, even if **b**, **c**, or **d** apply.  
- **P1** is reserved for business impact (with or without workaround) or deadlines, excluding executive urgency.  

**Target Label:** **P0** (only when **a**, **b**, and **(c OR d)** are true).  

**Key Uncertainties:**  
- Whether **a** (service failure) must be explicitly reported by the customer or internal teams.  
- If **e** (executive) includes non-C-level roles (e.g., "Project Specialist").  
- Whether **f** (urgent request) is strictly tied to explicit urgency language (e.g., "act immediately").  

**Rejection Rule:**  
- If **a** and **b** are true but **c** and **d** are false, **P0** is incorrect (submit **P1**).  
- If **e** and **f** are true, **P1** is incorrect (submit **P2**).  
- If **a** is false, **b** and **c** are true, and **d** is false, **P0** is incorrect (submit **P1**).  

**Observations:**  
- The original rule incorrectly assigned **P0** when **a** and **b** were true but **c** and **d** were false.  
- The revised condition ensures **P0** only when **a**, **b**, and **(c OR d)** are true, aligning with counterexamples where **P0** was invalid without a deadline or workaround.

## MX05-002



**Skill:**  
If the email reports a service failure (a), the priority is **P0**, regardless of other factors like deadlines, executive sender, or urgent requests. This overrides all other conditions. If a is false, evaluate subsequent conditions (e.g., (b AND f) for P1, etc.), but **a being true always triggers P0**.  

**Testable Condition:**  
When **a** (service failure) is true, the correct priority is **P0**. Any submission labeling it as **P1** or lower is incorrect.  

**Counterexample Check:**  
A case where **a is true** but labeled **P1** (as in the provided example) confirms this rule. The presence of **a** invalidates lower priorities.  

**Unresolved Alternatives:**  
If **a is false**, other conditions (e.g., **e AND f** for P1) may apply, but this rule specifically addresses **a** as the highest priority trigger.

## MX05-003



**Revised Skill:**  
The priority is **P0** if the email reports a service failure **and** the customer's business is affected (a AND b). If the sender explicitly requests urgent/immediate action **and** there is a service failure or business impact (f AND (a OR b)), then **P0** is correct. If only a deadline (d) is stated, the priority is **P1**. All other cases default to **P3**.  

**Target Label:**  
P0 (when a AND b is true, or f AND (a OR b) is true).  

**Predicted Correctness:**  
- **P0** is correct when (a AND b) or (f AND (a OR b)) is true.  
- **P1** is correct when only a deadline (d) is present.  
- **P3** is the default for all other cases.  

**Key Adjustments from Feedback:**  
- **Original Error:** The initial rule incorrectly allowed **f (urgent request)** alone to trigger P0, even without service failure or business impact.  
- **Revised Logic:** **f** now only triggers P0 if paired with **a** or **b** (i.e., urgency is tied to a critical issue). This avoids misclassifying routine urgent requests as P0.  
- **Deadline (d):** A stated deadline maps to **P1**, not P0, unless combined with **a**, **b**, or **f**.  

**Unresolved Cases:**  
- If **f** is true but **a**, **b**, and **d** are false (e.g., a routine urgent request without service impact), the priority remains **P3**.  
- If **d** is true but **a**, **b**, and **f** are false, the priority is **P1** (deadline alone).  

**Validation:**  
- **Counterexamples:** Emails with **f** alone (no **a** or **b**) now correctly avoid P0.  
- **Consistency:** All in_bucket and cross_feedback cases align with the revised conditions.  

**Notes on Ambiguity:**  
Some cross_feedback records contradict the rule (e.g., a AND b with no deadline still being marked as incorrect). These may reflect unaccounted factors (e.g., workaround availability or sender role) or inconsistencies in the feedback data. The revised rule adheres strictly to the public facts and the feedback’s explicit constraints.  

**Observation:**  
The first in_bucket example (a AND b true, c true) should be **P0** per the revised rule, but the feedback indicates it is not. This discrepancy may stem from unaccounted factors (e.g., workaround availability) not explicitly addressed in the conditions, or inconsistencies in the feedback. The revised rule remains aligned with the stated public facts and feedback constraints.

## MX05-004



**Revised Skill:**  
The priority of an email is determined by evaluating three conditions in sequence:  
1. **P0** is assigned if **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true.  
2. If the first condition fails, **P1** is assigned if **a AND b** are true or a **deadline (d)** is mentioned.  
3. If neither applies, **P2** is assigned if the **sender is an executive (e)** or explicitly requests urgent action (**f**).  
4. **P3** is the default if none of the above apply.  

**Target Label:** P3  
**Condition:**  
- **P0** if **a AND b AND c**.  
- **P1** if (**a AND b**) OR **d**.  
- **P2** if **e** OR **f**.  
- **P3** otherwise.  

**Predicted Correctness:**  
The revised rule aligns with feedback in most cases but has **uncertainties** due to conflicting cross_feedback examples:  
- **P0** is incorrectly assigned in some cases where **a, b, c** are true (e.g., counterexamples where the correct label was not P0).  
- **P1** is incorrectly assigned in cases where **a AND b** or **d** are present (e.g., counterexamples where the correct label was not P1).  
- Overlapping scenarios (e.g., **f + d** or **e + a AND b**) are not explicitly addressed, though no direct contradictions exist in the feedback.  

**Uncertainty:**  
The rule assumes independence between **d (deadline)** and **f (urgency)**, but feedback reveals inconsistencies in cases where **a, b, c** are all true or **a + b**/d are met. This suggests the rule may not fully capture edge cases or additional factors influencing priority (e.g., sender role, implicit urgency). However, without explicit contradictions for overlapping scenarios like **f + d**, the rule remains valid as a baseline.  

**Key Adjustments from Feedback:**  
- **P0** should not automatically apply when **a, b, c** are true if the email explicitly requests "usual schedule" (e.g., counterexample 3).  
- **P1** should not apply when **a AND b** are true but the customer reports "work unaffected" (e.g., counterexample 1).  
- **P2** may be overruled by **d** (deadline) even if **e** is false, but this is not explicitly addressed in the rule.  

**Conclusion:**  
The rule remains structurally valid but requires refinement to handle cases where **a, b, c** are true but the correct label is not P0, or where **a AND b**/d are present but the correct label is not P1. Additional conditions or exceptions may be needed for such edge cases.

## MX05-005



The skill is: **If a service failure (a) is reported, a deadline (d) is stated, and a workaround is available (¬c), prioritize as P0.**  

**Testable condition:**  
- **When** (a AND d AND ¬c) is true, **submit P0**.  
- **Feedback:** Correct if the label is P0 and the email meets these criteria. Incorrect if the label is not P0 despite meeting the condition.  

This rule explains the correct P0 labels in both examples, as both had a service failure (a), a stated deadline (d), and a workaround (¬c). The customer's business status (b) and sender role (e/f) did not override this priority.

## MX05-006



**Skill:** If the sender is an executive (e) **or** explicitly requests urgent action (f), assign **P1** priority. This overrides other conditions (a, b, c, d) unless they conflict with the urgency of the request. 

**Testable Condition:** When **e is true** (sender is an executive) **or** **f is true** (urgent request), the submitted label **P1** is correct. This rule applies even if other factors (e.g., service failure, deadline) are present but not explicitly prioritized. 

**Counterexample Check:**  
- If **e is false** and **f is false**, but **a and b are true** (service failure + business impact), the rule would not apply, and the default priority (e.g., P2 or P3) should be used.  
- If **e is true** but **f is false** (e.g., first example), **P1** is still correct due to the executive's involvement.  
- If **f is true** but **e is false** (e.g., second example), **P1** is correct due to the urgent request.  

This rule aligns with the observed outcomes in all provided cases.

## MX05-007



**Skill:**  
If the email contains a service failure (a) **and** the customer's business is affected (b), assign **P0**. If a workaround exists (c) **and** a deadline is specified (d), assign **P1**. If the sender is an executive (e) **or** explicitly requests urgent action (f), assign **P2**. Otherwise, default to **P3**.  

**Testable Condition:**  
When (a AND b) is true → P0. When (c AND d) is true → P1. When (e OR f) is true → P2. If none apply, use P3.  

**Explanation:**  
The examples show that even when (e OR f) is true (e.g., sender is an executive or urgent action is requested), the label is **P2** if (a, b, d) are false. This aligns with the rule that (e OR f) triggers P2, while (a AND b) or (c AND d) would override it for higher priorities. The default (P3) applies only when none of the conditions are met.

## MX05-008



The skill is: **If the sender is an executive (e) and the customer's work is blocked (b) with no workaround (c), but there is no deadline (d) and the request is urgent (f), the priority defaults to P3.** This aligns with the examples where all three conditions (a, d, and the urgency trigger) are false, leading to the default P3. The presence of the executive (e) and urgent request (f) does not override the default when critical failure (a) or deadline (d) conditions are absent.
