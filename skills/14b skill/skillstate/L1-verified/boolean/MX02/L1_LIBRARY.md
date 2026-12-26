# L1 Skill Library

## MX02-001



**Reusable Skill:**  
If the email contains a service failure (a), a deadline (d), and the sender is an executive (e), the priority is **P1**, not P0. Urgency (f) combined with an executive sender (e) sets the priority to **P2**. If none of the conditions (a, b, c, d, e, f) trigger higher priorities, the default is **P3**.  

**Testable Condition:**  
When **(d AND e)** is true (deadline + executive sender), the correct priority is **P1**, not P0. If **(f AND e)** is true (urgency + executive sender), the correct priority is **P2**. If **(a AND b AND c)** is true (service failure, business affected, no workaround), the correct priority is **P0**. Otherwise, the default **P3** applies.  

**Feedback Rule:**  
A submission of **P0** is incorrect if **(d AND e)** or **(f AND e)** is true, or if **(a AND b AND c)** is false.

## MX02-002



**Revised Skill:**  
Assign priority based on the following ordered conditions:  
1. **P0**: If the email reports a **service failure** **and** the customer’s business is affected (**a AND b**).  
2. **P1**: If the customer’s business is affected **and** no workaround is available (**b AND c**).  
3. **P2**: If the email states a deadline **with** the sender being an executive (**d AND e**) **or** the sender explicitly requests urgent action (**f**).  
Default to **P3** if none apply.  

**Target Label:** P1 (as submitted in all in_bucket records, though expected outcomes were false).  
**Predicted Correctness:** The revised rule aligns with counterexamples where P0 was incorrectly assigned (e.g., service failure without business impact) and P1/P2/P3 were misapplied. However, uncertainty remains for cases where **a** (service failure) and **b** (business affected) are both true but **c** (no workaround) is also true. In such cases, the rule assigns P0, but the original feedback suggests P1 might be correct. This ambiguity requires further validation.  

**Key Adjustments:**  
- **P0** now requires both **a** and **b** (service failure + business impact).  
- **P1** remains **b AND c** (business impact + no workaround).  
- **P2** remains **(d AND e) OR f** (deadline with executive or urgent request).  
- Default to **P3** for unclassified cases.  

**Uncertainty:** Whether **P0** should override **P1** when **a, b, and c** are all true (service failure + business impact + no workaround). The original feedback indicates conflicting outcomes, so this case remains unresolved.

## MX02-003



**Revised Skill:**  
When the sender explicitly requests urgent action (f) **and** no workaround is available (c), **and** higher-priority conditions (service failure, business impact, deadline, or executive sender) are **not** present, the priority should be **P1**. This overrides the default (P3) unless a higher condition (e.g., service failure, deadline) is explicitly true.  

**Target Label:** P1  
**Condition on Public Facts:**  
- (f AND c) is true **and**  
- (a OR b OR d OR e) is false  

**Predicted Correctness:**  
- **True** for the in_bucket record (f and c are true, a/b/d/e are false → P1 is correct).  
- **False** for cases where higher conditions (a, b, d, e) are true, as they override (f AND c).  

**Unresolved Uncertainty:**  
- The cross_feedback example where **a (service failure)** is true but the correct label is **P1** contradicts the rule. This suggests that **a (service failure)** may not always override (f AND c), requiring clarification on whether service failure should unilaterally take precedence or if other factors (e.g., no business impact) can mitigate its priority.  
- The original rule does not explicitly address scenarios where **a (service failure)** and **b (business impact)** are both true, which could lead to ambiguity in prioritization.  

**Key Adjustment:**  
The revised rule prioritizes (f AND c) **only when higher conditions are explicitly false**, aligning with the in_bucket case. However, inconsistencies in cross_feedback (e.g., a true with P1) suggest that the hierarchy of conditions (e.g., whether **a** should always override **f AND c**) requires further refinement.

## MX02-004



**Skill Inference:**  
If an email includes a deadline (d) and any of the following:  
1. A service failure (a) and customer impact (b),  
2. An executive sender (e), or  
3. No workaround (c) with an urgent request (f),  
then the priority is **P0**.  

**Testable Condition:**  
If an email contains a deadline (d) and at least one of (a AND b), (e), or (c AND f), then the submitted label P0 is correct. Rejection applies only if none of these conditions are met and the label is P0.  

**Rationale:**  
All three examples with correct P0 share a deadline (d) and either (a AND b), (e), or (c AND f). This aligns with the rule, while other scenarios (e.g., no deadline) default to lower priorities.

## MX02-005



**Skill:**  
When a service failure (a) is reported by an executive (e), the priority is P1, regardless of whether the customer's business is affected (b) or an urgent request (f) is explicitly made. This aligns with the examples where both emails from the COO (e) about a service failure (a) were labeled P1, even when other factors (b, f) varied.  

**Testable Condition:**  
If the email contains a service failure (a) and the sender is an executive (e), the submitted label should be P1, and this would be correct. Rejection applies only if the label is not P1 in such cases.

## MX02-006



**Skill:**  
If the email contains a service failure **and** business impact (a AND b), assign **P0**.  
If the email has a workaround **and** a deadline (c AND d), assign **P1**.  
If the sender is an executive **or** explicitly requests urgent action (e OR f), assign **P2**.  
Otherwise, assign **P3**.  

**Testable Condition:**  
A submitted label of **P2** is correct **if** the email satisfies (e OR f) **and** does not meet (a AND b) **or** (c AND d).  

**Rationale:**  
- The three conditions (a AND b → P0, c AND d → P1, e OR f → P2) are evaluated in order.  
- All six facts (a-f) are used exactly once across the conditions.  
- Counterexamples:  
  - If (a AND b) is true, P0 overrides e/f.  
  - If (c AND d) is true, P1 overrides e/f.  
  - Only when neither (a AND b) nor (c AND d) is true, and (e OR f) is true, P2 applies.

## MX02-007



**Revised Skill:**  
If the email reports a service failure (a), the customer's business is affected (b), no workaround is available (c), and a deadline is specified (d), the priority is **P0**. If the sender explicitly requests urgent action (f) without these higher-priority conditions, the priority is **P3**. Otherwise, use the default (P2 or P3 based on other factors).  

**Target Label:** P3  
**Condition on Public Facts:**  
- **P3** is assigned if **f is true** (urgent request) **and** **a, b, c, d are not all true** (no service failure, business impact, workaround, or deadline).  
- **P0** is assigned if **a, b, c, d are all true** (service failure, business impact, no workaround, deadline).  

**Predicted Correctness:**  
- **True** for P3 when **f is true** and **a, b, c, d are not all true**.  
- **False** for P3 when **a, b, c, d are all true** (higher priority P0 applies).  

**Uncertainties:**  
- The role of the sender (e) is not explicitly addressed in the revised rule, though it may influence urgency in some cases (e.g., executive requests).  
- The default priority (P2/P3) remains untested in this dataset.
