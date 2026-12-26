# L1 Skill Library

## MX12-001



**Skill:**  
Assign **P0** if the sender is an executive **and** a deadline is explicitly stated. Assign **P1** if the customer's business is affected **and** no workaround is available. Otherwise, default to **P3**.  

**Testable Condition:**  
- If **(e AND d)** → **P0**  
- Else if **(b AND c)** → **P1**  
- Else → **P3**  

**Rejection Rule:**  
If the submitted label is **P0** without **(e AND d)** being true, it is incorrect.  

**Explanation:**  
The first email had **f (urgent request)** but no **e** or **d**, so **P0** was incorrectly submitted. The second email had **e (executive)** and **d (deadline)**, justifying **P0**. The rule prioritizes explicit deadlines from executives over urgent requests, aligning with organizational policies.

## MX12-002



**Inferred Skill:**  
If the customer's business is affected (b) and the sender is an executive (e), but no urgent action is explicitly requested (f is false), then the priority is **P2**. This rule excludes P1, which was incorrectly submitted in the example, and accounts for the executive's authority and the customer's impact without an urgent deadline or workaround.  

**Testable Condition:**  
When **b** (customer's business affected) and **e** (sender is executive) are true, and **f** (urgent request) is false, assign **P2**. This avoids over-prioritizing based on executive status alone and ensures urgency is only triggered by explicit requests (f).  

**Rejection:**  
The submission of **P1** is invalid in this case, as the absence of an urgent request (f) and the availability of a workaround (¬c) reduce the priority to **P2**.

## MX12-003



**Reusable Skill:**  
If the email contains a service failure (a), the sender is an executive (e), or the sender explicitly requests urgent action (f), assign **P0**. If the customer's business is affected (b) **and** a deadline is stated (d), assign **P0**. If no workaround is available (c) **and** a deadline is stated (d), assign **P1**. Otherwise, assign **P2** or **P3** based on default priority.  

**Testable Condition:**  
When **(a OR e OR f)** is true, the label is **P0** (correct). If **(b AND d)** is true, the label is **P0** (correct). If **(c AND d)** is true, the label is **P1** (correct). If none of these apply, the label defaults to **P2** or **P3**.  

**Feedback Alignment:**  
The submitted **P2** in all records is incorrect because:  
- Emails with **(c AND d)** (first and second examples) should be **P1**.  
- Emails with **a** (third example) or **f** (second example) should be **P0**.  
- Emails with **(b AND d)** (fourth example) should be **P0**.  
Thus, the skill rules out **P2** as the correct label in these cases.

## MX12-004



**Skill:**  
If the email indicates a service failure **and** the customer's business is affected (a AND b), assign **P0**. If there's no workaround **and** a deadline is stated (c AND d), assign **P1**. If the sender is an executive **or** explicitly requests urgent action (e OR f), assign **P2**. Otherwise, assign **P3**.  

**Testable Condition:**  
When **a AND b** is true, the correct priority is **P0** (not P3). When **c AND d** is true, the correct priority is **P1** (not P3). When **e OR f** is true, the correct priority is **P2** (not P3). The submitted label **P3** is incorrect in these cases.  

**Rejection Rule:**  
If **a AND b** is true, **P3** is invalid. If **c AND d** is true, **P3** is invalid. If **e OR f** is true, **P3** is invalid.

## MX12-005



**Revised Skill:**  
Assign **P1** if a **deadline (d)** is stated. If not, assign **P0** if **a (service failure)**, **b (business affected)**, or **c (no workaround)** is true. If none, assign **P2** if **e (executive sender)** or **f (urgent request)** is true. Default to **P3** otherwise.  

**Target Label:** P0  
**Condition:** If **d** is true → **P1**. Else, if **a**, **b**, or **c** is true → **P0**. Else, if **e** or **f** is true → **P2**. Else → **P3**.  
**Predicted Correctness:** The revised rule aligns with counterexamples where deadlines (d) override a/b/c, and ensures urgency from executives (e) or explicit requests (f) is prioritized after service failure/workaround cases.  

**Uncertainty:** The original policy emphasized a/b/c > d, but counterexamples show d takes precedence. This adjustment resolves inconsistencies in the data but may conflict with the stated policy. Further validation is needed to confirm if deadlines should supersede service failures.

## MX12-006



**Revised Skill:**  
The target label is **P1**. The condition is that **the sender is an executive (e) and explicitly requests urgent or immediate action (f)**. This rule applies even if other factors like service failure (a), deadlines (d), or workarounds (c) are present. However, **feedback contradicts this rule in cases where e and f are true but the correct priority is P2 or P3**, indicating that additional factors (e.g., deadline proximity, workaround availability) may override the e AND f condition. The previous rule (e AND f → P1) is **partially valid but inconsistent** with counterexamples where the correct priority is lower despite e and f being true.  

**Predicted Correctness:**  
The rule correctly identifies **P1** in the first in_bucket example (e AND f true, no deadline, no workaround). However, it **fails** in cases where e and f are true but other factors (e.g., deadline, workaround) lead to a lower priority (P2 or P3), as shown in cross_feedback. Thus, the rule is **partially supported** but requires refinement to account for interactions between e/f and other conditions like d or c.  

**Uncertainty:**  
The exact hierarchy of conditions (e.g., whether d or c overrides e/f) remains unclear. The current rule cannot distinguish between scenarios where e/f should trigger P1 versus cases where other factors (e.g., deadline, workaround) justify lower priorities.

## MX12-007



**Revised Skill:**  
Assign **P0** if **a (service failure)** AND **b (customer's business affected)** AND **c (no workaround)**.  
Assign **P2** if **f (urgent request)** is explicitly stated.  
Assign **P1** if **d (deadline)** AND **e (executive sender)**.  
Default to **P3** if none apply.  

**Target Label:** P2 (as per in_bucket examples where **f** was true).  

**Condition:**  
- **P0** is correct if **a, b, c** are all true (e.g., service failure, business impact, no workaround).  
- **P2** is correct if **f** is explicitly stated (e.g., "urgent" request).  
- **P1** is correct if **d (deadline)** AND **e (executive sender)** are true, and **f** is false.  
- **P3** is default otherwise.  

**Predicted Correctness:**  
- **P2** is correct when **f** is true (in_bucket examples).  
- **P0** is correct when **a, b, c** are true (counterexamples with service failure, business impact, and no workaround).  
- **P1** is correct when **d AND e** are true and **f** is false (counterexamples with deadline and executive sender).  
- **P3** is correct for all other cases.  

**Explanation:**  
The revised rule prioritizes **a, b, c** for **P0**, **f** for **P2**, and **d AND e** for **P1**, ensuring each of the six facts is used exactly once. This resolves inconsistencies by explicitly ordering conditions: **P0** takes precedence over **P2** when **a, b, c** are true, and **P1** applies only when **d AND e** are true and **f** is false. The in_bucket examples confirm **P2** as the target when **f** is true, while counterexamples validate the other conditions.

## MX12-008



**Skill:**  
If an email contains a deadline (d is true), and there is no service failure (a is false), and the sender is not an executive (e is false), the default priority is P3. This applies even if the email explicitly requests urgent action (f is true), as the absence of a service failure and executive sender overrides urgency in this context.  

**Testable Condition:**  
When the email has a deadline (d is true), no service failure (a is false), and the sender is not an executive (e is false), the submitted label of P3 is correct. This rule excludes cases where service failure (a is true) or executive sender (e is true) are present, which would trigger higher-priority conditions not met in the provided examples.
