# L1 Skill Library

## MX01-001



**Revised Skill:**  
Assign **P0** if **f (urgent action requested)** and **b (customer affected)** are both true. Assign **P0** if **a (service failure)**, **b (customer affected)**, **¬c (no workaround)**, and **f (urgent action requested)** are all true. Assign **P1** if **d (deadline)** and **b (customer affected)** are true. Default to **P3** otherwise.  

**Target Label:** P3  
**Condition on Public Facts:**  
- **P0**: If (f ∧ b)  
- **P0**: Else if (a ∧ b ∧ ¬c ∧ f)  
- **P1**: Else if (d ∧ b)  
- **P3**: Else  

**Predicted Correctness:**  
- Prioritizing **f ∧ b** ensures urgency and customer impact override all other conditions, resolving prior misclassifications where urgency was ignored.  
- The **a ∧ b ∧ ¬c ∧ f** condition retains cases of critical service failures with no workaround and explicit urgency.  
- **d ∧ b** triggers **P1** only when urgency is absent, avoiding over-prioritization of deadlines.  

**Uncertainty:**  
- Cases where **f** is true but **b** is false (e.g., urgency without customer impact) remain unobserved.  
- The interaction between **f** and **d** in the absence of **b** is untested.  

**Key Inconsistencies Identified:**  
- Previously, **f** alone (e.g., from executives) did not guarantee **P0** unless paired with **a ∧ b ∧ ¬c**. This revised rule ensures **f ∧ b** alone suffices for **P0**, aligning with urgency-driven priorities.  
- Counterexamples where **f** was present with **b** but misclassified as **P1** or **P3** are resolved by elevating **f ∧ b** to the top condition.  

**Recommendation for Refinement:**  
Validate the **f ∧ b** condition across edge cases (e.g., urgency without service failure, urgency with partial impact). Ensure deadlines (**d**) are only prioritized when **b** is true and **f** is absent.

## MX01-002



**Revised Skill:**  
The priority is determined by the presence of a deadline (d) or urgent request (f) and whether the customer's business is affected (b). If **(f OR d)** is true **and** **b** is true, assign **P0**. If **(f OR d)** is true **but** **b** is false, assign **P0** (contrary to the original rule, as feedback shows P1 was incorrect in such cases). If **(f OR d)** is false, use the default (P2 or P3), with **P2** prioritized if no other factors apply.  

**Target Label:** P0  
**Condition:**  
- **P0** if **(f OR d)** is true **and** **b** is true, or **(f OR d)** is true **and** **b** is false.  
- **P1** is excluded in all cases where **(f OR d)** is true (as feedback invalidates P1 in such scenarios).  
- **P2/P3** if **(f OR d)** is false.  

**Predicted Correctness:**  
- **P0** is correct when **(f OR d)** is true (regardless of **b**), as feedback confirms P1 was incorrect in these cases.  
- **P2/P3** are correct when **(f OR d)** is false.  

**Uncertainty:**  
- The revised rule assumes **(f OR d)** always triggers **P0**, but no explicit counterexamples for this rule exist in the provided data.  
- The role of the sender (e) or workaround availability (c) is not addressed in the conditions, as the six facts are already allocated.

## MX01-003



**Skill:**  
If an email indicates a service failure, business disruption, and no available workaround, prioritize as **P0**. If a deadline is mentioned or an urgent request from an executive is made, prioritize as **P1**. If the sender explicitly requests urgency or is an executive (but not all three of a, b, c), prioritize as **P2**. Otherwise, use **P3** as the default.  

**Testable Condition:**  
When **a (service failure)**, **b (business affected)**, and **c (no workaround)** are all true, label **P0**. If **d (deadline)** or **e (executive)** and **f (urgent request)** are true, label **P1**. If **e (executive)** or **f (urgent request)** is true (but not all three of a, b, c), label **P2**. Otherwise, label **P3**.  

