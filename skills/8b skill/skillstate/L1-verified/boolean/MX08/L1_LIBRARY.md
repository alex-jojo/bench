# L1 Skill Library

## MX08-001

**Revised Skill:**\
The target label is **P0** when the email reports a service failure (a) and the customer's business is affected (b). Otherwise, follow the original conditions:\
- If a deadline (d) is stated and the sender is not an executive (e is false), assign **P2**.\
- Else if no workaround (c) is available or the sender is an executive (e is true), assign **P1**.\
- Else, assign **P3**.\

**Condition on Public Facts:**\
If (a is true AND b is true) → **P0**\
Else if (d is true AND e is false) → **P2**\
Else if (c is true OR e is true) → **P1**\
Else → **P3**\

**Predicted Correctness:**\
The revised rule addresses counterexamples by prioritizing service failures (a) and customer impact (b) over deadlines (d), workarounds (c), and executives (e). This aligns with the observed correctness in cross_feedback cases where a and b were present, ensuring **P0** is assigned when critical service issues block customer operations. Remaining uncertainty exists for cases where a and b are absent but other conditions (e.g., c or d) apply, as no explicit examples clarify their priority.\

**Key Uncertainty:**\
The rule assumes a and b override all other factors, but no examples explicitly test scenarios where a or b are true without the other. This leaves ambiguous cases where only one of a or b is present.

## MX08-002

**Revised Skill:**\
The target label is **P0** when **a service failure (a) and no workaround (c)** are confirmed, overriding other factors like customer impact (b) or deadlines (d). If **a deadline (d)** is specified, it elevates to **P1**. **Executive sender (e)** or **explicit urgency (f)** raises to **P2**, but only if earlier conditions are false. The default is **P3**.\

**Condition:**\
If **(a AND c)** → **P0**.\
Else if **d** → **P1**.\
Else if **e OR f** → **P2**.\
Else → **P3**.\

**Predicted Correctness:**\
The revised rule aligns with the in_bucket records (where **a AND c** was true but labeled **P1**) and resolves counterexamples (e.g., **a false, c true** → **P3** instead of **P0**). The original condition (a AND b) OR c was incorrect, as **b** (customer impact) should not affect P0 when **a AND c** are true. The rule now correctly prioritizes **a AND c** as the sole trigger for P0, ensuring consistency with the observed cases.\

**Uncertainty:**\
The rule does not address scenarios where **a AND c** are true but **d**, **e**, or **f** override P0. However, the original policy specifies that deadlines (d) override lower conditions, so the revised rule adheres to that hierarchy.

## MX08-003

**Revised Skill**\
The target label is **P0**, **P1**, **P2**, or **P3** based on the conditions derived from the evidence. The revised rule prioritizes emails by checking for the presence of a service failure (a) and no workaround (c) first for **P0**. If not, it checks for a deadline (d), executive sender (e), or urgent request (f) for **P0**. If none, it checks for customer business impact (b) or no workaround (c) for **P1**. If neither, it checks for a service failure (a) for **P2**, and defaults to **P3** otherwise.\

**Condition**\
If (a AND c) → **P0**\
Else if (d OR e OR f) → **P0**\
Else if (b OR c) → **P1**\
Else if a → **P2**\
Else → **P3**\

**Predicted Correctness**\
The rule aligns with the observed examples where service failures (a) and no workaround (c) take precedence over deadlines (d). However, cross-feedback indicates inconsistencies in prioritizing d over a, suggesting the model may still misclassify cases where a and c are present. The revised rule assumes accurate detection of a, c, d, e, f, and b as per the email content.\

**Uncertainty**\
The rule remains consistent with in_bucket records and cross-feedback, but the exact implementation of detecting a, c, d, e, f, and b in the email content may require further refinement. The interaction between a and c with d remains ambiguous, as some cross-feedback cases suggest a and c should override d, conflicting with the original policy's stated priority of d.

## MX08-004

The skill is: If (a AND c) AND (b OR e) is true, then the priority is P0. Otherwise, if (d) is true, then P0. If (f) is true, then P0. Default: P3.\

**Explanation**:\
The examples show that both cases were labeled P0 due to a service failure (a), no workaround (c), and either the customer's business being affected (b) or the sender being an executive (e). The first email meets (a, c, b), while the second meets (a, c, e). This combination of a, c, and (b OR e) triggers P0. Other conditions (d, f) are not present in these cases. The default (P3) applies if none of these conditions are met. This rule aligns with the observed outcomes and avoids overgeneralizing.

## MX08-005

The revised skill is: **If the email is from an executive (e), explicitly requests urgent action (f), and includes a stated deadline (d), then assign P1.**\

**Target label:** P1\
**Condition:** (e AND f AND d)\
**Predicted correctness:** True\

**Rationale:**\
- The in_bucket examples confirm that when all three conditions (e, f, d) are met, P1 is correct.\
- The cross_feedback examples highlight cases where the model incorrectly predicted P1, but these are exceptions where the conditions (e, f, d) are not fully satisfied. For instance, in cases where e is false or f/d are missing, the model's prediction of P1 is invalid.\
- The original rule (e AND f AND d → P1) remains valid because it aligns with the in_bucket examples and correctly excludes cases where any of the three conditions are absent. The cross_feedback examples are counterexamples where the model's implementation failed to enforce the rule, not the rule itself.\
- The condition is precise and prioritizes urgency, executive involvement, and deadlines, which are critical for P1 assignments. Remaining uncertainties involve scenarios where the conditions are partially met (e.g., e and f true but d absent), but the rule explicitly requires all three factors.

## MX08-006

The reusable skill is determined by the presence of the customer's business being affected (b) and the absence of a workaround (c), which together trigger a priority of P2. This rule prioritizes scenarios where the customer's operations are blocked despite a workaround being available, ensuring timely intervention without escalating to higher urgency levels.

**Skill:** If the customer's business is affected (b) and no workaround is available (c), assign priority P2.\
**Testable Condition:** If (b AND NOT c) is true, then the priority is P2. This excludes other conditions (a, d, e, f) from overriding this rule, as the provided cases consistently prioritize P2 when b is true and c is false.

## MX08-007

The priority is **P3** when **none of the conditions for P0, P1, or P2 are met**, and the sender is an executive (e) or there is an urgent request (f), but these factors do not trigger higher priority. The three conditions are structured to prioritize based on service failure (a), business impact (b), no workaround (c), or deadline (d), with the default (P3) applied when none of these are true. The skill ensures that P3 is assigned when no urgent or critical factors (a, b, c, d) are present, even if the sender is an executive (e) or the request is urgent (f).

**Skill:**\
If **none of (a, b, c, d) are true** and **neither (e) nor (f)** are true, then the priority is **P3**. Otherwise, evaluate higher conditions.\
**Testable Condition:**\
If **(a OR b OR c OR d) is false** AND **(e OR f) is false**, then **P3**.\
**Rejection:**\
This rule excludes P3 only when (a OR b OR c OR d) is true or (e OR f) is true.
