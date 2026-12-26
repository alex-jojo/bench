# L1 Skill Library

## MX08-001



**Inferred Skill:**  
If the email does not report a service failure (a is false), then **P0 is incorrect**, even if the sender explicitly requests urgent action (f is true) or a deadline is stated (d is true). The presence of a service failure (a) is necessary to trigger P0, regardless of other factors like urgency or deadlines.

**Testable Condition:**  
If **a is false**, then **P0 is not the correct priority**, even if **d** or **f** is true. This rule excludes P0 in all cases where **a is false**, aligning with the feedback that P0 was incorrectly submitted in the provided records.

## MX08-002



**Revised Skill:**  
If a service failure (a) is reported **and** the customer's business is affected (b) **or** an urgent action is explicitly requested (f), prioritize as **P0**. If a service failure (a) is reported **and** the customer's business is affected (b) **or** a deadline is set by an executive (d AND e), prioritize as **P1**. If a service failure (a) is reported **and** no workaround exists (c) **or** a deadline is set (d), prioritize as **P2**. Otherwise, default to **P3**.  

**Testable Condition:**  
- **P0**: If **a** is true and (**b** is true OR **f** is true).  
- **P1**: If **a** is true and (**b** is true OR (**d** AND **e** is true)).  
- **P2**: If **a** is true and (**c** is true OR **d** is true).  
- **P3**: Else.  

**Predicted Correctness:**  
- **P0** is correct when a service failure is confirmed, the customer is affected, or urgency is explicitly requested.  
- **P1** is correct when a service failure is confirmed, the customer is affected, or a deadline is set by an executive.  
- **P2** is correct when a service failure is confirmed, no workaround exists, or a deadline is set.  
- **P3** is correct otherwise.  

**Target Label:**  
The target label for the **in_bucket** records is **P0** (as all cases where **a** and (**b** or **f**) are true should be labeled **P0**, but the system incorrectly labeled them **P1**).  

**Uncertainties:**  
- The original conditions correctly prioritize **P0** when **a** and (**b** or **f**) are true, but the system’s application in the **in_bucket** records was incorrect.  
- The revised skill assumes that **a** (service failure) is a prerequisite for **P0–P2**. Cases where **a** is false but other factors (e.g., **b** or **d**) are present are not addressed, as the data does not include such scenarios.  

**Rejection Rule (Updated):**  
- A submission of **P1** is incorrect if **a**, **b**, and **c** are true (service failure + customer affected + no workaround) **or** **a** and **f** are true (urgent request).  
- A submission of **P2** is incorrect if **a** and **b** are true (service failure + customer affected) **or** **d** and **e** are true (deadline by executive).

## MX08-003



The skill is to prioritize emails based on urgency by evaluating the following conditions in order:  
1. If the email reports a service failure (a), assign **P0**.  
2. If the customer's business is affected (b), a deadline is stated (d), and the sender explicitly requests urgent action (f), assign **P0**.  
3. If there is no workaround (c) or the sender is an executive (e), assign **P1**.  
4. If none of the above apply, assign **P2** (default).  

**Testable condition**:  
- When **(b AND d AND f)** are true, the label should be **P0** (correctness confirmed if submitted P0).  
- When **(c OR e)** is true and no higher conditions apply, the label should be **P1** (correctness confirmed if submitted P1).  
- If **a** is true, the label should be **P0** (correctness confirmed if submitted P0).  

**Rejection**:  
- Submitting **P3** when any of the above conditions apply is incorrect.  

This rule uses all six facts (a–f) exactly once across the three conditions.

## MX08-004



**Skill:**  
When an email reports a service failure (a) **and** no workaround is available (c), regardless of whether the customer's business is affected (b) or the sender's role (e), the priority is **P0**. This combination of a and c overrides other factors, even if deadlines (d) or executive status (e) are absent.  

**Testable Condition:**  
If (a AND c) is true, then the submitted label **P0** is correct. Rejection applies only if (a AND c) is false.

## MX08-005



**Inferred Skill:**  
If the sender is an executive (e) and explicitly requests urgent or immediate action (f), the priority is P1, regardless of whether a workaround exists (c) or if the customer's business is affected (b).  

**Testable Condition:**  
When (e AND f) is true, the submitted label is P1 and is correct.  

**Rationale:**  
Both examples in the input have e (executive sender) and f (urgent request) as true, leading to the correct P1 label. The presence or absence of a workaround (c) and whether the customer's business is affected (b) does not alter the outcome in these cases. This suggests that the urgency requested by an executive (e AND f) overrides other factors, directly mapping to P1.  

**Rejection Note:**  
This rule would be excluded if there exists a case where e AND f are true, but the correct label is not P1 (e.g., if a deadline is missing or the service failure is resolved).

## MX08-006



**Inferred Skill:**  
When the customer's business is affected (b), a workaround is available (¬c), and no deadline is specified (¬d), the priority is P2. This applies regardless of sender role (e) or explicit urgency requests (f), as these factors do not override the combination of b, ¬c, and ¬d in this policy.  

**Testable Condition:**  
If (b is true AND c is false AND d is false), then the label is P2. This rule holds even when e or f are true or false, as the examples show consistent P2 labeling under these conditions. Rejection would only exclude P2 for cases where this condition is false.

## MX08-007



**Skill:** If the email indicates no service failure (a is false) and the customer's business is unaffected (b is false), the priority is **P3**, regardless of other factors like deadlines, urgency, or sender role. This is because all three examples in the input have **a = false** and **b = false**, and were correctly labeled **P3**. Even when other factors (e.g., urgency, deadlines, executive sender) are present, the absence of service failure and business impact overrides them, leading to the lowest priority.  

**Testable Condition:**  
If **a is false** AND **b is false**, then the label is **P3** (correct).  
- Rejection: If **a is true** or **b is true**, this rule does not apply.  

This rule aligns with the observed examples, where **a** and **b** being false consistently resulted in **P3**, despite variations in other facts.
