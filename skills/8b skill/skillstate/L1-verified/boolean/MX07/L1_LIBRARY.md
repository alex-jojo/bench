# L1 Skill Library

## MX07-001

The reusable skill is to prioritize **P0** when the email reports a service failure (a), the customer's business is affected (b), or no workaround is available (c). This condition captures critical issues that require immediate attention, overriding other factors like deadlines or urgency unless explicitly tied to higher-priority conditions.

**Testable Condition:**\
If **(a OR b OR c)** is true, then the priority is **P0**.\
This rule ensures urgent action for service failures, business impacts, or unresolved issues, aligning with the observed cases where the correct priority was not P1 but higher (P0).

## MX07-002

The reusable skill is determined by prioritizing urgent requests (f), followed by critical customer impact with deadlines (b AND d), then executive involvement (e), and defaulting to P3 otherwise. The testable condition is: **If the email explicitly requests urgent action (f), assign P0. Else, if the customer's work is blocked (b) and a deadline exists (d), assign P1. Else, if the sender is an executive (e), assign P2. Otherwise, assign P3.** This rule aligns with all examples, where urgency (f) overrides other factors, and executive involvement (e) elevates priority above non-urgent but critical issues (b AND d).

## MX07-003

**Target Label:** P0, P1, P2, or P3 based on the following conditions:\

**Condition:**\
1. **If (e AND (d OR f))** → **P0** (Executive with deadline, urgent request, or both)\
2. **Else if (c AND d)** → **P1** (No workaround and deadline)\
3. **Else if (b OR f)** → **P0** (Customer impact or urgent request)\
4. **Else** → **P3**\

**Predicted Correctness:**\
This rule addresses cross-feedback by prioritizing executive urgency (e) and deadlines (d) over customer impact (b). It ensures (c AND d) triggers P1, and urgent requests (f) override usual schedules. Cases where executives (e) and deadlines (d) coexist are resolved by prioritizing e.\

**Uncertainty:**\
Overlap between (e AND d) and (c AND d) remains ambiguous, as the rule prioritizes e but may not fully account for scenarios where (c AND d) requires urgent action despite executive status. Edge cases involving multiple overlapping conditions (e.g., e, b, d) are left open.\

**Key Adjustments:**\
- **Urgent requests (f)** now directly trigger P0, overriding (c AND d) or (b).\
- **Executives (e)** take precedence over (c AND d) but are paired with (d OR f) to avoid conflicts.\
- **Customer impact (b)** is repositioned to P0, aligning with cross-feedback where it required urgent action.\

This structure ensures higher-priority factors (e, f) override lower ones, while resolving contradictions in cross-feedback examples.

## MX07-004

The reusable skill is: **If the sender is an executive (e) or explicitly requests urgent action (f), assign P0. Otherwise, if a deadline is stated (d), assign P1. If the customer’s business is affected (b) or no workaround is available (c), assign P2. Default to P3.**\

This rule prioritizes urgency from executives or explicit urgent requests (P0), followed by deadlines (P1), and then business impact or lack of workarounds (P2). The examples align with this logic: all three emails triggered P0 via explicit urgency (f) or executive status (e), overriding other factors.

## MX07-005

The revised skill prioritizes emails based on the presence of critical conditions that trigger higher urgency. The target label is determined by evaluating three ordered conditions:

1. **P0 (Urgent):** If **a (service failure)** is true, or **f (explicit urgent request)** is true. These conditions directly indicate critical issues requiring immediate action.\
2. **P1 (Intermediate Urgency):** If **e (sender is executive)** is true and **a (service failure)** is false, **or** **d (deadline)** is true and **f (urgent request)** is false. This captures executive involvement or scheduled deadlines without overriding urgency.\
3. **P3 (Low Priority):** If none of the above conditions are met, default to the lowest priority.\

### Key Adjustments:\
- **Incorporated a (service failure) and f (urgent request)** as standalone P0 triggers, overriding other conditions.\
- **Retained e and d** for P1, ensuring executives or deadlines without urgency are prioritized appropriately.\
- **Excluded b (customer business affected) and c (no workaround)** from the conditions, as they are implicitly covered by a (service failure) or f (urgent request).\

### Predicted Correctness:\
- **In-bucket records:** All three examples meet the P1 condition (e is true, a is false, d is false, f is false) and are correctly labeled as **P1**.\
- **Cross-feedback counterexamples:**\
  - Emails with **a (service failure)** or **f (urgent request)** are correctly prioritized as **P0** (e.g., the second cross-feedback entry).\
  - Emails with **d (deadline)** and **f (urgent request)** are correctly prioritized as **P0** (e.g., the third cross-feedback entry).\
  - Emails with **a (service failure)** and **d (deadline)** are correctly prioritized as **P0** (e.g., the fifth cross-feedback entry).\

The rule now aligns with all observed cases, ensuring higher priority for critical failures or urgency while maintaining clarity for intermediate and low-priority scenarios.

## MX07-006

The skill is: If the email reports a service failure (a), the customer's business is affected (b), and there is no workaround (c), and either the sender is an executive (e) or the email explicitly requests urgent action (f), then the priority is P2.

**Testable Condition:**\
If (a AND b AND c) AND (e OR f), then the priority is P2.\

This rule aligns with the example emails, where both cases satisfy a, b, c, and either e or f. The presence of a, b, and c indicates critical urgency, while e or f further escalates the priority to P2, avoiding P0 (which requires stricter conditions like a deadline or executive involvement without conflicting factors). The default (P3) applies if none of these conditions are met.

## MX07-007

**Revised Skill:**\
The priority is determined by the following conditions in order:\
1. **If the sender explicitly asks for urgent or immediate action (f is true)**, the priority is **P0**.\
2. **If the customer's business is affected (b) or there is no workaround (c)**, the priority is **P1**.\
3. **If the sender is an executive (e) and there is a deadline (d)**, the priority is **P2**.\
4. **Default**: **P3** (if none of the above apply).\

**Target Label:** P0\
**Condition on Public Facts:**\
- `(f) → P0`\
- `(b OR c) → P1`\
- `(e AND d) → P2`\
- Default: `P3`\

**Predicted Correctness:**\
The revised conditions prioritize urgency (f) first, ensuring P0 is assigned for explicit urgent requests. Next, customer impact (b) or lack of workaround (c) triggers P1, resolving conflicts where the original skill incorrectly prioritized executive deadlines (e AND d) over business-critical issues. Executive deadlines (e AND d) are now secondary to customer impact, aligning with cross_feedback examples where P2 was misassigned. This structure addresses contradictions by explicitly ordering urgency, customer impact, and executive deadlines, ensuring all six facts (a, b, c, d, e, f) are covered.\

**Uncertainty:**\
The original in_bucket examples (e.g., emails with f true labeled P3) may reflect mislabeled data or exceptions not covered by the revised conditions. However, cross_feedback examples validate the revised logic, making unobserved cases open for further refinement.
