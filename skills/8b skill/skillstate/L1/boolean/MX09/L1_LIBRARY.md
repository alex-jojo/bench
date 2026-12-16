# L1 Skill Library

## MX09-001

The email was incorrectly labeled as P0 despite containing an explicit urgent request (f) and a workaround (c is false). This suggests that the presence of a workaround (c) can override the urgency (f) in determining priority. The skill should prioritize scenarios where a workaround exists, even if urgency is stated, as the workaround reduces the need for immediate action.\

**Skill:**\
If the sender explicitly requests urgent action (f) and a workaround is available (c is false), the priority is not P0. Instead, the urgency is mitigated by the availability of a workaround, leading to a lower priority (e.g., P1 or P2).\

**Testable Condition:**\
If (f is true AND c is false), then the priority is not P0.\

This rule accounts for the email's incorrect P0 label by recognizing that a workaround (c) negates the urgency (f) in determining the priority.

## MX09-002

The skill is: If the email does not report a service failure (¬a), the customer's business is affected but a workaround exists (b ∧ ¬c), and there is no stated deadline (¬d), then the priority is P3. This condition captures the scenario where none of the P0-triggering factors are met, and the default P3 applies. The original submission (P1) was incorrect because the email met none of the P0 conditions, necessitating the default priority.

## MX09-003

The reusable skill is a rule that prioritizes emails based on the presence of specific conditions in order. The priority is determined as follows:\
- **P0** if the email reports a service failure (fact **a**).\
- **P1** if the customer's business is affected (**b**) and no workaround is available (**c**).\
- **P2** if there is a stated deadline (**d**), the sender is an executive (**e**), or the sender explicitly requests urgent action (**f**).\
- **P3** as the default if none of the above conditions are met.\

This rule ensures higher urgency for service failures, blocked customer work with no workaround, and deadlines/urgent requests, while defaulting to P3 for non-critical issues. Counterexamples (e.g., emails with deadlines but no other conditions) are handled by prioritizing the earliest applicable condition.

## MX09-004

The reusable skill is: **If the email reports a service failure (a), has a deadline (d), is from an executive (e), or explicitly requests urgent action (f), assign P0.** This condition captures the priority logic from the examples where P0 was correct. The presence of any of these factors overrides lower-priority conditions, ensuring urgent service issues, executive involvement, or deadlines trigger the highest priority. Other cases default to P3 unless intermediate conditions (like customer impact or no workaround) apply.

## MX09-005

The skill is to prioritize tickets where the customer's work is blocked (b) and a deadline is explicitly stated (d), assigning **P1**. This condition captures both examples, where the customer's business is affected and a deadline exists, regardless of other factors like urgency (f) or sender role (e). The presence of b and d directly triggers P1, as these conditions indicate critical customer impact and time constraints, overriding lower-priority factors.

**Testable Condition**: If (b AND d) is true, then the priority is **P1**.\
**Rationale**: Both examples share b (blocked work) and d (deadline), which together signal urgent customer impact and time sensitivity, warranting P1. Other factors (e.g., urgency, executive sender) do not override this combination in the given cases.

## MX09-006

The reusable skill is: **If the sender is an executive (e) and the email explicitly requests urgent action (f), prioritize as P2.**\

**Testable Condition:**\
If (e AND f) is true, then the priority is P2.\

**Rationale:**\
All three emails share the presence of an executive sender (e) and an explicit urgent request (f). Despite variations in deadlines (d) or other factors, the consistent label P2 suggests that the combination of executive authority (e) and urgency (f) overrides other conditions. This aligns with the observed pattern where these two facts together trigger P2, even when other conditions (like deadlines) might typically suggest higher priority. The skill captures the prioritization of urgent executive-driven requests, ensuring responsiveness without overruling the urgency explicitly stated.

## MX09-007

The reusable skill is to prioritize emails where the sender is an executive (e) and there is no explicit urgent request (f is false), or when the customer's business is unaffected (b is false) despite a service failure (a). This leads to the default priority P3.

**Testable Condition**:\
If the sender is an executive (e) AND (the customer's business is unaffected (b) OR there is no explicit urgent request (f is false)), then the priority is P3. Otherwise, evaluate other conditions.\

**Skill**:\
When the sender is an executive (e) and the email lacks an explicit urgent request (f) or the customer's work is unaffected (b), default to P3 unless other urgent conditions (like service failure with impact) override it.
