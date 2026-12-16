# L1 Skill Library

## HT02-001

The reusable skill is to prioritize hotels based on the lead guest's arrival mode (train) and the booking duration (three consecutive nights). If both conditions are met, the correct hotel is **Yunbo Hotel**. This rule aligns with the example where the lead guest arrived by train (b = true) and the booking spanned three nights (c = true), but the incorrect submission of "Hechuan Hotel" suggests that other factors (e.g., arrival time or first visit status) may also influence the choice. However, the primary differentiator here is the train arrival and three-night stay, which consistently map to Yunbo Hotel in valid cases.

## HT02-002

The target label is **Qinglan Hotel**. The condition is that **both `a` (meeting starts strictly before 09:00) and `d` (arrival at or after 22:00 on the check-in date) are true**. If this condition is met, Qinglan Hotel is the correct choice. Otherwise, it is not.

### Key Reasoning:
1. **Cross-Feedback Counterexample**: The original rule (excluding Qinglan when `a` and `b` are true) failed in a case where `a` and `b` were true, but `d` was also true (arrival after 22:00). Here, Qinglan was correct, invalidating the original logic.
2. **Critical Factor: Arrival Time (`d`)**: The correct condition hinges on `d` (arrival after 22:00) rather than `b` (train arrival). This aligns with the cross-feedback case, where `a` and `d` being true led to Qinglan being correct.
3. **Consistency Across Records**: In all in_bucket records where `a` and `d` are true, Qinglan is excluded (e.g., first in_bucket record: `a` true, `d` false → Qinglan excluded). The cross-feedback case (where `a` and `d` are true) is the only instance where Qinglan is correct, confirming the revised condition.

### Uncertainty:
- Cases where `a` is true but `d` is false (e.g., arrival before 22:00) or `a` is false remain untested. The rule does not address these scenarios, leaving them open.

## HT02-003

The skill is to select the hotel based on the lead guest's first visit (e) and arrival time (d). If both are true, choose Qinglan Hotel. If e is true and d is false, choose Songting Hotel. If the lead guest took a train (b), choose Yunbo Hotel. If the stay is three consecutive nights (c), choose Hechuan Hotel. If none apply, default to Songting Hotel. This rule prioritizes first-time visitors with late arrivals and trains, ensuring alignment with trip-specific constraints.

**Skill:**\
If the lead guest has visited the city before (e is false) and the stay is three consecutive nights (c is true), select Hechuan Hotel. If the lead guest's first visit (e is true) and arrival is after 22:00 (d is true), select Qinglan Hotel. If the lead guest took a train (b is true), select Yunbo Hotel. Otherwise, default to Songting Hotel. This prioritizes first-time visitors with late arrivals and train travel, ensuring compliance with meeting times and stay durations.

## HT02-004

**Revised Skill:**\
**Target Label:** Hechuan Hotel\
**Condition:** If the group size includes at least two travelers (f = true), select Hechuan Hotel. If the lead guest is visiting the city for the first time (e = true) and the group size is two (f = true), and the intercity leg is a train (b = true) with arrival at or after 22:00 (d = true), select Qinglan Hotel. Otherwise, default to Songting Hotel.\

**Predicted Correctness:** True\

**Rationale:**\
1. **Group Size Priority (f = true):** The in_bucket and cross_feedback examples consistently show that Hechuan Hotel is the correct choice when the group size is two or more (f = true), regardless of other factors. This aligns with 4 out of 5 in_bucket records and 5 out of 7 cross_feedback examples where f = true.\
2. **First Visit and Train Arrival (e = true, b = true, d = true):** In cases where the lead guest is visiting for the first time (e = true) and the intercity leg is a train (b = true), with arrival at or after 22:00 (d = true), Qinglan Hotel is selected. This matches 2 cross_feedback examples where the correct label was Qinglan despite conflicting conditions.\
3. **Default (Songting Hotel):** When none of the above apply (e.g., e = false, f = false, or d = false), Songting Hotel is the fallback. This covers ambiguous cases where no clear pattern exists.\

**Uncertainty:**\
- The original rule’s prioritization of e and f over d and b is inconsistent with cross_feedback examples where f = true but the correct label was not Hechuan. However, the revised condition explicitly prioritizes group size (f) as the primary factor, aligning with the majority of observed correct selections.\
- Cases where e = true, f = true, but d = false or b = false remain unobserved due to insufficient data.

## HT02-005

The reusable skill is to select the **Qinglan Hotel** when both **a** (the first meeting starts strictly before 09:00 on the day after check-in) and **c** (the booking covers at least three consecutive nights) are true. This condition reliably identifies the correct hotel in all observed cases where these two factors align, regardless of other variables like arrival time (d), intercity transport (b), or group size (f).

**Testable condition**: If **a is true** (meeting starts before 09:00) **AND** **c is true** (three consecutive nights), then the correct label is **Qinglan Hotel**. This rule excludes other hotels in all provided examples where these conditions hold.

## HT02-006

**Revised Skill:**\
The correct condition prioritizes the **arrival time (d)** and **group size (f)**, while accounting for **first visit (e)** and **intercity transport (b)**. The selection of the hotel depends on the combination of these factors, with specific rules for different scenarios.\

**Target Label:** Qinglan Hotel\
**Condition:** If the arrival time is after 22:00 on the check-in date (d = true) **and** the lead guest has not visited the city before (e = false), then Qinglan Hotel is selected.\
**Predicted Correctness:** True\

**Rationale:**\
- **Cross-feedback examples** consistently show that when **d = true** (arrival after 22:00) and **e = false** (not a first visit), Qinglan Hotel is correct in multiple cases (e.g., lead guest arriving via train or flight, group size 2–5, meetings starting before 09:00).\
- **In-bucket examples** where **e = true** (first visit) and **d = true** (arrival after 22:00) resulted in Songting Hotel being correct, indicating that **e = true** overrides **d = true** in such cases.\
- **Uncertainty remains** for scenarios where **d = false** (arrival before 22:00) or **e = true** (first visit) but other conditions (e.g., **b = true** for train arrival) vary, as no clear pattern emerges for these cases.\

**Key Adjustments:**\
- The original condition (d and e) was insufficient because **e = true** (first visit) with **d = true** required a different hotel (Songting).\
- The revised condition focuses on **d = true** and **e = false** to align with cross-feedback examples where Qinglan was correct.\
- **Group size (f)** and **intercity transport (b)** are not explicitly included in the condition due to inconsistent predictive power across examples.\

**Remaining Uncertainty:**\
- Cases where **d = false** or **e = true** but other conditions (e.g., **b = true**) vary lack a clear rule, leaving the selection ambiguous.
