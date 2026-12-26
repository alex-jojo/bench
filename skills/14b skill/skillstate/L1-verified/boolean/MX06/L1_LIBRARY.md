# L1 Skill Library

## MX06-001



**Reusable Skill:**  
If an email contains a service failure (a), business impact (b), and a workaround exists (¬c), **but** includes a deadline (d) and is from an executive (e), the priority should be **P1**, not P0. This overrides the urgency of a service failure when a workaround exists, even with an executive's urgent request (f).  

**Testable Condition:**  
When (a AND b AND ¬c) is true, and (d AND e) is also true, the priority is **P1**, not P0. This excludes the submitted label **P0** in such cases.  

**Counterexample Check:**  
- If (a AND b AND ¬c) is true **and** (d OR e) is false, the priority defaults to P3.  
- If (a AND b AND ¬c) is true **and** (f) is explicitly requested, the priority would still be P1 (not P0) unless the first condition (a AND b AND c) is true.

## MX06-002



**Revised Skill:**  
If the email states a deadline **and** the sender explicitly requests urgent action (f=1), the priority is **P0**. If the email states a deadline **and** the customer's business is affected (b=1), the priority is **P1**. If the email states a deadline **without** business impact (b=0) **and** no urgent request (f=0), the priority is **P1**. If none of these conditions are met, the default applies (P2 or P3).  

**Target Label:** P1  
**Condition on Public Facts:**  
- (d=1 AND f=1) → P0  
- (d=1 AND b=1) → P1  
- (d=1 AND b=0 AND f=0) → P1  
- Default → P2/P3  

**Predicted Correctness:**  
- **Uncertain** due to conflicting evidence:  
  - Cases with d=1, b=1, and f=1 were incorrectly labeled P0 (contradicting the rule).  
  - Cases with d=1, b=0, and f=1 were correctly labeled P0 (but the rule assigns P1).  
  - The role of c=1 (workaround availability) in overriding d=1 or b=1 remains untested.  

**Remaining Uncertainty:**  
- Whether f=1 alone (regardless of d=1 or b=1) is sufficient for P0.  
- The influence of c=1 (workaround availability) on priority when d=1 or b=1.  
- Whether the sender's role (e=1) should override other factors when d=1 and f=1.

## MX06-003



**Revised Skill:**  
When determining email priority, apply the following ordered conditions:  

1. **P0** if **a** (service failure) is true **and** (**e** or **f** is true).  
2. **P1** if **a** is true **and** **c** (no workaround) is true.  
3. **P2** if **b** (business affected) or **d** (deadline stated) is true **only if** conditions 1 and 2 are false.  
4. **P3** by default if none of the above apply.  

**Target Label:** Determined by the first true condition above.  

**Predicted Correctness:**  
- **P0** is correct only when **a** is true **and** (**e** or **f** is true).  
- **P1** is correct only when **a** is true **and** **c** is true.  
- **P2** is correct only when **b** or **d** is true **and** conditions 1/2 are false.  
- **P3** is correct otherwise.  

**Feedback Alignment:**  
- **P0** is incorrectly assigned when **a** is false but **e/f** is true (e.g., cross_feedback examples where service failure is not reported).  
- **P1** is incorrectly assigned when **a** is true but **c** is false (e.g., in_bucket emails where **a** and **f** are true but **P2** was submitted instead of **P0**).  
- **P2** is incorrectly assigned when **b** or **d** is true **but** higher conditions (e.g., **a** and **e/f** or **a** and **c**) are also true (e.g., in_bucket emails where **a** and **f** are true but **P2** was submitted instead of **P0**).  

**Uncertainty:**  
- The threshold for **b** (customer impact) versus **d** (deadline) in **P2** remains unspecified.  
- Cases where **e/f** is true but **a** is false (e.g., cross_feedback examples) may incorrectly trigger **P0** if the model fails to validate **a** first.  
- No counterexamples exist for **P0** being assigned without **a**, but stricter checks are needed to enforce **a** as a prerequisite for **P0**.

## MX06-004



