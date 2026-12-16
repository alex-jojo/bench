# L1 Skill Library

## MX04-001

The skill identifies that when the sender is an executive (e) and the email explicitly requests urgent action (f), the priority should not be P0. This is because, despite the urgency, the absence of a stated deadline (d) and the lack of service failure (a) or business impact (b) means the priority should be lower. The rule prioritizes urgency (f) but only if it aligns with other critical factors like service failure or business impact. If urgency is present without these, the priority defaults to P2 or P3.

**Testable Condition:**\
If the sender is an executive (e) and the email explicitly asks for urgent action (f), but there is no service failure (¬a) and no business impact (¬b), then the priority is **P2**. This accounts for urgency without critical service issues, avoiding over-prioritization.

This rule avoids assigning P0 to urgent emails lacking service failures or business impacts, ensuring priorities align with actual urgency and impact.

## MX04-002

The skill is: If the sender explicitly requests urgent or immediate action (fact f), the priority is P0.

**Testable Condition:**\
If the email explicitly states a deadline (fact d) **and** the sender does not request urgent action (fact f), then the priority is P1. If the sender requests urgent action (fact f), the priority is P0 regardless of other conditions. This rule aligns with the observed feedback where the first email (with fact f) was incorrectly labeled P1, implying the correct priority should be P0. The second email (with fact d but no urgent request) would default to P1, but the presence of fact f overrides this.

## MX04-003

**Target Label:** P0\
**Condition:** If `(d OR f)` is true, assign P0. Else if `(a AND b)` is true, assign P1. Else if `(c AND d)` is true, assign P1. Default: P3.\
**Predicted Correctness:** The rule now correctly excludes cases where (a AND b) or (c AND d) are true without urgency or deadlines, aligning with counterexamples where these conditions alone did not justify P0.\

**Revised Skill Explanation:**\
The priority logic prioritizes **deadlines (d)** and **explicit urgency (f)** as the highest priority for P0. If these are absent, **service failure (a) and customer impact (b)** are evaluated for P1. If neither applies, **no workaround (c) with a deadline (d)** is considered for P1. If none of these conditions are met, the default is P3. This structure avoids over-prioritizing scenarios like service failure without urgency or deadlines, ensuring alignment with counterexamples where such conditions alone did not justify P0.\

**Uncertainty:**\
The rule does not explicitly address cases where (a AND b) or (c AND d) are true but urgency or deadlines are absent. These remain open to interpretation unless further examples clarify their prioritization.

## MX04-004

**Revised Skill:**\
The target label is **P0**, **P1**, **P2**, or **P3** based on the following conditions:\
1. **If (a AND b) → P0** (service failure and customer impact).\
2. **If (d AND f) → P0** (deadline and urgent request).\
3. **If (e AND c) → P2** (executive sender and no workaround).\
4. **Default to P3** (fallback for all other cases).\

**Predicted Correctness:**\
- Emails with **service failure (a)** and **customer impact (b)** are prioritized as **P0**.\
- Emails with **deadline (d)** and **urgent request (f)** are prioritized as **P0** (overriding earlier P3).\
- Emails with **executive sender (e)** and **no workaround (c)** are prioritized as **P2**.\
- All other cases default to **P3**.\

**Uncertainties:**\
- **Overlapping conditions**: When (a AND b) and (d AND f) coexist, the priority may shift to **P0** (deadline/urgent request) over **P0** (service failure), but this requires explicit rule clarification.\
- **Urgent requests (f)** alone may still trigger **P0** if combined with a deadline (d), even if no service failure or customer impact exists.\
- **Executive involvement (e)** with no workaround (c) may conflict with (a AND b), requiring prioritization of **P0** over **P2** in critical cases.\

**Key Adjustments:**\
- **Reordered conditions**: Prioritize (d AND f) → **P0** over (a AND b) → **P0** to align with counterexamples where deadlines and urgency override service failures.\
- **Clarified urgency**: Explicitly state that (d AND f) triggers **P0** (not P3) to resolve conflicts in cross_feedback.\
- **Retained defaults**: Default to **P3** for non-priority cases, but acknowledge ambiguity in scenarios with overlapping conditions.\

