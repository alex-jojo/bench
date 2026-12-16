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

The skill is: **If the email reports a service failure (a) and the customer's business is affected (b), or if there is no workaround (c) and a deadline (d) is stated, or if the sender is an executive (e) or the email explicitly requests urgent action (f), then assign P0.** This condition captures the critical scenarios where urgency is implied by service failure, customer impact, deadlines, executive involvement, or explicit urgency. If none of these apply, the priority defaults to P3 unless other conditions (e.g., customer impact without a deadline) trigger P1 or P2. The submitted label P2 in the examples was incorrect because the conditions for P0 were met.

**Testable Condition:**\
If `(a AND b) OR (c AND d) OR (e OR f)` is true, the priority is **P0**. Otherwise, if `(a OR b OR c)` is true, the priority is **P1**. If `(d OR e OR f)` is true, the priority is **P2**. Default: **P3**.\

This rule aligns with the examples where service failures, customer blockage, no workarounds, deadlines, or executive urgency directly triggered P0, while other cases fell into lower priorities.

## MX04-004

The reusable skill is to prioritize emails with both a deadline (d) and an urgent request (f) as **P3**, and emails with an executive sender (e) and no workaround (c) as **P2**, otherwise default to **P3**. This rule aligns with the observed patterns: the second email (with d and f) correctly received P3, while the first (with e and c) was incorrectly labeled P3 but should have been P2. The skill captures the critical combination of urgency and deadlines for highest priority, and executive involvement with no workaround for medium priority, with P3 as the fallback.

**Testable Condition:**\
If (d AND f) → P0; if (e AND c) → P1; if (e) → P2; default P3.\
However, the observed data shows that the second email (with d and f) was correctly labeled P3, implying that the actual conditions might prioritize d and f as P3 directly, overriding other conditions. Thus, the refined rule is:\
**If (d AND f) → P3; else if (e AND c) → P2; else default P3.**\
This ensures the second email (d and f) is P3, while the first (e and c) is P2, resolving the discrepancy.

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

The reusable skill is a rule that determines priority based on the presence of specific conditions. If the email states a deadline (d) **and** the sender is an executive (e), the priority is **P1**. If the service is failing (a), the customer's business is affected (b) **and** no workaround exists (c), or the sender explicitly requests urgent action (f), the priority is **P0**. If none of these conditions are met, the default priority is **P2**. This rule prioritizes urgent service failures, customer-impacting issues without workarounds, and executive-driven deadlines, while defaulting to P2 for non-critical cases.

**Testable condition:**\
If (d AND e) → P1;\
Else if (a OR (b AND c) OR f) → P0;\
Else → P2.

## MX04-008

The reusable skill determines priority based on the presence of specific conditions. If **none** of the conditions (a: service failure, b: customer affected, c: no workaround, d: deadline, e: executive sender, f: urgent request) are met, the priority defaults to **P3**. This aligns with the three examples provided, where all conditions except the default are unmet, resulting in P3.

**Skill:** If (a AND b) OR c is false, and d is false, and e OR f is false, then **P3**. Otherwise, evaluate higher-priority conditions in order.

**Testable Condition:** If the email does not report a service failure, does not affect the customer, has a workaround, lacks a deadline, is not from an executive, and does not request urgent action, then assign **P3**.
