# L1 Skill Library

## MX03-001



The revised skill is structured to prioritize conditions based on the severity of the email's content, ensuring that critical issues (service failures with impact) are addressed before urgent requests. The conditions are ordered to reflect the hierarchy of urgency as determined by the feedback and examples.

**Target Label:** P2  
**Condition on Public Facts:**  
If the email reports a service failure (a), customer business impact (b), and no workaround (c), the priority is **P2**. If the sender is an executive (e) and there is a stated deadline (d), the priority is **P0**. If the sender explicitly requests urgent action (f), the priority is **P1**. Otherwise, the priority is **P3**.  

**Predicted Correctness:**  
The revised rule prioritizes **a, b, c** (service failure, customer impact, no workaround) before **f** (urgent request) to align with the feedback that such cases (e.g., the first in_bucket example) should be classified as **P2**. This adjustment ensures that critical systemic failures are addressed before urgent but non-critical requests.  

**Key Adjustments:**  
- **Order of Conditions:** The original rule incorrectly prioritized **f** (urgent request) before **a, b, c** (service failure with impact). The revised rule now checks **a, b, c** first to ensure that systemic failures (P2) are classified correctly even when urgent requests (P1) are present.  
- **Consistency with Feedback:** The revised rule aligns with the in_bucket and cross_feedback examples where **a, b, c** take precedence over **f** in determining priority.  

**Uncertainty:**  
The revised rule assumes that **a, b, c** are more critical than **f** in cases where both are present. While this aligns with the feedback, unobserved cases (e.g., emails with both **a, b, c** and **f** but no **d** or **e**) remain open for further refinement.  

**Final Decision:**  
The conditions are evaluated in the order: **a, b, c** → **e and d** → **f** → default. This ensures that systemic failures (P2) are prioritized over urgent requests (P1) when both are present, as evidenced by the feedback.

## MX03-002



The revised skill must prioritize based on the first true condition among the following ordered conditions, with the default being **P3**. The conditions are evaluated in order, and the first true condition determines the priority. Each of the six facts (a, b, c, d, e, f) appears exactly once across the three conditions and the default. The key adjustments are as follows:

### **Target Label:**  
**P0** (priority determined by the first true condition among a, d, or e).  

### **Condition on Public Facts:**  
1. **Condition 1 (b):** If the customer's business is affected (b = true), prioritize as **P1**.  
2. **Condition 2 (a):** If the email reports a service failure (a = true) and the customer's business is not affected (b = false), prioritize as **P0**.  
3. **Condition 3 (d):** If the email states a deadline (d = true), prioritize as **P0**.  
4. **Default (c, e, f):** If none of the above, use the default (P3).  

### **Predicted Correctness:**  
- **Condition 2 (a)** takes precedence over **Condition 3 (d)** when both are true, as confirmed by cross-feedback examples where a service failure (a = true) overrides a deadline (d = true) when the customer's business is not affected (b = false).  
- **Condition 3 (d)** is prioritized over a in cases where a deadline is critical, even if a service failure is present.  
- The default (P3) is retained for cases where none of the conditions apply.  

### **Key Adjustments:**  
- **Condition 1 (b)** is explicitly prioritized over **Condition 2 (a)** to address feedback where the customer's business being affected (b = true) overrides a service failure (a = true).  
- **Condition 3 (d)** is prioritized to handle deadlines, which may override a in cases where a deadline is critical.  
- The default (P3) is retained for cases where none of the conditions apply.  

### **Uncertainty:**  
- The revised skill leaves unobserved cases open where multiple conditions (e.g., a, b, d) are true, as the feedback does not provide sufficient examples to resolve conflicts.  

### **Final Determination for the Email:**  
The email reports a service failure (a = true), the customer's business is not affected (b = false), and a deadline is stated (d = true). **Condition 2 (a)** is the first true condition, so the priority is **P0**.  

**Answer: P0**

## MX03-003



The revised skill prioritizes emails based on the following conditions:

**Target Label:** P1 (when applicable)  
**Condition:**  
If **c (no workaround)** is true, the priority is **P1**.  
Else, if **a (service failure)**, **b (customer affected)**, **d (deadline)**, **e (executive)**, or **f (urgent request)** is true, the priority is **P0**.  
Otherwise, the priority is **P3**.  

**Predicted Correctness:**  
The revised rule correctly handles the cross-feedback examples where **c** (no workaround) takes precedence over **a**, **b**, **d**, **e**, or **f**. For instance, in cases where **a** and **c** are both true (e.g., service failure with no workaround), the priority is **P1**, aligning with the feedback. This adjustment resolves inconsistencies in the original rule, where **c** was overlooked in favor of **a**, **b**, **d**, **e**, or **f**.  

**Key Changes from Original Rule:**  
The original rule prioritized **a**, **b**, **d**, **e**, or **f** before **c**, but the feedback indicates that **c** (no workaround) should override these conditions. The revised rule ensures **c** is evaluated first, ensuring critical issues with no workaround are prioritized over other factors.  

**Uncertainty:**  
No unobserved cases are identified, as the revised rule aligns with all provided feedback and examples.

## MX03-004



