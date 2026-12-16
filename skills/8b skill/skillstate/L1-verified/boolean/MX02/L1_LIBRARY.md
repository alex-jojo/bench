# L1 Skill Library

## MX02-001

The skill is determined by the presence of a service failure (a) and an executive sender (e), with the following logic:\
- **P1** if the service failure (a) is true, the sender is an executive (e), and there is no workaround (c).\
- **P2** if the service failure (a) is true and the sender is an executive (e), but a workaround exists (c is false).\

This condition prioritizes urgency based on executive involvement and the absence of workarounds, even without explicit deadlines or urgent requests.\

**Testable Condition**:\
If `(a AND e AND c)` → **P1**\
Else if `(a AND e AND NOT c)` → **P2**\
Else → **P3**\

This rule aligns with the observed cases where executive involvement (e) and lack of a workaround (c) elevate priority despite no direct deadline (d) or explicit urgency (f), while the absence of a workaround (c) further escalates urgency.

## MX02-002

The reusable skill determines priority based on the presence of a deadline (d) and urgency (f), or the absence of a workaround (c), with higher urgency for critical factors. The priority is P0 if urgency (f) or a deadline (d) is present with no workaround (c), P1 if a deadline (d) exists, P2 if urgency (f) is explicit, and P3 otherwise.

**Skill Rule:**\
If the email contains a deadline (d) **and** explicitly states urgency (f), or has a deadline (d) **and** no workaround (c), assign **P0**. If a deadline (d) is stated without urgency or workaround, assign **P1**. If urgency (f) is explicitly requested, assign **P2**. Default to **P3** if none of these conditions apply.\

**Testable Condition:**\
Priority is **P0** if (d AND f) OR (d AND c), **P1** if d, **P2** if f, and **P3** otherwise.\
This rule aligns with the examples where deadlines with urgency or critical issues (no workaround) trigger higher priority, while standalone deadlines or urgency without context fall to lower tiers.

## MX02-003

The skill is: If the sender explicitly requests urgent or immediate action (fact f), then the priority is P0, overriding all other conditions. This explains why the submitted P3 was incorrect—fact f (urgent request) directly triggers P0.

Testable condition: If (f is true), then the priority is P0. This rule prioritizes explicit urgency over other factors like service failures, deadlines, or workaround availability.

## MX02-004

The target label is **P0** for the in_bucket records, determined by the presence of a deadline (d) combined with a service failure (a), customer impact (b), or no workaround (c). If these conditions are met, the priority is **P0**. If the sender is an executive (e) and (a OR b OR c) is true (regardless of d), it escalates to **P1**. Otherwise, the default is **P3**.\

**Condition:**\
If (d AND (a OR b OR c)) → **P0**\
Else if (e AND (a OR b OR c)) → **P1**\
Else → **P3**\

**Predicted Correctness:**\
The revised rule aligns with the in_bucket examples (correctly labeling P0 for cases with deadlines and critical issues) and addresses cross_feedback contradictions (e.g., executives with service failures and no deadlines being prioritized as P1). However, uncertainty remains for cases where (a OR b OR c) is true but neither d nor e is present, as the default (P3) may not always align with organizational priorities.

## MX02-005

The reusable skill is: **If the email reports a service failure (a) and the sender is an executive (e) or explicitly requests urgent action (f), then the priority is P1.**\

**Testable Condition:**\
If (a is true AND (e is true OR f is true)), then the priority is P1.\

This rule aligns with both examples:\
- **First email**: a (service failure) is true, e (executive) is true → P1.\
- **Second email**: a (service failure) is true, f (urgent request) is true → P1.\

The skill prioritizes urgency from executives or explicit deadlines/urgent requests alongside service failures, ensuring critical issues are addressed promptly.

## MX02-006

The reusable skill is: **If the sender is an executive (e) or explicitly requests urgent action (f), then the priority is P2.** This rule aligns with the observed examples where all correct labels are P2 when either condition e or f is true. The skill prioritizes executive involvement or urgent requests as medium urgency (P2), overriding higher priorities (P0/P1) in the examples.

**Testable Condition:**\
If (e OR f) is true, then the priority is P2.\
If none of the conditions (a, b, c, d, e, f) are met, default to P3.\
This rule ensures P2 is assigned when executives or urgent requests are present, as seen in the provided cases.

## MX02-007

The reusable skill is: **If the sender explicitly requests urgent action (f) and none of the service failure (a), customer impact (b), or no workaround (c) conditions are true, then assign P3. Otherwise, evaluate higher-priority conditions in order.**\

**Testable Condition:**\
If (f is true) AND (a is false) AND (b is false) AND (c is false), then the priority is P3. If any of a, b, or c is true, prioritize based on their presence (a → P0, b → P1, c → P2). Otherwise, default to P3.\

This rule aligns with the examples where both cases had f = true but no higher-priority conditions (a, b, or c) active, leading to P3. It ensures urgency (f) does not override other critical factors like service failure or customer impact.
