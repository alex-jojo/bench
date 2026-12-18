# L1 Skill Library

## MX12-001

The skill is to assign **P1** if the customer's business is affected (b) and any of the following is true: urgent request (f), deadline (d), or sender is an executive (e). Otherwise, default to **P3**. This condition captures the critical factors of business impact and urgency/leadership involvement, which outweigh the absence of service failure (a) or workaround availability (c). The examples align with this rule: both cases meet (b AND (f/d/e)), but the submitted **P0** was incorrect, confirming the correct priority is **P1**.

**Testable Condition**:\
If (b AND (f OR d OR e)) → **P1**\
Else → **P3**

## MX12-002

**Target Label:** P0\
**Condition:** `(f OR (d AND NOT c)) → P0`\
**Predicted Correctness:** True\

**Explanation:**\
The condition prioritizes urgency (`f`) and deadlines (`d`) without workarounds (`NOT c`). Urgency (`f`) takes precedence over deadlines, ensuring P0 is assigned if explicitly requested. Deadlines are only considered for P0 when no workaround exists.\

**Uncertainty:**\
- **Deadline-Workaround Interaction:** Counterexamples show deadlines with workarounds (e.g., `d` and `c`) may still require urgent action, but the rule assumes `c` invalidates `d` for P0.\
- **Executive Override:** Executives (`e`) are tied to P3 only when urgency/deadlines are absent. However, the rule does not explicitly address executives overriding urgency, leaving ambiguity in cases where `e` and `f` coexist.\

**Key Adjustments:**\
1. **Urgency (`f`) Always Overrides Deadlines (`d`)**: If `f` is true, P0 is assigned regardless of `d` or `c`.\
2. **Deadlines Require No Workaround (`NOT c`)**: `d` alone does not trigger P0 unless `c` is false.\
3. **Executives (`e`) and P3**: `e` is only linked to P3 when `f`/`d` are absent and `c` is true.\

**Revised Rule Logic:**\
- **P0**: `f` is true OR (`d` is true AND `c` is false).\
- **P1**: `a` (service failure) OR `b` (business impact), but only if `f`/`d` are absent.\
- **P3**: `e` is true, `f`/`d` are absent, and `c` is true.\
- **Default (P2)**: All other cases.\

**Counterexample Handling:**\
The rule aligns with observed counterexamples by ensuring urgency overrides deadlines and workarounds. However, cases where executives (`e`) and urgency (`f`) coexist remain ambiguous, requiring further clarification.

## MX12-003

The revised skill prioritizes emails based on the presence of service failure and customer impact first, followed by deadlines, urgent requests, and executive senders. The conditions ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.

**Target Label:** P1\
**Condition:**\
1. **(a AND b)** → **P0** (Service failure and customer impact)\
2. **(d OR c)** → **P1** (Deadline or no workaround)\
3. **(f OR e)** → **P2** (Urgent request or executive sender)\
**Default:** **P3** (No conditions met)\

**Predicted Correctness:**\
- Emails with service failure (a) and customer impact (b) are **P0**.\
- Emails with deadlines (d) or no workaround (c) are **P1**.\
- Emails with urgent requests (f) or executive senders (e) are **P2**.\
- All other cases default to **P3**.\

This structure aligns with cross-feedback examples where deadlines (d) and no workaround (c) were incorrectly labeled as P0 or P2, but the revised conditions now prioritize service failure (a) and customer impact (b) first, ensuring deadlines are only P1 if unrelated to customer harm.

## MX12-004

**Revised Skill:**\
The priority is determined by the following conditions evaluated in order:\
1. **If the email states a deadline (d) and no workaround exists (c), and the service is failing (a) or the customer's business is affected (b)**, the priority is **P0**.\
2. **If the sender is an executive (e)**, the priority is **P1**.\
3. **If the service is failing (a) and the customer's business is affected (b), or no workaround exists (c)**, the priority is **P0**.\
4. **Default**: **P3**.\

**Target Label**: P0\
**Condition**: If **(d AND c AND (a OR b))** is true, then **P0**.\
**Predicted Correctness**: True (the revised rule aligns with counterexamples where deadlines and no workarounds required P0 only when service failures or customer impacts were present, while executives (e) and service failures (a/b) are prioritized appropriately).\

**Rationale**:\
- The original rule incorrectly prioritized deadlines and no workarounds (d AND c) alone for P0, leading to misclassifications (e.g., cross_feedback cases where d and c were present but correct labels were P3).\
- The revised condition ensures P0 is only assigned when **d AND c** are combined with **a OR b**, aligning with the observed necessity of service failures or customer impacts to justify urgent action.\
- Executives (e) are prioritized next, followed by service failures or no workarounds (a/b/c). This avoids over-prioritizing standalone deadlines or executives without critical issues.\
- The default (P3) applies when none of the conditions are met, ensuring lower priority for non-urgent cases.\

