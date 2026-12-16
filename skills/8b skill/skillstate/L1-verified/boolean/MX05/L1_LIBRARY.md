# L1 Skill Library

## MX05-001

**Revised Skill:**\
The target label is **P0** when **(a AND b) OR (d AND f AND NOT c)**. If this condition is not met, evaluate the next criteria. If **(a OR b) OR (c AND d)** is true, assign **P1**. If **e AND (a OR b)** is true, assign **P2**. Default to **P3**.\

**Condition Logic:**\
1. **P0**: (a AND b) OR (d AND f AND NOT c)\
   - Prioritize critical service failures (a) with customer impact (b) or deadlines (d) with urgent requests (f) **without** a workaround (NOT c).\
2. **P1**: (a OR b) OR (c AND d)\
   - Address service issues (a), customer impact (b), or deadlines (d) with a workaround (c).\
3. **P2**: e AND (a OR b)\
   - Executive (e) involvement with service issues (a) or customer impact (b).\
4. **P3**: Default for all other cases.\

**Predicted Correctness:**\
- The revised rule aligns with cross-feedback examples where **(d AND f AND NOT c)** (deadline, urgent request, no workaround) or **(a AND b)** (service failure + customer impact) triggers P0.\
- It avoids over-prioritizing cases with **(d AND f)** alone (e.g., cross-feedback example with P3) by requiring **NOT c** (no workaround) for urgency.\
- Uncertainty remains for cases where **(a OR b)** is true but no deadline or executive involvement, as the priority may depend on unobserved factors.\

**Uncertainty:**\
- Cases with **(a OR b)** but no deadline or executive involvement (e.g., in_bucket examples) may require further analysis to determine if P1 or P3 is appropriate.

## MX05-002

The revised skill prioritizes **P0** when **(a and b and (d or f)) and not c**, **(d and e and (a or f)) and not c**, or **f and not c**. This ensures that urgency (f) or critical business impact (a and b) with a deadline (d) or executive involvement (e) triggers P0 **only if no workaround (c) exists**. The target label is **P0**, with the condition:\
**If (a and b and (d or f) and not c) or (d and e and (a or f) and not c) or (f and not c), then P0.**\
Predicted correctness: **True** for cases meeting the revised condition, **False** for counterexamples where conditions are met but the correct label is lower (e.g., P1/P3). Remaining uncertainty exists for cases with ambiguous deadlines, missing data, or overlapping conditions (e.g., c being true but not explicitly stated).\

**Key adjustments**:\
1. **Excludes cases with a workaround (c)**: The original skill omitted c, leading to incorrect P0 labels in counterexamples (e.g., emails with c and d/f but no a/b).\
2. **Tightens urgency (f) requirements**: Urgency alone (f) is insufficient unless combined with a deadline (d) or business impact (a and b), and c is false.\
3. **Clarifies executive (e) role**: Executive involvement (e) only elevates priority if paired with a deadline (d) and a/b, and c is false.\

**Uncertainty**: Cases where c is ambiguous (e.g., "no workaround available" vs. "workaround exists") or deadlines are unclear remain unresolved.

## MX05-003

**Revised Skill:**\
The priority is determined by evaluating the email's facts in sequence, prioritizing urgency based on critical factors. If the email states a deadline (d) or explicitly asks for urgent/immediate action (f), it is P1. If the email reports a service failure (a), customer impact (b), and no workaround (c), it is P0. If the sender is an executive (e), it is P2. Otherwise, default to P3. This rule prioritizes deadlines or urgency first, followed by critical failures with no workaround, then executives, and finally P3.\

**Target Label:** P1\
**Condition on Public Facts:**\
If (d OR f) → P1.\
Else if (a AND b AND c) → P0.\
Else if (e) → P2.\
Else → P3.\

**Predicted Correctness:**\
The revised rule aligns with cross-feedback examples where deadlines (d) or urgent requests (f) override service failures (a, b, c). It resolves contradictions by prioritizing d/f first, ensuring correct labels for cases where deadlines or urgency are explicit. Remaining uncertainty exists for cases where multiple conditions overlap (e.g., e and d), but the rule explicitly prioritizes d/f over a, b, c.

## MX05-004

The reusable skill is to prioritize emails based on the presence of urgent requests (f) first, followed by executive involvement (e) or deadlines (d), then service failures (a), business impact (b), or no workaround (c). If none apply, default to P3.\

**Skill:**\
If the email explicitly requests urgent or immediate action (f), assign **P0**. Otherwise, if the sender is an executive (e) or a deadline is stated (d), assign **P1**. If the service is failing (a), customer’s business is affected (b), or no workaround exists (c), assign **P2**. If none of these conditions are met, default to **P3**.\

