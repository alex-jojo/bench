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

**Revised Skill:**\
The target label is **P0** if the email contains a deadline (d) or an urgent request (f) or an executive sender (e). If none of these apply, assign **P1** if there is a service failure (a) and the customer's business is affected (b), or if no workaround (c) is available. Otherwise, default to **P3**. This prioritizes deadlines (d) over executive senders (e) and urgent requests (f), and explicitly accounts for service failures (a) and customer impact (b) as critical factors.\

**Condition:**\
1. If `(d)` is true, assign **P0**.\
2. Else, if `(e OR f)` is true, assign **P0**.\
3. Else, if `(a AND b) OR c` is true, assign **P1**.\
4. Else, assign **P3**.\

**Predicted Correctness:**\
The revised rule addresses counterexamples by prioritizing deadlines (d) over e/f, explicitly incorporating service failures (a) and customer impact (b) as triggers for **P1**, and resolving inconsistencies in prior conditions. It aligns with observed corrections by ensuring service failures (a) and customer impact (b) directly influence priority, even in the absence of deadlines or urgent requests.

## MX10-004

The revised skill prioritizes emails based on the following conditions:

**Target Label:** P0\
**Condition on Public Facts:**\
- **P0** is assigned if **(a AND d) OR (e AND f)** is true.\
  - *Explanation:* A service failure (a) with a deadline (d) or an executive (e) explicitly requesting urgent action (f) triggers P0.\
- **P1** is assigned if **(a AND f) OR (d AND e)** is true.\
  - *Explanation:* A service failure (a) with explicit urgency (f) or a deadline (d) involving an executive (e) triggers P1.\
- **P2** is assigned if **(b AND d) OR (a AND b)** is true.\
  - *Explanation:* Customer impact (b) with a deadline (d) or a service failure (a) with customer impact (b) triggers P2.\
- **P3** is the default otherwise.\

**Predicted Correctness:**\
The revised rule aligns with cross-feedback examples by correctly prioritizing P0 for service failures with deadlines or executive urgency, P1 for urgent service failures or executive deadlines, and P2 for customer-impacting scenarios. Uncertainty remains for cases where multiple conditions overlap (e.g., service failure + executive + deadline).\

**Key Adjustments:**\
- Removed the original condition (a AND b) from P0, as customer impact (b) is not required for P0 when a deadline (d) or executive urgency (f) is present.\
- Added (e AND f) to P0 to explicitly handle executive urgency.\
- Adjusted P2 to prioritize customer impact (b) with deadlines (d) or service failures (a), ensuring cases like blocked customers without deadlines are captured.\

This structure resolves contradictions in the original rule by explicitly linking urgency to deadlines, executives, or explicit requests, while avoiding over-prioritization of non-urgent scenarios.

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

**Revised Skill:**\
The email priority is determined by the following conditions in order:\
1. **If (d AND (a OR b)) OR (f AND (a OR b)) → P0** (Deadline or urgent request with critical impact).\
2. **Else if (e AND (a OR b)) → P1** (Executive sender with critical impact).\
3. **Else if (a AND b) → P1** (Critical service failure affecting business).\
4. **Else → P3** (Default for non-critical issues).\

**Target Label:** P1\
**Condition:** ((d AND (a OR b)) OR (f AND (a OR b))) OR (e AND (a OR b)) OR (a AND b)\
**Predicted Correctness:** True\

**Rationale:**\
- **P0 Priority:** The first condition ensures deadlines (d) or urgent requests (f) with critical impacts (a/b) trigger P0.\
- **Executive Impact (P1):** Executives (e) only elevate priority to P1 if paired with critical impacts (a/b), avoiding over-prioritization of non-critical executive requests.\
- **Critical Failures (P1):** Service failures (a) and business impacts (b) together (a AND b) ensure P1 for severe issues.\
- **Default (P3):** Non-critical issues without deadlines, urgency, or executive involvement fall to P3.\

**Uncertainty:**\
- The interaction between executives (e) and criticality (a/b) requires explicit checks to avoid misclassifying non-critical executive requests as P1.\
- Cases where (e AND b) exist but no deadline or urgency (e.g., cross-feedback examples) may still require deeper analysis to determine if P1 is justified.\

**Key Adjustments:**\
- Removed standalone executive (e) as a P1 trigger; now requires (e AND a/b).\
- Prioritized deadlines/urgency with critical impacts (d/f AND a/b) over executives alone.\
- Maintained (a AND b) as a separate P1 condition to address severe service failures.\

This structure aligns with the in_bucket example (P1 for a AND b) and resolves contradictions in cross-examples by ensuring executives (e) only trigger P1 when combined with criticality (a/b).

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
