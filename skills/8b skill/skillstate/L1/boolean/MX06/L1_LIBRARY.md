# L1 Skill Library

## MX06-001

The reusable skill is a rule that prioritizes emails based on the presence of a service failure (a) and the urgency of the deadline (d). If both a and d are true, the priority is P1, overriding the default P3. This accounts for the example where a service failure exists but the deadline's urgency (d) and executive sender (e) lead to a higher priority than P0. The skill tests: **If a is true and d is true, assign P1**. This rule ensures deadlines and service failures are prioritized, even if other conditions like executive status (e) or urgency (f) are present.

## MX06-002

The skill is: **If the email reports a service failure (a is true), then the priority is P0.** This condition takes precedence over other factors (e.g., deadlines, urgency, or customer impact) and directly overrides the default P3 priority.

### Justification:
- **Email 1-4** all include **a = true** (service failure) in their content, but the submitted label **P1** was marked as incorrect.\
- According to the priority policy, **a** (service failure) is the highest-priority condition (P0) and must be evaluated first.\
- Despite other factors (e.g., deadlines, urgency, or customer impact), **a** alone triggers **P0**, making the submitted **P1** incorrect.\
- This rule explains why all four cases were mislabeled as **P1** (incorrect) and highlights the critical role of **a** in determining urgency.\

### Testable Condition:\
If **a is true**, then the priority is **P0**, regardless of other facts (b, c, d, e, f). This ensures service failures are prioritized above all other scenarios.

## MX06-003

The skill is to prioritize tickets where a service failure (a) is reported **and** the sender is an executive (e) or the email explicitly requests urgent action (f), assigning **P0**. If neither e nor f applies but a is true, prioritize **P0** due to the critical nature of service failures. This rule captures the urgency of service outages and executive involvement, which override other factors like customer impact (b) or workarounds (c).

**Testable Condition**:\
If (a AND (e OR f)) is true → **P0**\
If (a AND NOT (e OR f)) is true → **P0**\
If (b OR c) is true → **P1**\
If d is true → **P2**\
Default → **P3**\

This ensures service failures (a) are prioritized highest, with executive involvement (e) or urgency (f) as tiebreakers.

## MX06-004

The priority is determined by the following ordered conditions:\
1. **If the sender is an executive (e)**, assign **P0**.\
2. **Else, if the sender explicitly requests urgent/immediate action (f)**, assign **P1**.\
3. **Else, if a deadline is stated (d)**, assign **P2**.\
4. **Otherwise, default to P3**.\

This rule prioritizes executive involvement (P0) over urgency (P1) or deadlines (P2), ensuring higher-priority cases involving executives are addressed first. The testable condition is: **If e is true → P0; else if f is true → P1; else if d is true → P2; else → P3**.\

**Rejection of P3** occurs when any of the above conditions apply, as seen in the examples where executives (e) or urgency (f) override the default.

## MX06-005

The skill is determined by evaluating the presence of urgent action (f) or an executive sender (e) first, which triggers **P0**. If neither is true, the next condition checks for a deadline (d) or no workaround (c), also leading to **P0**. If those fail, the presence of a service failure (a) or customer impact (b) results in **P1**. If none apply, the default is **P3**. This prioritizes urgent executive-driven issues, deadlines, and critical service impacts, aligning with the observed correct labels for all four cases.

**Testable Condition:**\
If `(f OR e)` is true → **P0**\
Else if `(d OR c)` is true → **P0**\
Else if `(a OR b)` is true → **P1**\
Else → **P3**

## MX06-006

The priority is **P1** when the customer's business is affected (b) and either a deadline (d) is specified, no workaround is available (c), or urgent action is explicitly requested (f). If none of these conditions apply, the priority defaults to **P2** if the sender is an executive (e) or a service failure (a) is reported, otherwise **P3**.\

**Skill:**\
If **(b AND (c OR d OR f))** is true, assign **P1**.\
If **(e OR a)** is true, assign **P2**.\
Otherwise, assign **P3**.\

This rule prioritizes urgent customer impacts (b) with critical constraints (c/d/f) for **P1**, escalates executive involvement or service failures to **P2**, and defaults to **P3** for non-urgent, non-critical issues.

## MX06-007

The reusable skill is: **If an email contains both a stated deadline (d) and explicitly requests urgent or immediate action (f), assign priority P2.**\

This condition aligns with all three observed cases where the submitted label was correct (P2). The presence of a deadline (d) and explicit urgency (f) consistently triggered P2, overriding other potential factors like the sender's role (e) or workaround availability (c). The skill leverages the interplay between deadlines and urgency to prioritize work requiring immediate attention, ensuring alignment with organizational policies.

## MX06-008

The skill is: If the email contains an urgent request (fact f) but does not meet any of the conditions for P0 or P1 (i.e., no service failure, no business impact, no deadline, no executive sender, and no combination of business impact and no workaround), then the priority defaults to P3. This aligns with the example where the urgent request (f) was present, but none of the higher-priority conditions (a, b, c, d, e) were satisfied, leading to the default P3.

**Testable Condition:**\
If (¬a) AND (¬b) AND (¬c) AND (¬d) AND (¬e) AND (f), then the priority is P3.\
This ensures that when an urgent request exists but no service failure, business impact, deadline, executive sender, or workaround-related conditions are met, the default P3 applies.