**Testable Condition:**\
The priority is determined by the first true condition in this order:\
1. **f** (urgent/immediate action) → **P0**\
2. **e** (executive) **OR** **d** (deadline) → **P1**\
3. **a** **OR** **b** **OR** **c** (service failure, business impact, no workaround) → **P2**\
4. Default → **P3**\

This rule prioritizes urgency, executive involvement, deadlines, and critical issues over less severe factors.

## MX05-005

The reusable skill is: **Assign P0 if the email reports a service failure (a) and includes a stated deadline (d), regardless of whether the customer's business is affected (b) or a workaround is available (c).** This rule prioritizes urgency when both a critical service issue and an explicit deadline are present, ensuring immediate attention to prevent missed commitments.

**Testable condition:** If `a` (service failure) is true **and** `d` (deadline) is true, then the priority is **P0**. This overrides other factors like customer impact (b) or workaround availability (c), as the combination of a failure and a deadline signals high urgency.

## MX05-006

The revised skill prioritizes emails based on the following conditions:\
**Target Label: P1**\
**Condition:** If the email states a deadline (d), the sender is an executive (e), or explicitly requests urgent/immediate action (f), **and** the email does not meet the P0 criteria (a and b).\

**Predicted Correctness:** True (the rule aligns with in_bucket examples and avoids over-prioritizing P0 in cases where urgency or deadlines outweigh service failure impact).\

**Uncertainty:** The original rule's P0 condition (a and b) may still apply in some cases, but cross_feedback examples suggest that urgency (f) or deadlines (d) should override P0 even when a and b are true. The revised rule clarifies that P1 takes precedence over P0 when urgency or deadlines are present, ensuring higher priority for time-sensitive issues.\

**Key Adjustments:**\
1. **P0** remains for service failure (a) **and** customer impact (b).\
2. **P1** is triggered by **d, e, or f**, even if a and b are true (e.g., a deadline overrides service failure impact).\
3. **P2** applies only if no workaround (c) is available and no higher priority conditions are met.\
4. **P3** is the default for all other cases.\

This revision resolves conflicts in cross_feedback examples where urgency or deadlines were critical despite service failures without customer impact.

## MX05-007

**Revised Skill:**\
The priority is determined by the presence of a deadline (d), service failure (a), customer impact (b), or no workaround (c) in that order. If these are absent, check for executive authority (e) or urgent requests (f). If none apply, default to P3.\

**Target Label:** P0, P1, P2, or P3 based on conditions.\
**Condition:**\
If **d** → P1.\
Else if **(a OR b OR c)** → P0.\
Else if **(e OR f)** → P2.\
Else → P3.\

**Predicted Correctness:**\
- For emails with a deadline (d), P1 is correct.\
- For emails with service failure (a), customer impact (b), or no workaround (c) **but no d**, P0 is correct.\
- For emails with executives (e) or urgent requests (f) **but no d/a/b/c**, P2 is correct.\
- Otherwise, P3 is correct.\

**Uncertainty:**\
Cases where deadlines (d) and a/b/c overlap remain unresolved. The revised rule prioritizes deadlines over a/b/c, but overlapping conditions (e.g., d and a/b/c) require further clarification.\

**Key Adjustments:**\
- The original rule incorrectly prioritized a/b/c over deadlines (d). Cross-feedback revealed that deadlines (d) should take precedence in cases of overlap.\
- Predicted correctness now aligns with cross-feedback examples, where deadlines (d) override a/b/c.\
- Uncertainty persists for overlapping conditions (e.g., d and a/b/c), as the correct priority for such cases is not explicitly defined in the data.

## MX05-008

**Revised Skill:**\
The target label is **P0**, **P1**, or **P3** based on the following priority rules:\
1. **Service failure (a)** always triggers **P0**, overriding all other conditions.\
2. If **no service failure (¬a)** but a **deadline (d)** exists, assign **P1**.\
3. If **no service failure (¬a)**, **no deadline (¬d)**, and the sender is an **executive (e)** with the customer's business **affected (b)** but **no urgent request (¬f)**, assign **P3**.\
4. Default to **P3** otherwise.\

**Condition:**\
- **If (a)** → **P0**\
- **Else if (d)** → **P1**\
- **Else if (e AND b AND NOT f AND NOT d)** → **P3**\
- **Else** → **P3**\

**Predicted Correctness:**\
True for in_bucket cases and consistent with cross-feedback examples. The rule prioritizes **service failure (a)** as the highest priority (P0), ensuring it overrides deadlines (d) and executive reports (e). Uncertainty remains about how **deadline (d)** interacts with **service failure (a)** when both are present, but the revised rule explicitly prioritizes **a**.\

**Target Label:** P0, P1, or P3 (determined by conditions)\
**Condition:**\
- **(a)** → **P0**\
- **(d)** → **P1**\
- **(e AND b AND NOT f AND NOT d)** → **P3**\
- **Default** → **P3**\
**Predicted Correctness:** True (aligns with in_bucket and cross-feedback examples).
