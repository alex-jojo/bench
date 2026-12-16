# L1 Skill Library

## MX06-001

The reusable skill is a rule that prioritizes emails based on the presence of a service failure (a) and the urgency of the deadline (d). If both a and d are true, the priority is P1, overriding the default P3. This accounts for the example where a service failure exists but the deadline's urgency (d) and executive sender (e) lead to a higher priority than P0. The skill tests: **If a is true and d is true, assign P1**. This rule ensures deadlines and service failures are prioritized, even if other conditions like executive status (e) or urgency (f) are present.

## MX06-002

The skill is: **If the email reports a service failure (a is true), then the priority is P0.** This condition takes precedence over other factors (e.g., deadlines, urgency, or customer impact) and directly overrides the default P3 priority.

### Justification:
- **Email 1-4** all include **a = true** (service failure) in their content, but the submitted label **P1** was marked as incorrect.\
- According to the priority policy, **a** (service failure) is the highest-priority condition (P0) and must be evaluated first.\
- Despite other factors (e.g., deadlines, urgency, or customer impact), **a** alone triggers **P0**, making the submitted **P1** incorrect.\
- This rule explains why all four cases were mislabeled as **P1** (incorrect) and highlights the critical role of **a** in determining urgency.\

### Testable Condition:\
If **a is true**, then the priority is **P0**, regardless of other facts (b, c, d, e, f). This ensures service failures are prioritized above all other scenarios.

## MX06-003

**Revised Skill:**\
The target label is determined by the following conditions:\
1. **If a deadline (d) is explicitly stated** (regardless of other factors), assign **P2**.\
2. **Else, if a service failure (a) is reported and urgent action (f) is requested** (or sender is an executive (e)), assign **P0**.\
3. **Else, if a service failure (a) is reported** (without e or f), assign **P0**.\
4. **Else, if the customer's business is affected (b) or no workaround is available (c)**, assign **P1**.\
5. **Default** (no a, b, c, d, or f): assign **P3**.\

**Predicted Correctness:**\
- The revised rule prioritizes deadlines (d) over service failures (a), aligning with counterexamples where deadlines necessitated P2 despite service failures.\
- It retains urgency (f) and executive involvement (e) as tiebreakers for service failures.\
- The conditions are ordered to ensure deadlines override service failures, addressing discrepancies in cross_feedback.\

**Uncertainty:**\
- The rule assumes deadlines (d) are more urgent than service failures (a) in all cases, which may conflict with the original policy. However, the cross_feedback examples suggest this adjustment is necessary to align with observed priorities.\
- Cases where a service failure (a) and a deadline (d) coexist without explicit urgency (f) or executive involvement (e) are now classified as P2, overriding the original P0 assignment.

## MX06-004

The priority is determined by the following ordered conditions:\
1. **If the sender is an executive (e)**, assign **P0**.\
2. **Else, if the sender explicitly requests urgent/immediate action (f)**, assign **P1**.\
3. **Else, if a deadline is stated (d)**, assign **P2**.\
4. **Otherwise, default to P3**.\

This rule prioritizes executive involvement (P0) over urgency (P1) or deadlines (P2), ensuring higher-priority cases involving executives are addressed first. The testable condition is: **If e is true → P0; else if f is true → P1; else if d is true → P2; else → P3**.\

**Rejection of P3** occurs when any of the above conditions apply, as seen in the examples where executives (e) or urgency (f) override the default.

## MX06-005

The skill is determined by evaluating the presence of urgent action (f) or an executive sender (e) first, which triggers **P0**. If neither is true, the next condition checks for a deadline (d) or no workaround (c), also leading to **P0**. If those fail, the presence of a service failure (a) or customer impact (b) results in **P1**. If none apply, the default is **P3**. This prioritizes urgent executive-driven issues, deadlines, and critical service impacts, aligning with the observed correct labels for all four cases.

**Testable Condition:**\
If `(f OR e)` is true → **P0**\
Else if `(d OR c)` is true → **P0**\
Else if `(a OR b)` is true → **P1**\
Else → **P3**

## MX06-006

**Revised Skill:**\
The priority is determined by the following conditions in order:\
1. **If the sender is an executive (e) or there is a service failure (a) and the customer's business is affected (b), assign P0.**\
2. **If the customer's business is affected (b) and any of the following is true: a deadline (d), urgent action requested (f), or no workaround (c), assign P1.**\
3. **If the sender is an executive (e) or there is a service failure (a), assign P2.**\
4. **Otherwise, assign P3.**\

**Target Label:** P1\
**Condition on Public Facts:**\
- **P0** is assigned if **(e OR (a AND b))**.\
- **P1** is assigned if **(b AND (c OR d OR f))**.\
- **P2** is assigned if **(e OR a)**.\
- **P3** is assigned otherwise.\

**Predicted Correctness:**\
- **In-bucket records:** Correct (matches observed labels).\
- **Cross-feedback records:** Adjusted to prioritize **P0** for cases with **(e OR (a AND b))**, **P1** for **(b AND (c OR d OR f))**, and **P2** for **(e OR a)**. However, contradictions remain in cases where **(a AND b)** exists without **e** (e.g., service failure with business impact but no executive involvement), requiring further clarification.\

**Uncertainty:**\
The revised rule assumes **(e OR (a AND b))** always overrides other conditions for **P0**, but cases where **a** exists without **b** or **e** (e.g., service failure without business impact or executive involvement) may require reevaluation. The cross-feedback examples highlight inconsistencies in prioritizing **P0** when **e** is true but the actual correct priority is **P1** or **P2**.

## MX06-007

The reusable skill is: **If an email contains both a stated deadline (d) and explicitly requests urgent or immediate action (f), assign priority P2.**\

This condition aligns with all three observed cases where the submitted label was correct (P2). The presence of a deadline (d) and explicit urgency (f) consistently triggered P2, overriding other potential factors like the sender's role (e) or workaround availability (c). The skill leverages the interplay between deadlines and urgency to prioritize work requiring immediate attention, ensuring alignment with organizational policies.

## MX06-008

**Revised Skill:**

The target label is **P3**. The condition evaluates the public facts in order of priority to determine the email's urgency.

**Condition:**\
If **(¬a) AND (¬b) AND (¬c) AND (¬d) AND (¬e) AND (f)**, then the priority is **P3**. This ensures that when an urgent request (f) exists but no service failure (a), business impact (b), no workaround (c), deadline (d), or executive sender (e) is present, the default P3 applies.

**Predicted Correctness:**\
True (the in_bucket example aligns with this condition).

**Uncertainty:**\
The cross_feedback examples suggest that the presence of a, e, d, or b/c combinations may trigger higher priorities (P0, P1, P2), but the revised condition only addresses the default case. Other conditions (e.g., a, e, d, b/c) are not explicitly covered here, leaving their evaluation open.

**Note:** The original skill's condition was too restrictive, but the revised rule focuses on the default case (P3) and leaves higher-priority conditions (P0, P1, P2) to be evaluated separately, as per the problem's structure.