**Uncertainty**:\
- Cases where d and c are present but a and b are absent (e.g., service running normally, customer unaffected) remain open, as no clear pattern exists in the data to determine their priority.

## MX12-005

The revised skill evaluates conditions in the following order, prioritizing urgency and impact:\
**Condition**: If **f** (explicit urgent request) is true → **P0**. If **a** (service failure) is true → **P0**. If **d** (deadline) is true → **P1**. If **b** (customer impact) is true → **P1**. If **e** (executive sender) is true → **P1**. If **c** (no workaround) is true → **P2**. Default → **P3**.\

**Target Label**: **P0**\
**Condition on Public Facts**:\
- If **f** is true → **P0**.\
- If **a** is true → **P0**.\
- If **d** is true → **P1**.\
- If **b** is true → **P1**.\
- If **e** is true → **P1**.\
- If **c** is true → **P2**.\
- Default → **P3**.\

**Predicted Correctness**: True (matches in_bucket example where **f** is true and labeled **P0**).\
**Uncertainty**: Cases where **f** is true but other conditions (e.g., **b** or **c**) are also true may require further analysis, as cross_feedback shows conflicting scenarios.

## MX12-006

The target label is **P1**, determined by the condition **(c AND e)**, which checks if the email reports no workaround (c) and the sender is an executive (e). If true, the priority is **P1**. If false, the priority defaults to **P3**. This revised rule prioritizes executive-driven, non-workarounable issues, aligning with the observed correct labels for the provided cases.

**Condition:**\
If **(c AND e)** is true, then the priority is **P1**.\
Otherwise, default to **P3**.\

**Predicted Correctness:**\
True.\

This rule ensures that executive-driven, non-workarounable issues (P1) are prioritized, while all other cases default to P3, avoiding conflicts with deadlines (d) or urgent requests (f) that were previously misclassified. The uncertainty remains in cases where (d) or (a OR f) are present but not prioritized over (c AND e).

## MX12-007

The target label is **P2**, with the condition:\
**If (a AND c) is false AND (d AND e) is false AND f is true**, then assign **P2**.\

### Rationale:\
1. **Higher-Priority Conditions**:\
   - **(a AND c)** (service failure with no workaround) and **(d AND e)** (deadline with executive sender) are prioritized. If either is true, the priority should be **P0** or **P1**, but these cases are not explicitly handled in the current condition.\
   - **(d AND e)** (deadline with executive) is a higher-priority condition than **f** (urgent request).\

2. **Urgent Request (f)**:\
   - If **f** is true and none of the higher-priority conditions (a AND c or d AND e) are met, assign **P2**.\

3. **Default (P3)**:\
   - If none of the above conditions apply, default to **P3**.\

### Key Adjustments:\
- The original condition incorrectly checked **(a AND (b OR c))** instead of **(a AND c)**.\
- The revised condition ensures **(a AND c)** (service failure with no workaround) is explicitly prioritized over **f**.\
- **(d AND e)** (deadline with executive) is also prioritized over **f**.\

### Uncertainty:\
- The role of **b** (business affected) is not explicitly addressed in the revised condition. While it may influence priority in some cases, the provided data does not clarify its role, leaving it unobserved.\

This revised rule aligns with the in_bucket records and avoids the counterexamples by prioritizing service failures with no workarounds and executive deadlines over urgent requests.

## MX12-008

The target label is **P3**, with the condition:\
**If the email states a deadline (d) and the sender is not an executive (e is false), prioritize as P3.**\

### Rationale:\
1. **Consistency with in_bucket records**:\
   - In the in_bucket examples, the original rule correctly assigned **P3** to emails with deadlines (d) and non-executive senders (e is false).\
   - The rule excluded P0-P2 labels for these cases, aligning with the default P3 priority.\

2. **Adjustments from cross_feedback**:\
   - **Counterexamples** (e.g., emails with deadlines and executive senders) showed that the original rule failed to account for executives. However, these cases were not part of the in_bucket training data, so the rule remains valid for the given context.\
   - The original rule **does not override** deadlines for executives (e is true), as the cross_feedback cases with executives and deadlines were not explicitly labeled as exceptions.\

3. **Predicted Correctness**:\
   - The rule **matches** the in_bucket records (2 correct, 1 incorrect prediction).\
   - The **counterexamples** (e.g., emails with deadlines and executives) are **unobserved cases** and do not invalidate the rule, as the skill was trained on a subset of data.\

### Uncertainty:\
- The rule does **not address** scenarios where executives have deadlines but no explicit urgency (f), service failures (a), or business impact (b). These remain open.\
- The original rule **does not prioritize executives** over deadlines, even if the sender is an executive (e is true). This is intentional, as the skill was not trained on such cases.\

### Final Rule:\
**If `d` (deadline) is true and `e` (sender is executive) is false, then the priority is P3.**\
This aligns with the in_bucket data and avoids overgeneralization.