**Skill:**  
If an email contains both a deadline (d) and an explicit request for urgent/immediate action (f), the priority is **P1**. If the sender is an executive (e), the priority is **P2**. Otherwise, the default is **P3**.  

**Testable Condition:**  
- **(d AND f)** → **P1** (deadline + urgent request).  
- **e** → **P2** (executive sender).  
- Default to **P3** if neither applies.  

**Examples:**  
- In the first email, **d** and **f** are true, so **P1** is correct (submitted **P3** was incorrect).  
- In the third email, **e** is true but **f** is false, so **P2** is correct (submitted **P3** was incorrect).  
- If **e** is false and **d/f** are false, **P3** is correct.  

This rule prioritizes urgency (d + f) over sender role (e) and defaults to P3 otherwise.

## MX06-005



**Skill:**  
Assign **P0** if the email meets **any** of these conditions:  
1. **Service failure** (a) **and** **business impact** (b) are both true.  
2. **No workaround** (c) **and** a **deadline** (d) are both true.  
3. The **sender is an executive** (e) **or** explicitly requests **urgent action** (f).  

Otherwise, assign **P3**.  

**Testable Condition:**  
If **(a ∧ b) ∨ (c ∧ d) ∨ (e ∨ f)** is true, then the label **P0** is correct. Rejection applies only if the label is not **P0** when this condition holds.  

This rule aligns with the provided examples, where all four emails triggered **P0** via **e**, **f**, or **c ∧ d**.

## MX06-006



**Skill:**  
If the customer's business is affected (b) **and** either no workaround is available (c) **or** the sender explicitly requests urgent action (f), then the priority is **P1**.  

**Testable Condition:**  
When **b** is true **and** (**c** OR **f**) is true, the submitted label **P1** is correct. This rule applies to cases where the customer's work is blocked, with either no workaround or an explicit urgent request, but without a service failure, deadline, or executive sender.  

**Rejection Note:**  
This rule excludes labels **P0**, **P2**, and **P3** in such scenarios, as the urgency is moderate (P1) due to the combination of business impact and either no workaround or an urgent request.

## MX06-007



**Revised Skill:**  
If the email reports a service failure, the customer's business is affected, and no workaround is available (a AND b AND c), set priority to **P0**. Otherwise, if there is a deadline and the sender explicitly requests urgent action (d AND f), set priority to **P2**. If none of these apply, default to **P3**.  

**Target Label:** P2 (for in_bucket records)  
**Condition on Public Facts:**  
- a AND b AND c → P0  
- d AND f → P2  
- Else → P3  

**Predicted Correctness:**  
- **P2** is correct when d and f are both true, overriding all other conditions (including sender being an executive).  
- **P3** is correct when none of the above conditions apply, even if the sender is an executive (e).  

**Counterexample Check:**  
- **Valid Case:** Emails with d and f (deadline + urgent request) are labeled **P2**, regardless of e (executive status).  
- **Invalid Case:** If an email has e (executive) but no d/f, and is labeled **P1**, it contradicts the rule (correct should be **P3**).  

**Unresolved Alternatives:**  
- Cases where **only d** (deadline) is true without **f** (urgent request) default to **P3** unless other conditions apply.  
- The rule does not address **e** (executive status) as a standalone condition, as counterexamples show **P3** is correct when e is true but other conditions are false.  

**Key Adjustment:**  
The original rule’s third condition (e → P1) was invalid. The revised rule removes it, defaulting to **P3** unless **a+b+c** or **d+f** are explicitly true. This aligns with counterexamples where e alone does not justify **P1**.

## MX06-008



**Reusable Skill:**  
If the email contains both a service failure (a) and business impact (b), prioritize as **P0**. If it includes no workaround (c) and a deadline (d), prioritize as **P1**. If the sender is an executive (e) and explicitly requests urgent action (f), prioritize as **P2**. Otherwise, default to **P3**.  

**Testable Condition:**  
When an email has **f (urgent request)** but **not e (executive)** and **not a or b (no service failure/business impact)**, the correct label is **P3**. This aligns with the example where the sender explicitly requested urgency but was not an executive, and neither service failure nor business impact was present.
