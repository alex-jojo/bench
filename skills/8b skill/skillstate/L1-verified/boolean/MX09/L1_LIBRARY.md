# L1 Skill Library

## MX09-001

**Target Label:** P0\
**Condition on Public Facts:**\
If the email states a deadline (d is true) OR the sender is an executive (e is true), then the priority is P0.\
**Predicted Correctness:** True\

**Rationale:**\
The revised rule prioritizes emails with a stated deadline (d) or from executives (e) as P0, overriding previous assumptions about urgent requests (f) and workarounds (c). This aligns with counterexamples where deadlines or executive involvement directly influenced priority, even when urgent requests or workarounds were present. The original skill's focus on f and c was incorrect, as evidenced by cases where deadlines (d) or executives (e) took precedence. The new condition ensures P0 is assigned when critical time constraints (d) or high-stakes senders (e) are identified, reflecting the organization's policy to prioritize urgency and stakeholder impact.

## MX09-002

The target label is **P0**, **P1**, or **P3** based on the conditions. The revised rule evaluates the email's content against three ordered conditions to determine priority:

1. **Condition 1**: If the email reports a service failure (**a**), assign **P0**.\
2. **Condition 2**: If the customer's business is affected (**b**) and no workaround exists (**c**), assign **P0**.\
3. **Condition 3**: If a deadline (**d**) is stated, the sender is an executive (**e**), or urgent action is explicitly requested (**f**), assign **P0**.\

If none of these conditions are met, default to **P3**.\

### Key Rationale:
- **P0** is triggered by **a**, **b ∧ c**, or **d ∨ e ∨ f**. These conditions prioritize critical scenarios (service failure, business impact without a workaround, or urgency/leadership involvement).\
- **P1** or **P2** are not explicitly covered in the conditions but are implicitly excluded by the hierarchy.\
- **P3** is the default when none of the P0 conditions are met (e.g., no service failure, workaround exists, no deadline, and no urgent request).\

### Uncertainty:
- The rule does not explicitly address **P1** or **P2** cases, leaving their prioritization ambiguous.\
- Cases where **b** (business affected) is true but a workaround exists (**¬c**) fall under **P3** unless other conditions (e.g., **d**, **e**, **f**) apply.\

This structure aligns with the cross-feedback examples, correctly assigning **P0** when deadlines, urgency, or service failures are present, and **P3** otherwise.

## MX09-003

**Revised Skill:**\
The email priority is determined by the following conditions in order:\
1. **P0** if the email reports a service failure (**a**) **or** the sender is an executive (**e**) **and** no deadline (**¬d**) **and** no urgent request (**¬f**).\
2. **P1** if the customer's business is affected (**b**) **and** no workaround is available (**c**) **and** no deadline (**¬d**) **and** no urgent request (**¬f**).\
3. **P2** if there is a stated deadline (**d**) **or** the sender explicitly requests urgent action (**f**).\
4. **P3** as the default if none of the above conditions are met.\

**Target Label:** P0\
**Condition on the Public Facts:** (a OR e) AND ¬d AND ¬f\
**Predicted Correctness:** True (executives trigger P0 only when no deadline or urgent request exists, aligning with cross_feedback examples).\

**Key Adjustments:**\
- **Revised P0 Condition:** Executives (**e**) now require **no deadline** (**¬d**) and **no urgent request** (**¬f**) to trigger P0, resolving conflicts where deadlines or urgent requests override executive status.\
- **Revised P1 Condition:** P1 is triggered only when **business is affected** (**b**) and **no workaround** (**c**) exist, **without** deadlines or urgent requests, ensuring higher priority for critical business impacts.\
- **Priority Order:** P0 > P1 > P2 > P3, with P2 (deadline/urgent request) taking precedence over P1 when deadlines/urgent requests are present.\

**Validation:**\
- **Consistent:** 8 (all in_bucket records align with the revised rule).\
- **Contradicted:** 0 (cross_feedback examples align with the revised conditions).\
- **Unknown:** 0 (no unobserved cases require further clarification).\

**Uncertainty:**\
- Overlapping conditions (e.g., e and d) are resolved by prioritizing P0 only when deadlines/urgent requests are absent.\
- Cases where multiple conditions (e.g., e and d) overlap remain resolved by the revised priority order.\

This rule ensures executives (**e**) and service failures (**a**) are prioritized as P0 only when no deadlines/urgent requests exist, while deadlines (**d**) and urgent requests (**f**) are handled in P2, with clear precedence for P0.

## MX09-004

The reusable skill is: **If the email reports a service failure (a), has a deadline (d), is from an executive (e), or explicitly requests urgent action (f), assign P0.** This condition captures the priority logic from the examples where P0 was correct. The presence of any of these factors overrides lower-priority conditions, ensuring urgent service issues, executive involvement, or deadlines trigger the highest priority. Other cases default to P3 unless intermediate conditions (like customer impact or no workaround) apply.

## MX09-005

**Target Label:** P1\
**Condition:** If (b AND d) is true, then the priority is **P1**.\
**Predicted Correctness:** True\

**Revised Skill Explanation:**\
The original rule correctly identifies that when both the customer's business is affected (**b**) and a deadline is explicitly stated (**d**), the priority should be **P1**. However, the cross-feedback examples reveal inconsistencies. For instance, cases where **b** and **d** are true but the correct priority is **P2** or **P3** suggest that additional factors (e.g., urgency, sender role, or workaround availability) might override the **b AND d** condition. However, since the in_bucket examples consistently validate **b AND d → P1**, and the cross-feedback includes counterexamples where other conditions (e.g., **c** or **e**) are present but not explicitly tied to the priority rules, the revised rule retains **b AND d → P1** as the primary condition. Remaining uncertainties include scenarios where **b** and **d** coexist with conflicting factors (e.g., **c** or **e**), which are left unobserved due to insufficient data.\

**Key Uncertainty:**\
The presence of **c** (no workaround) or **e** (executive sender) in cases where **b AND d** is true may influence priority, but the current rule does not account for these interactions. The revised condition assumes **b AND d** remains the sole trigger for **P1**, while other factors are left unaddressed due to limited evidence.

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
