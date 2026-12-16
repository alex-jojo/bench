# L1 Skill Library

## MX03-001

The skill is determined by prioritizing urgency based on the presence of critical service failure, customer impact, and explicit urgency. The priority is assigned as follows:

**Testable Condition:**\
If **(a AND b) AND c** → **P0**\
Else if **d** → **P1**\
Else if **e OR f** → **P2**\
Else → **P3**\

**Reasoning:**\
- **P0** is triggered by service failure (a), customer impact (b), and no workaround (c), which aligns with the first two emails (both had a, b, c, and f). However, the correct label for these emails is false, suggesting the rule might need refinement (e.g., adding deadline checks).\
- **P1** prioritizes deadlines (d), as seen in the second email, which had a deadline but no executive sender.\
- **P2** addresses executive involvement (e) or explicit urgency (f), as in the third email (e true, f false).\
- **P3** is the default for cases lacking critical urgency factors.\

This condition balances service impact, customer disruption, and urgency signals to prioritize tickets effectively.

## MX03-002

The reusable skill is: **If the email reports a service failure (a) or includes an executive sender (e) and an urgent request (f), prioritize P0.**\

**Testable Condition:**\
If **(a OR (e AND f))** is true, then the priority is **P0**. This captures cases where a service failure (a) or a combination of an executive sender (e) and urgent request (f) indicates critical urgency, overriding other factors like deadlines (d) or workaround availability (c). The example email satisfies **(a AND f)**, triggering **P0**, which was incorrectly labeled as P1 in the submission. This rule ensures high-priority escalation for service outages or executive-impacted urgent requests, aligning with the observed need to prioritize such cases over deadlines or standard workflows.

## MX03-003

The reusable skill is: If the email contains a deadline (d) and an urgent request (f), or the customer's business is affected (b) and no workaround (c), or the sender is an executive (e) and an urgent request (f), then the priority is **P0**. Otherwise, if the email reports a service failure (a) and no workaround (c), or the customer's business is affected (b) and a deadline (d), or the sender is an executive (e) and a deadline (d), then the priority is **P1**. If the email reports a service failure (a) and a deadline (d), or the customer's business is affected (b) and no workaround (c), or the sender is an executive (e) and a deadline (d), then the priority is **P2**. The default is **P3** if none of the above conditions apply.

This skill prioritizes urgency based on explicit deadlines, urgent requests, and critical impacts, ensuring higher-priority cases (P0) are addressed immediately.

## MX03-004

The reusable skill is to prioritize emails based on the presence of critical conditions in the following order:\
1. **P0** if the email reports a service failure (**a**), the customer's business is affected (**b**), or explicitly requests urgent/immediate action (**f**).\
2. **P1** if the email indicates no workaround (**c**), includes a deadline (**d**), or the sender is an executive (**e**).\
3. **P3** as the default if none of the above conditions apply.\

This rule ensures that service failures, customer impact, and urgency (f) take precedence, followed by deadlines, no workarounds, and executive involvement, with P3 reserved for non-critical cases.\

**Testable Condition**:\
If **(a OR b OR f)** is true → **P0**\
Else if **(c OR d OR e)** is true → **P1**\
Else → **P3**\

This skill aligns with the observed examples: the second email (service failure, executive sender, urgent request) triggers **P0**, while the first email (no workaround, deadline) triggers **P1** (correcting the submitted **P3**).

## MX03-005

The reusable skill is: **If the sender is an executive (e) or the email explicitly requests urgent/immediate action (f), assign P0 priority.** This rule captures the critical cases where executive involvement or explicit urgency overrides other factors, ensuring P0 is prioritized in all three examples.

**Testable condition:**\
If `(e OR f)` is true, then the priority is **P0**.\
This condition aligns with the three observed cases, where all three emails met either `e` (executive sender) or `f` (urgent request), triggering P0 despite other variables (e.g., service status, deadlines). The rule excludes lower priorities (P1-P3) by prioritizing executive urgency or explicit urgency as the highest priority.

## MX03-006

The reusable skill is to prioritize emails with **any of the following conditions**:\
- A stated deadline (d),\
- An executive sender (e),\
- An explicit urgent request (f).\

This rule assigns **P1** when **d OR e OR f** is true. If none of these apply, check for **a (service failure)** or **b AND c (customer impact without workaround)** for **P0**, otherwise default to **P3**.\

**Testable Condition**:\
If (d OR e OR f) is true, then the priority is **P1**. Otherwise, evaluate higher-priority conditions (a, b, c) before defaulting to **P3**.\

This aligns with the examples, where all three emails triggered **P1** due to deadlines (d), urgency (f), or executive status (e).

## MX03-007

**Skill:**\
If the email states a deadline (d) **and** the customer's business is affected (b), prioritize as **P0**.\
Otherwise, if the sender is an executive (e) **and** there is no deadline (¬d) **and** no customer impact (¬b), prioritize as **P2**.\
Otherwise, if the service has failed (a) **and** no workaround is available (c), prioritize as **P1**.\
Otherwise, default to **P3**.\

**Testable Condition:**\
The priority is **P0** if (b ∧ d) is true; **P2** if (e ∧ ¬d ∧ ¬b) is true; **P1** if (a ∧ c) is true; and **P3** otherwise.\

This rule aligns with the examples:\
- The second email triggered **P0** due to (b ∧ d).\
- The first email triggered **P2** due to (e ∧ ¬d ∧ ¬b).\
- Other cases fall into **P1** (a ∧ c) or **P3** (no matching conditions).

## MX03-008

The skill is: If the customer's business is affected (b) and a deadline is stated (d), and the sender is not an executive (e), and no workaround is available (c), then the priority is P3. This condition captures the commonalities in both examples: the customer's business is blocked (b), a deadline exists (d), the sender is not an executive (e), and no workaround is available (c). These factors collectively indicate a moderate urgency that does not meet the criteria for higher priorities (P0, P1, P2) due to the absence of service failure (a), explicit urgency (f), or executive involvement (e). The default P3 is applied when these conditions are met, as neither higher-priority conditions (e.g., service failure, urgent requests) nor the sender's role override the baseline urgency.
