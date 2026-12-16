# L1 Skill Library

## MX08-001

**Skill:** If the email states a deadline (d) and the sender is not an executive (e is false), assign P2. If the email has no workaround (c) or the sender is an executive (e is true), assign P1. Otherwise, assign P3.\

**Testable Condition:**\
If (d is true AND e is false) → P2\
Else if (c is true OR e is true) → P1\
Else → P3\

**Rationale:**\
The three emails demonstrate that deadlines (d) and urgency (f) are prioritized over other factors. However, the presence of a deadline (d) alone (without urgency) leads to P2, while no workaround (c) or executive involvement (e) leads to P1. The first email’s deadline (d) and non-executive sender (e false) trigger P2, whereas the second and third emails’ no workaround (c) and executive sender (e true) trigger P1. This rule aligns with the observed correct priorities (P2, P1, P1) and avoids incorrect P0 labels.

## MX08-002

The skill is to prioritize emails where **a service failure is reported (a) and no workaround exists (c)**, regardless of customer impact (b), as this combination triggers the highest urgency (P0). If a deadline (d) is specified, it overrides lower conditions (P1). Executive sender (e) or explicit urgency (f) also elevates to P2, but only if earlier conditions are false. The default is P3. This rule aligns with the observed cases where all four emails had (a AND b) OR c true, leading to P0, but were incorrectly labeled P1. The skill ensures P0 is assigned when service failure and no workaround are confirmed, even if the customer is unaffected.\

**Testable Condition:**\
If (a AND b) OR c is true → **P0**.\
Else if d is true → **P1**.\
Else if e OR f is true → **P2**.\
Else → **P3**.\

This rule captures the critical pattern where service failure and lack of workaround (a + c) demand immediate action (P0), overriding other factors like customer impact (b) or deadlines (d).

## MX08-003

The reusable skill is to prioritize emails based on the presence of a deadline (d), an executive sender (e), or an urgent request (f) first, assigning **P0**. If none of these, check for customer business impact (b) or no workaround (c) to assign **P1**. If neither, check for service failure (a) to assign **P2**. If none of these conditions are met, default to **P3**. This rule ensures urgency from deadlines, executive involvement, or explicit urgency takes precedence, followed by business impact or lack of workarounds, and finally service failures.

**Testable Condition**:\
If (d OR e OR f) → P0\
Else if (b OR c) → P1\
Else if a → P2\
Else → P3\

This rule aligns with the observed examples, where the first two emails (with deadlines/urgent requests) were mislabeled as P3 but should be P0, and the third (with customer impact) was mislabeled as P3 but should be P1.

## MX08-004

The skill is: If (a AND c) AND (b OR e) is true, then the priority is P0. Otherwise, if (d) is true, then P0. If (f) is true, then P0. Default: P3.\

**Explanation**:\
The examples show that both cases were labeled P0 due to a service failure (a), no workaround (c), and either the customer's business being affected (b) or the sender being an executive (e). The first email meets (a, c, b), while the second meets (a, c, e). This combination of a, c, and (b OR e) triggers P0. Other conditions (d, f) are not present in these cases. The default (P3) applies if none of these conditions are met. This rule aligns with the observed outcomes and avoids overgeneralizing.

## MX08-005

The reusable skill is: **If the email is from an executive (e), explicitly requests urgent action (f), and includes a stated deadline (d), then assign P1.**\

This rule captures the critical factors from the examples: the sender's executive status, urgency, and deadline. These conditions consistently triggered P1 in both cases, regardless of whether a workaround existed (c). The presence of all three factors (e, f, d) directly correlates with the correct priority assignment.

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
