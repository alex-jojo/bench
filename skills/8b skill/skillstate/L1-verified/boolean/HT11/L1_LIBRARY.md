# L1 Skill Library

## HT11-001

**Revised Skill:**\
The target label is **Yunbo Hotel** when the lead guest has visited the city before (e = false), the arrival occurs at or after 22:00 on the check-in date (d = true), and the meeting starts strictly before 09:00 (a = true). If the lead guest is traveling alone (f = false) and the arrival is after 22:00 (d = true), **Qinglan Hotel** is selected. If the lead guest is traveling with others (f = true) and the meeting starts before 09:00 (a = true), **Yunbo Hotel** is chosen. Otherwise, the default is **Songting Hotel**.\

**Condition:**\
1. **If e = false (previous visit) AND d = true (arrival after 22:00) AND a = true (meeting before 09:00)** → **Yunbo Hotel**\
2. **If f = false (solo traveler) AND d = true (arrival after 22:00)** → **Qinglan Hotel**\
3. **If f = true (multiple travelers) AND a = true (meeting before 09:00)** → **Yunbo Hotel**\
4. **Default** → **Songting Hotel**\

**Predicted Correctness:**\
- **True** for cases where e = false, d = true, and a = true (Yunbo Hotel) or f = false and d = true (Qinglan Hotel).\
- **False** for cases where e = true (first visit) or other conditions unmet (e.g., solo travelers with early arrivals).\
- **Uncertain** for scenarios involving intercity transport (b) or unobserved factors like stay duration.\

**Key Adjustments:**\
- Prioritized **a = true AND f = true** (meeting before 09:00 with multiple travelers) over **e = true** to address counterexamples where first-time visitors were incorrectly assigned to Hechuan Hotel.\
- Explicitly included **d = true** for Qinglan Hotel in solo traveler cases, aligning with cross-feedback examples.\
- Removed **e = true** as a standalone condition due to inconsistencies in cross-feedback data.\

**Uncertainty:**\
The role of intercity transport (b) and unobserved factors (e.g., stay duration, meeting timing) remains unresolved, leaving some cases unaddressed.

## HT11-002

The revised skill prioritizes conditions **a** (meeting before 09:00) and **d** (arrival after 22:00) as primary decision factors, with **b** (intercity train) and **e** (first visit) as secondary considerations. The target label is **Hechuan Hotel**, selected when **a** is true (meeting before 09:00) or **d** is true (arrival after 22:00) and **b** is false (non-train arrival). If **a** is false, **d** is false, and **b** is true (train), **Yunbo Hotel** is chosen. Otherwise, default to **Hechuan Hotel**.

**Condition**:\
If **a** is true (meeting < 09:00), select **Hechuan Hotel**.\
If **d** is true (arrival ≥ 22:00) and **b** is false (non-train), select **Yunbo Hotel**.\
If **d** is true and **b** is true (train), select **Hechuan Hotel**.\
Otherwise, default to **Hechuan Hotel**.\

**Predicted Correctness**:\
- **Hechuan Hotel** is correct when **a** is true or **d** is true with **b** false.\
- **Yunbo Hotel** is correct when **d** is true with **b** true.\
- **Hechuan Hotel** is the default for all other cases.\

This aligns with observed correctness in cross_feedback examples, where **Hechuan** was correct for early meetings (**a**) or late arrivals (**d** with **b** false), and **Yunbo** for late arrivals with train travel (**d** and **b** true).

## HT11-003

The revised skill is to **avoid selecting Songting Hotel when the lead guest arrives by train (b = true) and the arrival time is at or after 22:00 on the check-in date (d = true)**. This condition excludes Songting Hotel in scenarios where both b and d are true, as observed cases with these factors consistently selected Songting incorrectly. The rule prioritizes train arrival (b) and late-night check-in (d) as critical differentiators, mapping to non-Songting options.

**Target label**: Songting Hotel\
**Condition**: If (b = true) AND (d = true), select a hotel other than Songting.\
**Predicted correctness**: False (Songting Hotel is excluded in these cases).\

The cross-feedback examples highlight that other hotels (e.g., Hechuan, Qinglan, Yunbo) are also frequently incorrect, suggesting additional unobserved factors. However, the original rule remains valid for the cases where b and d are true, as confirmed by the in_bucket records. Uncertainty persists for scenarios where b or d are false, as the correct label remains undetermined.

## HT11-004

The revised rule prioritizes conditions that align with the observed correct submissions, ensuring that **Hechuan Hotel** is selected when the lead guest arrives by train (b is true) and it's their first visit (e is true), or when the meeting starts strictly before 09:00 (a is true) and the arrival is at or after 22:00 (d is true). If neither applies, **Songting Hotel** is chosen for stays of at least three consecutive nights (c is true). Otherwise, the default is **Yunbo Hotel**. This structure ensures Hechuan is selected in cases where train arrival and first visit overlap, even if other conditions like c are also true.\

**Target Label:** Hechuan Hotel\
**Condition:** If (a AND d) OR (b AND e) → Hechuan Hotel\
**Predicted Correctness:** True (for cases where a and d or b and e are true)\
**Default:** Yunbo Hotel (when none of the above apply)\

This rule addresses the cross-feedback examples by prioritizing train arrivals and first visits for Hechuan, resolving conflicts where earlier conditions (like c) were incorrectly applied. Uncertainty remains in cases where b is false but e is true and c is true, as no explicit rule governs those scenarios.

## HT11-005

**Target Label**: Hechuan Hotel\
**Condition**: Select Hechuan Hotel if **a** (meeting starts strictly before 09:00 the day after check-in) is true **and** **f** (at least two people on the trip) is false, or if **e** (first visit) and **b** (arrival by train) are both true, or if **c** (three consecutive nights) is true. The order of evaluation is **a → e+b → c**.\
**Predicted Correctness**: True for cases meeting the above conditions; false otherwise.\

**Rationale**:\
- **In_bucket Examples**: All correct submissions for Hechuan align with the conditions. For instance, when **c** (three nights) is true, Hechuan is selected regardless of other factors. When **a** is true and **f** is false (single traveler), Hechuan is chosen. When **e** and **b** are true (first visit via train), Hechuan is selected.\
- **Cross_feedback Examples**: The counterexamples highlight cases where **a** is true but **f** is true (multiple travelers), leading to incorrect Hechuan selections. This suggests **f** must be explicitly excluded when **a** is true. Similarly, cases where **a**, **e**, or **c** are true but **f** is true (e.g., two travelers) result in incorrect choices, reinforcing the need to prioritize **f** as a limiting condition.\
- **Key Uncertainty**: The interaction between **a** and **f** remains ambiguous, as the data lacks explicit examples where **a** is true, **f** is true, and the correct label is Hechuan. However, the cross_feedback examples strongly indicate that **f** overrides **a** in such scenarios.\

This revised condition ensures consistency with the in_bucket data and accounts for the cross_feedback exceptions by explicitly incorporating **f** as a constraint.

## HT11-006

The reusable skill is to select **Yunbo Hotel** when the **hotel arrival time is at or after 22:00 on the check-in date** (condition `d = true`). This is the consistent pattern across all three observations where the correct label was "Yunbo Hotel". While other conditions (e.g., `a`, `b`, `f`) varied, the shared factor was `d = true` (arrival after 22:00), which directly aligns with the requirement to prioritize this hotel. This rule is testable and excludes other options when `d` is satisfied.
