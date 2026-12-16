# L1 Skill Library

## MX11-001

The reusable skill determines priority based on the interplay of service failure, customer impact, urgency, and sender authority. The key condition is: **If the email reports a service failure (a) and the customer's business is affected (b), or there is no workaround (c) with a deadline (d), then assign P0. If the sender is an executive (e) and explicitly requests urgent action (f), assign P1. If a deadline (d) exists and the sender is an executive (e), assign P2. Otherwise, default to P3.**\

**Testable Condition**:\
If (a AND b) OR (c AND d) → P0\
Else if (e AND f) → P1\
Else if (d AND e) → P2\
Else → P3\

This rule prioritizes critical failures and deadlines first, then escalates urgency from executives, and defaults to lower priority for non-urgent issues. Counterexamples like the third email (service failure, deadline, and urgency) would trigger P0, but the synthetic data labels it as incorrect, suggesting the rule might need refinement to exclude cases where deadlines are met but impacts are mitigated (e.g., workarounds exist).

## MX11-002

**Revised Skill**\
**Target Label**: P2\
**Condition**:\
If `(e AND b)` → **P2**\
Else if `(e AND f)` → **P2**\
Else if `(a OR f OR d)` → **P0**\
Else → **P3**\

**Predicted Correctness**:\
- **P2** is assigned when the sender is an executive (e) and the customer's business is affected (b), or when the sender is an executive (e) and the email explicitly requests urgent action (f).\
- **P0** is reserved for emails with service failures (a), urgent requests (f), or deadlines (d) when no executive-business impact (e AND b) or executive-urgent (e AND f) is present.\
- **P3** is the default for non-urgent, non-executive, and non-deadline cases without business impact.\

**Uncertainty**:\
- The condition `(e AND f)` introduces ambiguity, as urgent requests from executives (even without business impact) may require higher priority in some contexts.\
- The original rule prioritized `(e AND b)` over `(a OR f OR d)`, but cross-feedback examples show that `(e AND f)` can independently justify P2, requiring explicit handling.\

**Rationale**:\
The revised condition addresses contradictions in cross-feedback by explicitly prioritizing executive-urgent (e AND f) cases as P2, aligning with observed scenarios where executives demanded urgent action without business impact. This adjustment ensures consistency with examples where P2 was correct despite lacking service failure (a) or business impact (b). However, the interplay between `(e AND f)` and other factors remains uncertain, leaving some edge cases unobserved.

## MX11-003

The reusable skill is to prioritize emails based on the presence of critical urgency factors. The priority is determined by the following ordered conditions:\
1. **P0 (Most Urgent):** If the email reports a service failure (a) **OR** explicitly requests urgent action (f).\
2. **P1:** If the customer's business is affected (b) **AND** no workaround is available (c).\
3. **P2:** If a deadline (d) is stated **OR** the sender is an executive (e).\
4. **Default (P3):** If none of the above conditions are met.\

This rule prioritizes service failures and urgent requests first, followed by critical business impacts without workarounds, then deadlines or executives, and finally defaults to P3 for non-urgent, non-critical issues. The three emails in the example align with this logic:\
- **Email 1:** Urgent request (f) → **P0**.\
- **Email 2:** Service failure (a) → **P0**.\
- **Email 3:** Customer impact (b) + no workaround (c) → **P1**.\

The submitted label **P2** was incorrect, confirming that the correct priority for these cases is **P0 or P1**, not P2.

## MX11-004

The skill is: If the email states a deadline (d) and the sender is an executive (e), then the priority is P0. This condition captures scenarios where a high-level stakeholder (executive) imposes a specific deadline, signaling urgency that overrides typical scheduling norms. The example email meets both criteria (deadline for November 10 and sender as COO), yet was incorrectly labeled P3, highlighting the need to prioritize such cases as P0.

**Testable Condition:**\
If (d AND e) is true, then the priority is P0.\
This rule ensures deadlines set by executives are prioritized as P0, even if other factors (like a workaround) suggest lower urgency. The example’s incorrect P3 label underscores the necessity of this rule to override defaults in executive-driven deadlines.

## MX11-005

The skill is: **If the sender is an executive (e), or there is a stated deadline (d), or the email explicitly requests urgent action (f), then assign P0. Otherwise, default to P3.**\

This rule prioritizes emails from executives, those with deadlines, or urgent requests (even if deadlines are not explicitly urgent) as P0, aligning with the examples where all three emails were labeled P0 despite varying conditions. The default (P3) applies only when none of these factors are present.

## MX11-006

The skill is: **If the email reports a service failure (a) or the customer's business is affected (b), prioritize P0. If no workaround (c) or a deadline (d) is stated, prioritize P1. If the sender is an executive (e) or explicitly requests urgent action (f), prioritize P2. Otherwise, default to P3.** This rule prioritizes urgency based on the presence of service failure, business impact, or deadline, followed by urgency signals like executive involvement or explicit urgency. The example email meets the P1 condition via "no workaround" (c) before reaching P2 (f), aligning with the correct label.

## MX11-007

The reusable skill is to prioritize emails based on the presence of a deadline (d), followed by critical service issues (a, b, c), then executive urgency (e and f), with a default of P3. A testable condition is: **If d is true, assign P0. Else, if a, b, and c are all true, assign P2. Else, if e and f are both true, assign P2. Otherwise, default to P3.** This rule aligns with the observed cases: the third email’s deadline (d) triggers P0, while the first two emails’ combinations of service failure (a, b, c) or executive urgency (e, f) trigger P2. The default (P3) applies when none of these conditions are met.

## MX11-008

The skill derived from the provided trajectories indicates that **the presence of a deadline (d) or an executive sender (e) is the primary determinant for higher priority (P0-P2), while the absence of these factors, combined with urgent requests (f), leads to the default P3**. However, the examples show that even with urgent requests (f) and customer impact (b), the priority defaults to P3. This suggests that the conditions prioritize **explicit deadlines (d)** and **executive involvement (e)** over urgency (f) or customer impact (b).

**Testable Condition:**\
If **no deadline (¬d)** and **no executive sender (¬e)**, and **urgent request (f)** is present, then the priority is **P3**. This aligns with the examples where urgent requests (f) are not sufficient to override the absence of deadlines or executive involvement.\

**Skill Statement:**\
When an email lacks a stated deadline (d), does not originate from an executive (e), and includes an urgent request (f), prioritize as **P3**. This rule excludes urgent requests from triggering higher priority unless paired with deadlines or executive involvement.
