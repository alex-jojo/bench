# L1 Skill Library

## MX10-001

The skill is a prioritization rule that assigns P0 if an executive (e) explicitly requests urgent action (f) or a service failure (a) with a deadline (d). If neither applies, it checks for business impact (b) and workaround availability (c) to assign P1 or P2. If none of these conditions are met, the default priority is P3. This rule ensures higher urgency for executive-driven issues with deadlines or critical service failures, while defaulting to lower priority for non-urgent, non-impactful cases.

**Testable Condition:**\
If (e AND f) OR (a AND d) → P0;\
Else if (b AND f) → P1;\
Else if (c AND d) → P2;\
Else → P3.\

This rule avoids over-prioritizing emails from executives without urgent requests or deadlines, ensuring P0 is reserved for cases where urgency is explicitly tied to service failure or deadlines.

## MX10-002

The skill is to prioritize emails based on the presence of a service failure (a), lack of workaround (c), or deadline (d), which trigger **P0**. If these are absent but the sender is an executive (e) or explicitly requests urgent action (f), assign **P1**. Otherwise, default to **P3**. This rule aligns with the examples where urgent requests (f) and service failures (a) override other factors, ensuring critical issues are prioritized.\

**Testable Condition**:\
If **(a OR c OR d)** is true → **P0**.\
Else if **(e OR f)** is true → **P1**.\
Else → **P3**.\

This rule ensures that service failures, deadlines, or no workarounds (a/c/d) take precedence over urgency (f) or executive involvement (e), as seen in the examples where both emails met **a/c/d** (first email: c; second: a/c/d), leading to **P0** despite f being false in the second case.

## MX10-003

The skill is a rule that prioritizes emails with urgent requests (f), executive senders (e), service failures (a), or customer impact (b) as **P0**, and emails with deadlines (d) or no workaround (c) as **P1**. If none of these apply, the default is **P3**. This rule aligns with the examples where all four emails had at least one of a, b, e, or f true, leading to **P0**. The key is that **any urgent request (f)** or **executive sender (e)** triggers **P0**, overriding other conditions.

**Testable condition**:\
If `(a OR b OR e OR f)` is true, assign **P0**.\
Else, if `(c OR d)` is true, assign **P1**.\
Else, assign **P3**.\

This rule ensures urgent or executive-related issues (f/e) are prioritized over deadlines or workarounds (d/c), aligning with the examples where all four emails were incorrectly labeled **P2** but should have been **P0**.

## MX10-004

The reusable skill is to prioritize **P0** when **(a AND b) OR (c AND d) OR e** is true. If none of these conditions apply, check **(a AND d) OR (f AND e)** for **P1**, then **(b AND d) OR (a AND f)** for **P2**, and default to **P3** otherwise. This rule aligns with the observed cases where service failures (a) with executive involvement (e) or deadlines (d) triggered urgent prioritization despite customer impact (b) being false. The third email’s explicit urgency (f) also overrides lower-priority factors.

## MX10-005

The reusable skill is to prioritize emails as **P0** if any of the following conditions are met:\
- The sender explicitly requests urgent or immediate action (**f**),\
- A deadline is stated in the email (**d**), or\
- A service failure is reported (**a**).\

This rule ensures that urgent requests, deadlines, or service failures are prioritized as P0, aligning with the observed correct labels in the examples. The conditions are evaluated in the order of **f → d → a**, with the first true condition determining the priority. If none are true, the default **P3** applies.\

**Skill:**\
If **f** (urgent request) is true → **P0**.\
Else if **d** (deadline) is true → **P0**.\
Else if **a** (service failure) is true → **P0**.\
Else → **P3**.\

This rule captures the observed pattern where all three examples were correctly labeled **P0** due to **f**, **d**, or **a** being true.

## MX10-006

The reusable skill is: **If the email reports a service failure (a) and the customer's business is affected (b), then the priority is P1, unless a deadline (d), executive sender (e), or urgent request (f) is explicitly stated.** This condition prioritizes cases where critical service issues block customer operations (a and b) but lack immediate urgency (no d, e, or f), aligning with the example where P1 was correctly assigned despite no workaround (c) or deadline. The rule excludes higher priorities (P0) when no urgent factors are present, ensuring P1 is reserved for significant but non-critical disruptions.

## MX10-007

The skill determines the priority based on the sender's urgency and executive status. If the sender is an executive (e) or explicitly requests urgent action (f), the priority is **P2**. This rule aligns with the observed cases where all three emails had executives (e) and/or urgent requests (f), resulting in **P2**. Other conditions (e.g., service failure, customer impact, deadlines) are secondary and do not override this priority.

**Skill:**\
If the sender is an executive (e) **or** explicitly asks for urgent action (f), assign **P2**. Otherwise, evaluate lower-priority conditions.\
**Testable Condition:**\
If (e OR f) is true, then the priority is **P2**.\
**Rejection:**\
This rule excludes **P0**, **P1**, and **P3** for cases where (e OR f) is true.

## MX10-008

The reusable skill identifies that **a deadline (d) overrides all other factors** in determining priority. If a deadline is explicitly stated (e.g., "delivery must be completed by 09:00 on November 10"), the priority is **P2**, regardless of urgency, service failure, or customer impact. This rule aligns with the third email, which has a deadline and is prioritized higher than the first two emails with urgent requests but no deadlines.

**Skill Rule:**\
If the email explicitly states a deadline (d), assign **P2**. Otherwise, prioritize based on urgency (f) or criticality (a/b/c). Default to **P3** if none apply.\

**Testable Condition:**\
If `d` is true, then the priority is **P2**.\
This excludes P0, P1, and P3 for cases with deadlines, ensuring deadlines take precedence over other factors.
