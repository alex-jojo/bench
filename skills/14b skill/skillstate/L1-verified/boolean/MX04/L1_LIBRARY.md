# L1 Skill Library

## MX04-001



**Reusable Skill:**  
Assign **P0** only when all of the following are true:  
- The email reports a service failure (a),  
- The customer's business is affected (b),  
- No workaround is available (c),  
- The sender explicitly requests urgent or immediate action (f).  

If **any** of these four conditions is false, **P0 is incorrect**.  

**Testable Condition:**  
If (a AND b AND c AND f) is true → P0 is correct.  
Otherwise → P0 is incorrect.  

**Counterexamples from Trajectories:**  
- In the first email, a, b, c are true, but f is false (sender said to follow usual schedule).  
- In the second email, f is true, but a and b are false (no service failure or business impact).  
Both cases violate the (a AND b AND c AND f) condition, hence P0 is incorrect.  

**Rejection Rule:**  
If (a AND b AND c AND f) is not satisfied, **reject P0** as the label.

## MX04-002



**Revised Skill:**  
If an email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c), the priority is **P0**. This condition (a AND b AND c) typically triggers P0, but **uncertainty remains** due to a counterexample where all three facts were true, yet the correct label was not P0. This suggests the rule may not universally apply, possibly influenced by unobserved factors (e.g., sender role or contextual details).  

**Target Label:** P0  
**Condition on Public Facts:** (a AND b AND c) → P0  
**Predicted Correctness:**  
- **In-bucket records:** Consistent with P0 (original rule holds).  
- **Cross_feedback:** One confirmed counterexample (a AND b AND c → not P0) introduces **uncertainty** about the rule’s universality. Other cross_feedback cases involve invalid conditions (e.g., a and b false) or unrelated urgency claims.  

**Uncertainty:**  
The counterexample indicates the original rule may not always apply, but without further data, the rule remains valid for the majority of cases. Unobserved factors (e.g., sender role, contextual nuances) might explain discrepancies.

## MX04-003



**Inferred Skill:**  
If the email indicates a service failure, business impact, and no workaround (a, b, c) **or** explicitly requests urgent action (f), prioritize **P0**. If a deadline exists and the sender is an executive (d, e), prioritize **P1**. Otherwise, use the default **P3**.  

**Testable Condition:**  
- **P0** if (a AND b AND c) OR f is true.  
- **P1** if (d AND e) is true.  
- **P3** otherwise.  

**Rationale:**  
The examples show that combinations of (a, b, c) or f trigger P0, while (d, e) triggers P1. Overlapping facts (e.g., e in both f and d cases) are avoided by structuring conditions to use each fact exactly once. The default (P3) applies when none of the conditions are met.

## MX04-004



**Revised Skill:**  
The priority is determined by the following ordered conditions:  
1. **If a (service failure), b (business affected), and c (no workaround) are all true**, the priority is **P0**.  
2. **If e (executive sender) is true**, the priority is **P1**.  
3. **If d (deadline) or f (urgent request) is true**, the priority is **P2**.  
4. **Otherwise**, the default is **P3**.  

**Target Label:** P0, P1, P2, or P3 (depending on the conditions).  
**Condition on Public Facts:**  
- **a AND b AND c** → P0  
- **e** → P1  
- **d OR f** → P2  
- **Default** → P3  

**Predicted Correctness:**  
- **P0** is assigned only when a, b, and c are all true (service failure, business impact, no workaround).  
- **P1** is reserved for emails from **executives (e)**, even if other factors (d, f) are false.  
- **P2** is assigned when a deadline (d) or urgent request (f) is present, **regardless of a, b, c, or e**.  
- **P3** is the fallback for all other cases.  

**Key Adjustments from Original Skill:**  
- Introduced a **new condition for P1** (e) to address cases where the correct label is P1 (e.g., executive sender without service failure or urgency).  
- Adjusted the order of conditions to prioritize **P0 > P1 > P2 > P3**.  
- Removed the previous **e OR d OR f → P2** rule, which incorrectly assigned P2 to cases where the correct label was P1.  

**Uncertainties:**  
- **P1** is now explicitly tied to **e (executive sender)**, but this may not fully align with organizational policy if P1 is intended for other scenarios (e.g., mid-level urgency).  
- **P2** may still be misassigned if deadlines (d) or urgent requests (f) are present but the correct label is P1 (e.g., in cross_feedback examples where e is false but correct is P1).  
- Without explicit criteria for P1, the revised rule assumes **e is the sole trigger for P1**, which may not cover all edge cases.  

**Observation:**  
The revised rule addresses mismatches in cross_feedback by:  
- Assigning **P1** to executive emails (e.g., sender role = "Project Specialist" or "Chief Operating Officer" without urgency or service failure).  
- Avoiding P2 for cases where the correct label is P1 (e.g., when d or f is true but e is false).  
- Leaving P3 as the default for non-urgent, non-executive, non-critical cases.  

