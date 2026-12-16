# L1 Skill Library

## MX07-001

The reusable skill is to prioritize **P0** when the email reports a service failure (a), the customer's business is affected (b), or no workaround is available (c). This condition captures critical issues that require immediate attention, overriding other factors like deadlines or urgency unless explicitly tied to higher-priority conditions.

**Testable Condition:**\
If **(a OR b OR c)** is true, then the priority is **P0**.\
This rule ensures urgent action for service failures, business impacts, or unresolved issues, aligning with the observed cases where the correct priority was not P1 but higher (P0).

## MX07-002

The reusable skill is determined by prioritizing urgent requests (f), followed by critical customer impact with deadlines (b AND d), then executive involvement (e), and defaulting to P3 otherwise. The testable condition is: **If the email explicitly requests urgent action (f), assign P0. Else, if the customer's work is blocked (b) and a deadline exists (d), assign P1. Else, if the sender is an executive (e), assign P2. Otherwise, assign P3.** This rule aligns with all examples, where urgency (f) overrides other factors, and executive involvement (e) elevates priority above non-urgent but critical issues (b AND d).

## MX07-003

The skill is: **If (c AND d) is true, assign P1; if (b) is true, assign P0; otherwise, default to P3.**\
This rule prioritizes cases with both no workaround and a deadline (P1) or customer business impact (P0), overriding the default P3. The first email meets (c AND d), warranting P1 (correct label ≠ P3), while the second email meets (b), requiring P0. The submitted P3 for both is incorrect, aligning with the rule's logic.

## MX07-004

The reusable skill is: **If the sender is an executive (e) or explicitly requests urgent action (f), assign P0. Otherwise, if a deadline is stated (d), assign P1. If the customer’s business is affected (b) or no workaround is available (c), assign P2. Default to P3.**\

This rule prioritizes urgency from executives or explicit urgent requests (P0), followed by deadlines (P1), and then business impact or lack of workarounds (P2). The examples align with this logic: all three emails triggered P0 via explicit urgency (f) or executive status (e), overriding other factors.

## MX07-005

The skill is to prioritize an email as **P1** if **either** (a) the sender is an executive (e) and there is **no service failure** (a is false), **or** (b) there is a **deadline** (d is true) but **no explicit urgent request** (f is false). This condition captures scenarios where executive involvement or a scheduled deadline warrants intermediate urgency without triggering the highest priority (P0) due to service failure or explicit urgency.

**Testable condition:**\
If (e is true AND a is false) OR (d is true AND f is false), then the priority is **P1**.\
This rule aligns with the three examples, where all three emails meet at least one of these conditions, resulting in the correct label **P1**.

## MX07-006

The skill is: If the email reports a service failure (a), the customer's business is affected (b), and there is no workaround (c), and either the sender is an executive (e) or the email explicitly requests urgent action (f), then the priority is P2.

**Testable Condition:**\
If (a AND b AND c) AND (e OR f), then the priority is P2.\

This rule aligns with the example emails, where both cases satisfy a, b, c, and either e or f. The presence of a, b, and c indicates critical urgency, while e or f further escalates the priority to P2, avoiding P0 (which requires stricter conditions like a deadline or executive involvement without conflicting factors). The default (P3) applies if none of these conditions are met.

## MX07-007

**Skill:**\
If the sender is an executive (e) and there is a deadline (d), but the sender does not explicitly ask for urgent or immediate action (f is false), then the priority is **P2**. If the sender explicitly asks for urgent or immediate action (f is true), the priority is **P1**. If none of these conditions apply, the default priority is **P3**.\

**Testable Condition:**\
`(e AND d AND NOT f) → P2`\
`(e AND d AND f) → P1`\
Default: `P3`\

**Rationale:**\
- The first email has `e`, `d`, and `f` (urgent request), but the priority was labeled **P3**. This contradicts the skill, suggesting the skill might need refinement. However, the second email has `e`, `d`, and `c` (no workaround), but lacks `f`. If the correct label for the second email were **P2**, the skill would align.\
- The skill prioritizes urgency (`f`) over deadlines or executives, but the first example's correct label (P3) implies that the presence of `f` and `e` alone may not suffice. This highlights ambiguity in the policy, requiring further data to refine the conditions.\

**Unresolved Alternatives:**\
- If `f` and `e` are sufficient for **P1**, but the first email's correct label is **P3**, this suggests the skill may need to account for additional factors (e.g., customer impact `b` or workaround `c`).\
- The skill assumes `d` and `e` are sufficient for **P1** or **P2**, but the first email's outcome indicates this may not always hold.