**Feedback Rule:**  
Reject **P2** when **a, b, c** are all false (no service failure, business unaffected, workaround exists) and **d, e, f** are false (no deadline, non-executive, no urgent request). Correct label is **P3** in such cases.

## MX01-004



**Skill:**  
If the sender is an executive (e) or the email explicitly requests urgent/immediate action (f), prioritize as **P0**. Otherwise, if the customer's business is affected (b) and no workaround is available (c), prioritize as **P0**. If a deadline is stated (d) or the sender is an executive (e), prioritize as **P1**. Default to **P2** otherwise.  

**Testable Condition:**  
- If **e** (sender is executive) **OR** **f** (urgent action requested), assign **P0**.  
- Else, if **b** (business affected) **AND** **c** (no workaround), assign **P0**.  
- Else, if **d** (deadline) **OR** **e** (executive), assign **P1**.  
- Else, assign **P2**.  

**Rationale:**  
The examples show that **e** (executive) or **f** (urgent request) directly trigger **P0** (e.g., first and second emails). When **b** (business affected) and **c** (no workaround) are both true (third email), **P0** is also assigned. A deadline (**d**) with an executive (**e**) maps to **P1**. This aligns with the observed outcomes in the data.

## MX01-005



**Skill:**  
If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c), prioritize **P0**. Otherwise, if the sender is an executive (e) and explicitly requests urgent action (f), prioritize **P1**. Otherwise, if a deadline is stated (d), prioritize **P2**. Default to **P3** if none of the above apply.  

**Testable Condition:**  
- **P1** is assigned when the sender is an executive (e) and explicitly requests urgent action (f), regardless of other factors (e.g., deadlines or service failures).  
- **P0** is reserved for cases where a service failure (a), business impact (b), and lack of workaround (c) all occur.  
- **P2** applies only when a deadline (d) is stated but no higher-priority conditions are met.  

**Rejection Rule:**  
If an email includes a deadline (d) and an executive explicitly requests urgency (f), **P1** is correct, not **P2**. Conversely, if a, b, and c are all true, **P0** is correct, not **P1**.

## MX01-006



The reusable skill is: **If an email contains both a stated deadline (d) and no workaround is available (c), regardless of other factors, the priority is P2.**  

This rule aligns with the three examples, where all submissions correctly labeled as P2 shared the presence of **c (no workaround)** and **d (deadline)**. Even when the sender was an executive (e) or explicitly requested urgency (f), the priority remained P2, indicating that **c and d together override other factors** in this context. The absence of service failure (a) and business impact (b) further supports the lower urgency (P2) compared to higher priorities (P0/P1).

## MX01-007



**Revised Skill:**  
When an email includes a service failure (a), business impact (b), and no workaround (c), the priority is **P3** **unless** there is an explicit request for urgent action (f) **and** a deadline (d) **or** the sender is an executive (e). This means:  
- If **a, b, c** are present **and** either (f is false) **or** (d is false) **or** (e is false), then **P3** applies.  
- If **a, b, c** are present **and** (f is true **and** d is true **and** e is true), then higher priorities (P0/P1/P2) may apply, but this case is not explicitly tested here.  

**Target Label:** P3  
**Condition on Public Facts:**  
If (a AND b AND c) AND (f is false OR d is false OR e is false), then P3.  
**Predicted Correctness:**  
- The second in_bucket example (executive sender, f = true, d = false) meets the condition (d is false), so P3 is correct.  
- The first in_bucket example (non-executive, f = false, d = true) also meets the condition (f is false), so P3 is correct.  
- The original rule’s condition was overly restrictive by requiring (d is false AND e is false), but this revised rule aligns with the observed data.  

**Uncertainty:**  
The revised rule assumes that the absence of a deadline (d is false) or non-executive sender (e is false) justifies P3, even if f is true. However, the original rule’s exclusion of higher priorities when f is true (e.g., P0/P1) is not fully validated by the provided examples.