**Validation:**\
- The revised rule addresses counterexamples by elevating (d AND f) to **P0**, resolving conflicts where deadlines and urgency override service failures.\
- The default **P3** remains consistent for non-priority cases, while **P2** is reserved for executive-driven issues with no workaround.\
- Ambiguities in overlapping conditions (e.g., (a AND b AND d AND f)) are explicitly noted as unresolved.\

**Conclusion:**\
The revised rule prioritizes **P0** for critical deadlines/urgency (d AND f), **P0** for service failures with customer impact (a AND b), **P2** for executives with no workaround (e AND c), and defaults to **P3**. Overlaps and ambiguities are acknowledged but not resolved without further context.

## MX04-005

The priority is assigned as **P0** if the email explicitly requests urgent or immediate action (fact **f**), or if a deadline is stated (fact **d**), or if no workaround is available (fact **c**). These conditions are evaluated in order of urgency: **f** > **d** > **c**. If none of these are true, the default priority **P3** is applied. This rule aligns with both examples, where **f** (urgent request) and **d** (deadline) in the first email, and **f** (urgent request) and **c** (no workaround) in the second, trigger **P0**.

**Skill**: Assign **P0** if the email contains an explicit urgent request (**f**), a stated deadline (**d**), or indicates no workaround (**c**). Otherwise, default to **P3**.

## MX04-006

The reusable skill is: **If any of the facts a (service failure), b (customer business affected), c (no workaround), d (deadline), e (executive sender), or f (urgent request) are true, then the priority is P1. Otherwise, default to P3.**

**Testable Condition:**\
If (a OR b OR c OR d OR e OR f) is true → **P1**\
Else → **P3**

**Rationale:**\
All four emails in the dataset are labeled **P1**, and they share the commonality of having **at least one of the six facts (a-f)** true. For example:\
- **First email**: e (executive) is true.\
- **Second email**: a, b, c, d, f are all true.\
- **Third email**: a, b, d are true.\
- **Fourth email**: e and f are true.\

This pattern suggests that **any presence of a service failure, customer impact, no workaround, deadline, executive sender, or urgent request** triggers **P1** as the priority. The absence of all these factors would default to **P3**. This aligns with the observed labels and ensures consistency across cases. The skill avoids overcomplicating conditions by prioritizing the presence of any critical factor over specific combinations, ensuring broad applicability.

## MX04-007

**Target Label:** P1\
**Condition:** If (e AND f) → P1; Else if (d AND e) → P1; Else if (e AND (a OR (b AND c))) → P1; Else if (a OR (b AND c)) → P0; Else → P2\
**Predicted Correctness:** True (resolves counterexamples by prioritizing executive urgency (e) even without deadlines (d) or explicit urgent requests (f), and elevating service failures (a) or impacted business (b) with no workaround (c) to P1 when executives are involved).\

**Explanation:**\
The revised rule addresses counterexamples by adjusting the third condition to prioritize **executives (e)** in cases where service failures (a) or impacted business (b) with no workaround (c) occur, even without deadlines (d) or explicit urgency (f). This ensures that emails from executives with critical service issues (a, b, c) are escalated to **P1**, aligning with observed cases where executive involvement overrides other factors. The condition hierarchy now explicitly checks for **e** in combination with (a OR (b AND c)), ensuring higher priority for executive-driven critical issues. Other conditions remain unchanged, preserving the original logic for non-executive cases.

## MX04-008

The reusable skill determines priority based on the presence of specific conditions. If **none** of the conditions (a: service failure, b: customer affected, c: no workaround, d: deadline, e: executive sender, f: urgent request) are met, the priority defaults to **P3**. This aligns with the three examples provided, where all conditions except the default are unmet, resulting in P3.

**Skill:** If (a AND b) OR c is false, and d is false, and e OR f is false, then **P3**. Otherwise, evaluate higher-priority conditions in order.

**Testable Condition:** If the email does not report a service failure, does not affect the customer, has a workaround, lacks a deadline, is not from an executive, and does not request urgent action, then assign **P3**.
