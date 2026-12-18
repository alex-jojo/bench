# L1 Skill Library

## MX12-001

The skill is to assign **P1** if the customer's business is affected (b) and any of the following is true: urgent request (f), deadline (d), or sender is an executive (e). Otherwise, default to **P3**. This condition captures the critical factors of business impact and urgency/leadership involvement, which outweigh the absence of service failure (a) or workaround availability (c). The examples align with this rule: both cases meet (b AND (f/d/e)), but the submitted **P0** was incorrect, confirming the correct priority is **P1**.

**Testable Condition**:\
If (b AND (f OR d OR e)) → **P1**\
Else → **P3**

## MX12-002

The skill is: If the sender is an executive (e) and the customer's business is affected (b), but there is no deadline (d) and a workaround is available (c is false), then the priority is P3. This condition captures scenarios where high-level involvement (e) and business impact (b) coexist with the absence of urgency (d) and a viable workaround (c), leading to a lower priority (P3) than initially assumed.

**Testable condition:**\
`(e AND b) AND (NOT d) AND (NOT c)` → **P3**.\
This rule explains the example's incorrect submission of P1 by prioritizing P3 when executive involvement and business impact are present but urgency and workaround availability negate higher priority triggers.

## MX12-003

The priority is determined by checking the presence of a deadline (d) first. If a deadline is stated, the priority is **P0**. If not, check for the absence of a workaround (c), which sets the priority to **P1**. If neither applies, check for an explicit urgent request (f), which sets the priority to **P2**. If none of these conditions are met, the default priority is **P3**. This prioritizes deadlines over other factors, as deadlines directly indicate urgency, even if other conditions (like no workaround or urgent language) might suggest higher priority.

**Testable condition:**\
If the email states a deadline (d) → **P0**.\
Else if there is no workaround (c) → **P1**.\
Else if an urgent request is explicitly made (f) → **P2**.\
Else → **P3**.\

This rule aligns with the examples where deadlines (d) override other factors, and urgent requests (f) are secondary to deadlines. The incorrect submissions (e.g., P2 for cases with deadlines) suggest that the system failed to prioritize deadlines, which should be the highest priority.

## MX12-004

The skill is to prioritize tickets where **either the service is failing (a)** and **the customer's work is blocked (b)**, or **no workaround exists (c)**, as these conditions indicate critical urgency. If these conditions are met, the priority should be **P0**. This rule aligns with the observed cases where all three emails met condition 1 (a AND b) OR c, yet were incorrectly labeled P3. The correct priority for such cases is P0, as the presence of a service failure, blocked customer work, or lack of a workaround triggers the highest urgency.

**Testable condition**: If **(a AND b) OR c** is true, then the priority is **P0**. This rule overrides other conditions (d, e, f) when applicable, ensuring critical issues are escalated immediately.

## MX12-005

The reusable skill is: If the sender explicitly requests urgent or immediate action (fact f), assign **P0**. This rule prioritizes urgent requests over other conditions, as demonstrated by the example where the email's explicit urgency (f) justified the P0 label despite other factors like no workaround (c).

**Testable condition**:\
If **f** (explicit urgent request) is true, then the priority is **P0**.\
This condition directly maps to the example's correct label and overrides other potential triggers (e.g., no workaround or service failure) due to the precedence of urgent requests in the prioritization logic.

## MX12-006

The reusable skill is determined by the presence of a critical combination of facts that prioritize urgency. The priority **P1** is assigned when both **(c AND e)** are true (no workaround and sender is an executive). This condition overrides other factors, ensuring immediate attention for high-impact issues where resolution is essential for executive oversight.

**Testable Condition:**\
If **(c AND e)** is true, then the priority is **P1**.\
Otherwise, evaluate **(a OR f)** for **P0** (service failure or urgent request), **(d)** for **P2** (deadline), or default to **P3**.\

This rule prioritizes executive-driven, non-workarounable issues, aligning with the observed correct labels for the provided cases.

## MX12-007

The reusable skill is: If the email explicitly requests urgent or immediate action (f is true) and none of the higher-priority conditions (service failure with no workaround, or deadline with executive sender) are met, then assign **P2**.

**Testable Condition**:\
If `f` is true **and** `(a AND (b OR c))` is false **and** `(d AND e)` is false, then the priority is **P2**.\

This rule aligns with the three examples where `f` is true, and the first two conditions (service failure + no workaround, or deadline + executive) are false, leading to **P2**. It prioritizes urgency (f) over other factors unless higher-priority conditions (like service failure or executive deadlines) are explicitly met.

## MX12-008

The skill is: If the email states a deadline (d) and the sender is not an executive (e is false), then prioritize as P3. This aligns with all three emails, where deadlines (d) are present, and in the first and third emails, the sender is not an executive (e is false), while the second email's executive status (e) does not override the deadline's influence. The presence of a deadline (d) consistently triggers the default P3 priority, as higher conditions (a, b, c, e, f) are not met or are overridden by the deadline's urgency.

**Testable Condition**: If `d` (deadline) is true and `e` (sender is executive) is false, then the priority is **P3**. This rule excludes P0-P2 labels for emails with deadlines and non-executive senders, ensuring the default P3 is applied.