**Remaining Gaps:**  
- **P1** may require additional criteria (e.g., urgency without executive sender, or mid-level deadlines).  
- Some cross_feedback examples (e.g., service failure + deadline + non-executive sender) still lack clear priority rules.  
- The original policy’s definition of P1 remains ambiguous, requiring further clarification.

## MX04-005



**Skill:**  
If the sender explicitly requests urgent or immediate action (fact f is true), the priority is **P0**, regardless of other factors.  

**Testable Condition:**  
When **f** (sender explicitly asks for urgent/immediate action) is true, the submitted label **P0** is correct.  

**Rationale:**  
In both examples, the sender explicitly states urgency ("This is urgent. Please act immediately..."), triggering fact **f**. Despite varying other factors (e.g., presence of a deadline in one case, absence in another), **P0** was correctly applied. This suggests that **f** alone is sufficient to assign **P0** under the policy. Other factors (like deadlines or service failures) do not override this explicit urgency request.

## MX04-006



**Skill:**  
If the email mentions a deadline (d) or the sender is an executive (e), the priority is **P1**. Otherwise, default to **P3**.  

**Testable Condition:**  
When **d** (deadline) or **e** (executive) is true, the submitted label **P1** is correct. If both **d** and **e** are false, the default **P3** applies.  

**Explanation:**  
All four examples with correct **P1** labels include either **d** (deadline) or **e** (executive). For instance:  
- Emails with **d** (deadline) trigger **P1** (e.g., second and third emails).  
- Emails with **e** (executive) and no urgent request (**f** false) still receive **P1** (e.g., first email).  
- Emails with **e** and **f** (urgent) also receive **P1** (e.g., fourth email).  
This rule aligns with the observed outcomes and avoids over-prioritizing cases where **a**, **b**, or **c** alone would not justify **P0** or **P2**.  

**Rejection:**  
If **d** and **e** are both false, **P1** is incorrect.

## MX04-007



The skill is: **If a deadline is stated (d) and no workaround is available (c), regardless of other factors, the priority is P2.**  

**Testable condition:**  
When **c (no workaround)** and **d (deadline stated)** are both true, the label is **P2**. This overrides other conditions (like P1 from a deadline alone) because the combination of a deadline and no workaround indicates a need for focused action, even if the service is normal or the customer's business is unaffected.  

**Validation against the example:**  
In the provided email, **c** (no workaround) and **d** (deadline) are both true. Despite the absence of service failure (a), customer impact (b), or urgent requests (e/f), the presence of a deadline and no workaround directly maps to **P2**. This rule avoids over-prioritizing (P0/P1) when the deadline is not tied to critical failure or urgency.  

**Counterexamples:**  
- If **c** is false (workaround exists) or **d** is false (no deadline), this rule does not apply.  
- If **a** is true (service failure), the priority defaults to **P0** regardless of **c** or **d**.  
- If **e** or **f** is true, the priority may be **P2** (from e/f) or **P1** (from d), depending on condition ordering.  

This rule aligns with the observation where **c** and **d** together justify **P2** without requiring urgency (e/f) or critical failure (a).

## MX04-008



**Revised Skill:**  
The priority is **P3** if the email reports a service failure (a) and no workaround (c), **and** none of the following are true:  
1. The customer's business is affected (b) **and** a deadline is stated (d) → P1  
2. The sender is an executive (e) **or** explicitly requests urgent action (f) → P2  
3. A service failure (a), business impact (b), and no workaround (c) → P0  

**Target Label:** P3  
**Condition:**  
If (a ∧ c) is true **and** (a ∧ b ∧ c) is false, **and** ((b ∧ d) ∨ (e ∨ f)) is false, then assign **P3**.  
Otherwise, prioritize based on the first met condition (P0 > P1 > P2).  

**Predicted Correctness:**  
- **Correct** when a and c are true, and none of the three conditions (P0, P1, P2) are met.  
- **Incorrect** when a and c are true but any of the three conditions (P0, P1, P2) are met (e.g., e or f true, even if b or d are false).  

**Uncertainty:**  
The rule correctly excludes cases where e or f are true (even without b or d), aligning with feedback. However, edge cases where e/f are true but b/d are false may still be ambiguous. For example, if e is true (sender is an executive) but b and d are false, the rule assigns P3, but the feedback suggests this might not fully capture urgency in such scenarios.  

**Key Insight:**  
The revised rule prioritizes P3 only when a and c are true **and** no higher-priority conditions (P0, P1, P2) are triggered. This avoids over-prioritizing P3 in cases where urgency (e/f) or deadlines (d) exist, even without business impact (b). However, the rule may under-prioritize cases where e/f are true without b/d, which could be context-dependent.
