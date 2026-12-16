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

The skill is to prioritize emails based on the presence of a deadline (d) and urgent request (f), followed by service failure (a) and customer impact (b), then no workaround (c), and default to P3.\
**Testable Condition**: If (d AND f) → P0; else if (a AND b) → P0; else if (c) → P1; else → P3.\
This rule prioritizes deadlines with urgent requests (P0), critical service failures affecting customers (P0), and no workaround (P1), with P3 as the default. The submitted P2 was incorrect for emails with d/f or a/b/c, aligning with the feedback.

## MX01-004

The reusable skill is to prioritize an email as **P0** if the sender is an executive (e) or explicitly requests urgent/immmediate action (f). This condition captures the critical urgency from either executive involvement or direct urgency demands, which aligns with the observed correct labels in all three examples.

**Testable Condition:**\
If **(e OR f)** is true, then assign **P0**.\
This rule prioritizes emails from executives or those with explicit urgency, ensuring high-priority handling for critical issues or escalated requests.

## MX01-005

The reusable skill is: **If an urgent request (f) is present and either (a service failure with a deadline) or (customer affected with no workaround), then the priority is P1.**\

This condition captures the two observed cases where the correct label was P1. Both emails included an explicit urgent request (f) and met one of the two sub-conditions: (1) service failure (a) with a deadline (d), or (2) customer affected (b) with no workaround (c). The skill prioritizes urgency (f) combined with critical service or business impacts (a/d or b/c), ensuring P1 is assigned when these overlapping factors are present.

## MX01-006

The reusable skill is: **If (c AND d) is true, then the priority is P2.**\

**Testable Condition:**\
If the email reports no workaround (fact c) **and** includes a deadline (fact d), assign **P2**. This prioritizes cases where a deadline exists and no workaround is available, even if other factors like urgency (f) or executive involvement (e) are present. The presence of a deadline and lack of workaround directly triggers P2, overriding other conditions.\

**Rationale:**\
- **Fact c (no workaround)** and **fact d (deadline)** are critical in the example, as all three emails share these traits.\
- The absence of urgent requests (f) or executive status (e) in the first and third emails still results in P2, indicating these factors are not overriding.\
- The priority is determined by the combination of c and d, aligning with the observed correct label (P2) across all cases.\
- This rule ensures consistency in prioritizing tasks with strict deadlines and no workarounds, even when other factors (like urgency) are absent.

## MX01-007

The skill is to prioritize emails with **no explicit urgency (f)**, **no executive sender (e)**, **no deadline (d)**, and **no service failure (a)**, **no business impact (b)**, or **no workaround (c)** as **P3**. If any of these conditions are met, higher priorities (P0-P2) apply. This aligns with the examples where both emails had service failure (a), business impact (b), and no workaround (c), but lacked urgency (f) or executive status (e), resulting in P3. The rule ensures P3 is default unless critical factors like deadlines (d) or executive involvement (e) are present.