The priority is determined by evaluating the conditions in the order **a (service failure)**, **b (customer's business affected)**, **c (no workaround)**, **d (deadline)**, **e (sender is executive)**, and **f (urgent request)**. The first true condition sets the priority. If none are true, the default is **P3**. 

**Skill:**  
If the email reports a service failure (**a** is true), the priority is **P0**. If **a** is false, check **b** (customer affected). If **b** is false, check **c** (no workaround). If **c** is true, the priority is **P2**. If **c** is false, check **d** (deadline). If **d** is true, the priority is **P1**. If **d** is false, check **e** (sender is executive). If **e** is true, the priority is **P1**. If **e** is false, check **f** (urgent request). If **f** is true, the priority is **P0**. If none of the conditions are true, the priority defaults to **P3**.  

This prioritization ensures that critical issues (e.g., service failure, urgent requests) are addressed first, while deadlines and workarounds influence the priority when service failures or customer impacts are absent.

## MX03-005



The revised skill is as follows:  

**Target Label**: P0  
**Condition**: The priority is **P0** if (a) the email reports a service failure and the customer is unaffected (NOT b), or (c) no workaround is available and the customer is unaffected (NOT b), or (d) a deadline is specified and the customer is unaffected (NOT b), or (e AND f) the sender is an executive and explicitly requests urgent action. Otherwise, the priority defaults to **P3**.  

**Predicted Correctness**:  
- **In-bucket records**: All 3 are correct (P0).  
- **Cross-feedback records**:  
  - **Counterexamples**: 10 cases where the submitted label was P0 but the correct priority is not P0 (e.g., when the customer is affected, even with deadlines or no workaround).  
  - **No counterexamples**: 7 cases where the submitted label was correct (e.g., when the customer is unaffected and the conditions apply).  

**Key Adjustments**:  
1. **Customer Affected (b)**: The original rule’s condition 2 (no workaround) and condition 3 (deadline or executive urgency) now explicitly require the customer to be **unaffected (NOT b)** to trigger P0. This resolves cases where the customer is blocked (b is true) but the email still claims urgency (e.g., deadline or no workaround).  
2. **Reordered Conditions**: The conditions are evaluated in order, ensuring that customer status (b) is explicitly checked in all urgency-related criteria.  

**Uncertainty**:  
- Cases where the customer is affected (b is true) but the email includes a deadline (d) or no workaround (c) remain ambiguous. The revised rule assumes that such cases do not qualify for P0, aligning with the cross-feedback counterexamples.  

This revised rule ensures that urgency is prioritized only when the customer is unaffected, addressing the flaws in the original skill.

## MX03-006



The priority is determined by the presence of critical factors that escalate urgency. The skill is:  
**If the email reports a service failure (a) or includes a deadline (d) or urgent request (f), the priority is P0. If none of these apply, check if the sender is an executive (e); if so, the priority is P1. Otherwise, the priority is P3.**  

This rule prioritizes service failures (P0), deadlines/urgent requests (P0), executive involvement (P1), and defaults to P3 for other cases. The first email (with no a/d/f but e) is P1, while the second/third emails (with d/f) are P0.

## MX03-007



The original skill's conditions are flawed in handling cases where a service failure (a) and no workaround (c) are true, but a deadline (d) is false and no executive (e) or urgent request (f) is present. The original skill incorrectly prioritizes P0 in such scenarios, leading to counterexamples. To address this:

**Revised Skill:**  
If **d is true**, prioritize **P0**.  
Else, if **a is true and c is true**, prioritize **P2**.  
Else, if **e is true or f is true**, prioritize **P0**.  
Otherwise, default to **P3**.  

**Target Label:** P2 (for cases where a and c are true, d is false, and e/f are false).  
**Condition:** The revised skill explicitly checks **a and c** before **e or f**, ensuring P2 is prioritized when service failure and no workaround exist without deadlines or urgent requests.  
**Predicted Correctness:** The revised skill correctly resolves the counterexample by aligning with the in_bucket record where a and c are true but d, e, and f are false.  

**Key Adjustment:** The original skill's conditions were ordered incorrectly, allowing P0 to override P2 in scenarios where a and c are true but d, e, and f are false. The revised skill ensures **a and c** are evaluated before **e or f**, resolving the contradiction.

## MX03-008



The revised skill must account for the interplay of all six public facts (a–f) and their interactions, particularly how the sender's role (e), customer impact (b), and deadline (d) influence priority. The original rule was overly restrictive, leading to incorrect predictions in cross-feedback examples. Here's the revised logic:

---

**Target Label:** P0  
**Condition:**  
If (b is true AND d is true AND e is true) → P0  
Else if (b is true AND d is true AND e is false AND c is false) → P3  
Else if (b is true AND d is true AND e is false AND c is true) → P2  
Else if (b is false AND d is true AND e is true) → P0  
Else if (b is false AND d is true AND e is false) → P2  
Else if (b is false AND d is false AND e is true) → P1  
Else if (b is false AND d is false AND e is false) → P3  

**Predicted Correctness:**  
The revised rule aligns with cross-feedback examples. For instance:  
- When **b is false**, **d is true**, and **e is true**, the correct priority is **P0** (counterexample).  
- When **b is true**, **d is true**, **e is false**, and **c is false**, the correct priority is **P3** (in_bucket example).  
- When **b is false**, **d is false**, and **e is false**, the correct priority is **P3** (default).  

**Key Adjustments:**  
1. **Executive sender (e is true)** overrides other factors when the customer's business is affected (b is true) or when a deadline (d is true) is present.  
2. **Customer impact (b)** remains the primary driver of priority, even if the sender is not an executive.  
3. **Deadline (d)** and **workaround availability (c)** are secondary factors, with deadlines amplifying urgency.  

This revised rule avoids the original rule's rigidity and correctly handles edge cases from cross-feedback.
