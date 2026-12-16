# L1 Skill Library

## MX03-001

**Target Label:** P2\
**Condition on Public Facts:**\
If **(e OR f)** → **P2**\
Else if **(a AND b AND c)** → **P0**\
Else if **d** → **P1**\
Else → **P3**\

**Predicted Correctness:**\
- **P2** prioritizes executives (e) or explicit urgency (f) over all other factors, resolving conflicts where deadlines (d) or critical failures (a, b, c) co-occur. This aligns with cross_feedback examples where urgency (f) or executives (e) override service failures or deadlines.\
- **P0** applies only when **a, b, c** are true and **e/f** are absent, ensuring critical failures (a, b, c) override deadlines (d) in non-urgent contexts.\
- **P1** addresses deadlines (d) only when **a, b, c** and **e/f** are absent, resolving cases where deadlines are the sole urgency factor.\
- **P3** remains the default for non-urgent, non-critical, and non-deadline scenarios.\

**Uncertainty:**\
The interaction between **e/f** and **a, b, c** is resolved by prioritizing **e/f** over all other conditions. However, ambiguity remains in cases where **a, b, c** and **e/f** coexist, as the revised condition explicitly assigns **P2** to **e/f**. Without further data, the exact priority of **e/f** in scenarios where **a, b, c** are also true remains unresolved, though the revised condition ensures **e/f** takes precedence.

## MX03-002

**Target Label:** P0\
**Condition on Public Facts:**\
If **(e AND f)** is true, then the priority is **P0**. This prioritizes urgent requests from executives (e) with explicit urgency (f), aligning with the task definition's emphasis on immediate action and high-stakes communication.\

**Predicted Correctness:**\
True (the revised rule addresses cross-feedback discrepancies by prioritizing executive-urgent requests (e AND f), while deferring service failures (a), deadlines (d), and workaround availability (c) to lower tiers as per the task definition).\

**Uncertainty:**\
The rule assumes that executive-urgent requests (e AND f) are the sole trigger for P0, which aligns with cross-feedback examples where such cases were correctly labeled as P0. However, unobserved factors (e.g., severity of service failure) or feedback misclassification could still affect accuracy. The rule remains consistent with the task definition's ordered evaluation of conditions.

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

**Revised Skill:**\
**Target Label:** P0\
**Condition:** If `(e OR (f AND NOT usual_schedule_request))` is true, then the priority is **P0**.\

**Predicted Correctness:**\
- **In-Bucket Examples:** All three cases meet the condition (e is true in all, and f is explicitly stated in all).\
- **Cross-Feedback Counterexamples:**\
  - When `e` is true but `f` is false (due to a request to follow the usual schedule), the rule correctly excludes P0.\
  - When `f` is true but the email includes a request to follow the usual schedule, `f` is invalidated, and the priority defaults to lower tiers (e.g., P1 or P3).\

**Uncertainty:**\
- The presence of a deadline (`d`) or customer impact (`b`) is not explicitly addressed in the condition, leaving ambiguity in cases where these factors might override `e` or `f`.\
- The exact interpretation of "usual schedule request" is not part of the defined facts, so its exclusion from the condition introduces potential edge cases.\

**Key Adjustment:**\
The original rule (`e OR f → P0`) was flawed because it did not account for scenarios where `f` (explicit urgency) is negated by a request to follow the usual schedule. The revised condition explicitly excludes such cases, aligning with the cross-feedback examples where `f` was invalidated. However, the absence of a defined fact for "usual schedule request" leaves some uncertainty in edge cases.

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

**Revised Skill:**\
The priority is **P0** if the email states a deadline (d) **and** the customer's business is affected (b). If the sender explicitly asks for urgent or immediate action (f), prioritize **P0**. Otherwise, if the sender is an executive (e) **and** there is no deadline (¬d) **and** no customer impact (¬b), prioritize **P2**. If the service has failed (a) **and** no workaround is available (c), prioritize **P1**. Otherwise, default to **P3**.\

**Target Label:** P2\
**Condition on Public Facts:** (e ∧ ¬d ∧ ¬b)\
**Predicted Correctness:** True\

**Explanation:**\
The in_bucket records validate that when an executive (e) submits an email with no deadline (¬d) and no customer impact (¬b), **P2** is correct. However, cross-feedback highlights that deadlines (d), customer impact (b), or urgent requests (f) override this condition. The revised rule explicitly prioritizes **P0** for (d ∧ b) and (f), ensuring these edge cases are addressed. While the target label **P2** aligns with the in_bucket example, cross-feedback reveals inconsistencies when (d), (b), or (f) co-occur with (e ∧ ¬d ∧ ¬b). The predicted correctness of **True** reflects the rule’s validity for the in_bucket case, but uncertainties remain in scenarios involving overlapping conditions.

## MX03-008

The skill is: If the customer's business is affected (b) and a deadline is stated (d), and the sender is not an executive (e), and no workaround is available (c), then the priority is P3. This condition captures the commonalities in both examples: the customer's business is blocked (b), a deadline exists (d), the sender is not an executive (e), and no workaround is available (c). These factors collectively indicate a moderate urgency that does not meet the criteria for higher priorities (P0, P1, P2) due to the absence of service failure (a), explicit urgency (f), or executive involvement (e). The default P3 is applied when these conditions are met, as neither higher-priority conditions (e.g., service failure, urgent requests) nor the sender's role override the baseline urgency.
