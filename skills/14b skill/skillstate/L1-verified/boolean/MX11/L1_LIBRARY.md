# L1 Skill Library

## MX11-001



**Reusable Skill:**  
If an email contains a service failure (a), the customer's business is affected (b), and a deadline is stated (d), then it should be labeled **P0**. This combination of conditions (a, b, d) is the strongest indicator of urgency. If the sender is an executive (e) and explicitly requests urgent action (f) **but** the above conditions are not met, the priority should be **P1** or lower. The presence of a deadline (d) or explicit urgency (f) alone is insufficient without the service failure and customer impact (a and b).  

**Testable Condition:**  
If **a (service failure)**, **b (customer affected)**, and **d (deadline)** are all true, then the label **P0** is correct. If **e (executive)** and **f (urgent request)** are true **but** **a**, **b**, or **d** is false, the label should not be **P0**.

## MX11-002



**Skill:**  
When the sender is an executive (e), the priority is **P2**, regardless of other conditions. If the email reports a service failure (a) or explicitly requests urgent action (f), the priority is **P0**. Otherwise, if the customer's business is affected and a workaround exists (b AND c), the priority is **P1**. Default is **P3**.  

**Testable Condition:**  
If **a OR f** is true → **P0** (reject P1).  
Else if **e** is true → **P2** (reject P1).  
Else if **(b AND c) OR d** is true → **P1** (accept if correct).  
Else → **P3**.  

**Feedback Alignment:**  
In the first email, **e** is true (executive), so **P2** is correct (rejecting P1). In the second email, **a** is true (service failure), so **P0** is correct (rejecting P1). The submitted **P1** was incorrect in both cases due to misapplication of conditions.

## MX11-003



**Skill:**  
If the email contains a service failure (a), business impact (b), and no workaround (c), prioritize **P0**. If a deadline (d) is specified and either business is affected (b) or urgency is explicitly requested (f), prioritize **P1**. If urgency is requested (f) or business is affected (b) without a deadline, prioritize **P2**. Otherwise, default to **P3**.  

**Testable Condition:**  
When **a AND b AND c** are true, label **P0**. If **d AND (b OR f)** are true, label **P1**. If **(b OR f)** is true and **d** is false, label **P2**. Otherwise, label **P3**.  

**Feedback Context:**  
The submitted label **P2** was incorrect for cases where **a AND b AND c** (P0) or **d AND (b OR f)** (P1) applied, but **P2** was submitted instead. The rule ensures urgency or business impact without a deadline triggers **P2**, while deadlines with urgency/business impact trigger **P1**.

## MX11-004



**Reusable Skill:**  
If the customer's business is affected (b) **and** a workaround is available (¬c), prioritize **P1**. This overrides the default P3, even if a deadline (d) or an executive sender (e) is present.  

**Testable Condition:**  
When (b is true AND c is false), the correct priority is **P1**, not P3. This rule applies regardless of deadlines or executive sender status, as long as the first two conditions are met.  

**Rejection Logic:**  
A submission of **P3** is incorrect in this scenario because the presence of (b AND ¬c) triggers **P1**. The deadline (d) and executive sender (e) do not override this condition.

## MX11-005



**Revised Skill:**  
When an email contains both **no workaround available (c)** and a **deadline for completion (d)**, the priority is **P0**, **unless** the email also includes a **service failure (a)** and **business is affected (b)**, in which case the priority remains **P0**. However, the presence of **a deadline (d)** alone, without **a and b**, may not override other conditions.  

**Target Label:** P0  
**Condition:** If **c (no workaround)** AND **d (deadline)** are both true, then the submitted label **P0** is correct, **even if** the email includes **a (service failure)** and **b (business affected)**.  

**Predicted Correctness:**  
- **In-bucket records** (3 cases): All correctly labeled **P0** with **c AND d** present.  
- **Counterexample** (1 case): The email had **a, b, c, d, and f**, but the correct label was **P3**, contradicting the original rule. This suggests the rule may need refinement, but the current data does not clarify the exact override condition.  

**Uncertainty:**  
The counterexample indicates a potential conflict between **c AND d** (triggering P0) and **a AND b** (which might imply urgency). However, the task structure's priority logic (evaluating conditions in order) is unclear, and no explicit rule governs this overlap. The revised skill assumes **c AND d** remain the primary trigger for **P0**, but further data is needed to resolve contradictions.

## MX11-006



**Revised Skill:**  
If the email states a deadline (d is true) and either the sender is an executive (e is true) or the sender explicitly requests urgent action (f is true), the priority is **P0**. Otherwise, if the sender explicitly requests urgent action (f is true) and the customer's business is unaffected (b is false), the priority is **P1**. Otherwise, the default is **P3**.  

**Testable Condition:**  
If **d is true** and **(e is true OR f is true)**, the submitted label **P0** is correct. If **f is true** and **b is false**, the submitted label **P1** is correct. Rejection applies only if these conditions are not met.  

**Target Label:** P1  
**Predicted Correctness:** True (for the in_bucket example where d is false, f is true, and b is false).  

This revised skill incorporates the presence of a deadline (d) and the sender's role (e) as higher-priority factors, addressing the counterexamples where deadlines or executive requests warranted P0 despite earlier conditions.

## MX11-007



**Revised Skill:**  
**Target Label:** P2  
**Condition:**  
- **P0** is assigned **only** if **a, b, and c are all true** (service failure, business impact, no workaround) **and** a **deadline (d)** is stated **or** the sender is an executive (e) **and** a deadline is stated.  
- **P2** is assigned if the sender is an executive (e) **and** none of the above P0 conditions apply (e.g., no deadline or incomplete a/b/c).  
- **P3** is the default for all other cases (non-executive senders with no deadline, workarounds, or service failures).  

**Predicted Correctness:**  
- **P0** is correctly assigned when a, b, c are all true **and** a deadline exists (even if e is false).  
- **P2** aligns with cases where the sender is an executive (e) but no deadline or incomplete a/b/c conditions exist.  
- **P3** applies to non-executive senders without deadlines, workarounds, or service failures.  

**Uncertainties:**  
- The role of **f** (urgent request) is unclear when e is false and a deadline is not stated.  
- Cases where e is false, d is true, and a or b are true (but not c) may not trigger P0 without explicit rules.  
- The cross_feedback example with e true, d true, and a false (but correct P0) relies on unverified assumptions about b or c.  

**Key Adjustments:**  
- Removed the original rule that e AND d alone trigger P0 (e.g., in cross_feedback examples, this led to incorrect P0 assignments).  
- Confirmed that **a, b, c + d** (or e + d) are necessary for P0, not e alone.  
- Emphasized that **e alone** (without a deadline or a/b/c) defaults to P2.

## MX11-008



The reusable skill is: **When the sender explicitly requests urgent action (f is true) and the service is not failing (a is false), the label is P3.** This aligns with the examples where urgent requests (f) were made, but service status (a) was normal or a workaround existed, leading to the lowest priority (P3) despite the urgency. Counterexamples (e.g., service failure with urgent request) are not in the provided data, so this rule holds for the observed cases.
