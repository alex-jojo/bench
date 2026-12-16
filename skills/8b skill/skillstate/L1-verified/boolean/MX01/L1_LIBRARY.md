# L1 Skill Library

## MX01-001

The skill is: If the email reports a service failure (a), the customer's business is affected (b), and a workaround is available (c is false), then the priority is P1. This condition captures cases where the service failure impacts the customer but a workaround exists, avoiding the urgency of P0. The presence of a deadline (d) or an executive sender (e) would override this, but in the given examples, these factors were absent, leading to P1. The submitted label P0 was incorrect, indicating that the actual priority is lower than P0 when a workaround exists.

Testable condition: If (a AND b AND NOT c), then the priority is P1. This aligns with the examples where service failure and customer impact are present but a workaround exists, resulting in a lower priority than P0.

## MX01-002

The skill is determined by prioritizing the customer's business impact (b) over deadlines (d) and urgent requests (f). If the customer's work is blocked (b), assign P1. If no such impact but a deadline (d) exists, assign P2. If urgent requests (f) are present without b or d, assign P1. Otherwise, default to P3. This aligns with the observed cases where b overrides d and f, ensuring higher priority for business disruption.

**Testable Condition**:\
If the customer's business is affected (b) → **P1**\
Else if a deadline (d) exists → **P2**\
Else if an explicit urgent request (f) is stated → **P1**\
Else → **P3**\

This rule explains why the submitted P1 labels were incorrect in the examples: the correct priority for the first email (deadline + urgent request) should be P2, while the second email (customer blocked) would correctly be P1. The third email (urgent request without impact) would also be P1, but the correct field being false suggests additional context (e.g., urgency not overriding deadline in some cases).

## MX01-003

**Revised Skill:**\
The target label is **P0** for emails with a deadline (d) and urgent request (f), prioritizing (d AND f) → P0, followed by (d AND b) → P0, then (a AND b AND c) → P0, and defaulting to P3 if none apply.\

**Condition:**\
If (d AND f) → P0; else if (d AND b) → P0; else if (a AND b AND c) → P0; else if c → P1; else → P3.\

**Predicted Correctness:**\
The revised rule aligns with cross_feedback examples where deadlines (d) and urgent requests (f) are prioritized, and cases like (d AND b) or (a AND b AND c) are explicitly addressed. Uncertainty remains for scenarios where (d AND b) and (a AND b) interact without clear evidence.\

**Key Adjustments:**\
- Prioritized (d AND f) as the highest priority.\
- Added (d AND b) as a secondary condition to capture deadlines with customer impact.\
- Retained (a AND b AND c) to ensure service failures with no workaround trigger P0.\
- Maintained c → P1 for no workaround, defaulting to P3 otherwise.\

**Uncertainty:**\
The interaction between (d AND b) and (a AND b) remains ambiguous without further examples. Cases where (d AND b) and (a AND b) overlap may require additional data to resolve.

## MX01-004

The reusable skill is to prioritize an email as **P0** if the sender is an executive (e) or explicitly requests urgent/immmediate action (f). This condition captures the critical urgency from either executive involvement or direct urgency demands, which aligns with the observed correct labels in all three examples.

**Testable Condition:**\
If **(e OR f)** is true, then assign **P0**.\
This rule prioritizes emails from executives or those with explicit urgency, ensuring high-priority handling for critical issues or escalated requests.

## MX01-005

The reusable skill is: **If an urgent request (f) is present and either (a service failure with a deadline) or (customer affected with no workaround), then the priority is P1.**\

This condition captures the two observed cases where the correct label was P1. Both emails included an explicit urgent request (f) and met one of the two sub-conditions: (1) service failure (a) with a deadline (d), or (2) customer affected (b) with no workaround (c). The skill prioritizes urgency (f) combined with critical service or business impacts (a/d or b/c), ensuring P1 is assigned when these overlapping factors are present.

## MX01-006

**Revised Skill:**

**Target Label:** P2\
**Condition:** If (c AND d) is true, then the priority is P2.\
**Predicted Correctness:** True\

**Rationale:**\
The original skill correctly identified that cases with **no workaround (c)** and a **deadline (d)** should be prioritized as **P2**. While cross-feedback examples showed conflicting labels (e.g., P0, P1, P3), the in_bucket records consistently assigned **P2** to emails with **c AND d**. The cross-feedback cases either involved additional factors (e.g., service failure, urgency) that were not part of the original condition or were misclassified. The revised rule maintains the core logic of prioritizing **c AND d** as the primary trigger for P2, as it aligns with the in_bucket data and avoids overgeneralizing from ambiguous cross-feedback examples.\

**Uncertainty:**\
The cross-feedback examples suggest that other factors (e.g., service failure, urgency, executive sender) might influence priority, but these cases either involve **additional conditions** (e.g., a AND b) or **misclassified labels**. Without clear patterns in the cross-feedback, the original condition remains valid for the in_bucket cases, and the default (P3) is assumed for unclassified scenarios.\

**Final Rule:**\
If (c AND d) is true, assign **P2**. Otherwise, use the default priority (P3).

## MX01-007

The skill is to prioritize emails with **no explicit urgency (f)**, **no executive sender (e)**, **no deadline (d)**, and **no service failure (a)**, **no business impact (b)**, or **no workaround (c)** as **P3**. If any of these conditions are met, higher priorities (P0-P2) apply. This aligns with the examples where both emails had service failure (a), business impact (b), and no workaround (c), but lacked urgency (f) or executive status (e), resulting in P3. The rule ensures P3 is default unless critical factors like deadlines (d) or executive involvement (e) are present.
