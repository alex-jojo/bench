# L1 Skill Library

## HT09-001

The reusable skill is: **If the lead guest arrives after 22:00 on the check-in date (d = true) and it is their first visit (e = true), the correct hotel is not Qinglan Hotel.** This rule excludes Qinglan in scenarios where arrival time exceeds the 22:00 cutoff and the destination is new, aligning with the example where Qinglan was incorrectly selected. The skill leverages the interplay between arrival timing (d) and first-time visit status (e) to prioritize alternatives.

## HT09-002

The skill is to prioritize **condition a** (a meeting starts strictly before 09:00 on the day after check-in) as the deciding factor. If **a is true**, the correct hotel is not "Songting Hotel" (as all submitted labels were incorrect in this instance). Instead, the correct hotel corresponds to the first true condition, which in all cases is **a**. This implies the correct hotel is determined by **a**, but the specific mapping to a hotel (other than Songting) requires additional data. The rejection of "Songting Hotel" in all cases suggests that **a** maps to a hotel other than Songting, but the exact hotel depends on unobserved patterns. Thus, the rule is: **If condition a is true, select the hotel corresponding to condition a (excluding Songting Hotel)**.

## HT09-003

**Revised Skill:**\
The target label is **not Yunbo Hotel** when the lead guest is visiting the city for the first time (**e = true**) **and** the hotel arrival is at or after 22:00 on the check-in date (**d = true**). This aligns with the observed pattern where submissions of Yunbo Hotel were incorrect in all cases where **e** and **d** were both true. However, the rule does not specify which hotel to choose when **e** and **d** are true, only that Yunbo is excluded. Other factors, such as the type of intercity transport (**b**) and the number of travelers (**f**), may influence the correct choice but are not explicitly addressed in the current conditions.\

**Predicted Correctness:**\
If **e (first visit)** is true **and** **d (arrival ≥22:00)** is true, the correct hotel is **not Yunbo Hotel**. This rule excludes Yunbo in scenarios where the lead guest’s first-time visit coincides with late-night arrivals, as observed in the in_bucket records. However, the cross_feedback reveals that other hotels (e.g., Qinglan, Songting) can also be incorrect or correct under varying circumstances, leaving uncertainty about the exact selection criteria beyond excluding Yunbo in the specified cases.\

**Uncertainty:**\
The rule does not specify which hotel to choose when **e** and **d** are true, only that Yunbo is excluded. Additional factors (e.g., **b** (transport type), **f** (number of travelers)) may influence the correct choice, but they are not explicitly addressed in the current conditions. The cross_feedback highlights that other hotels can be correct or incorrect under different conditions, suggesting the need for further refinement to account for these variables.\

**Target Label:**\
The correct hotel is **not Yunbo Hotel** when **e** and **d** are both true. For other cases, the selection remains uncertain due to insufficient data on how factors like **b** and **f** interact with the conditions.

## HT09-004

The reusable skill is: **If the booking covers at least three consecutive nights (condition c) or the hotel arrival time is at or after 22:00 on the check-in date (condition d), select the Hechuan Hotel.** This rule aligns with both observed cases where the correct label was Hechuan Hotel, as one case satisfied condition c (three nights) and the other satisfied condition d (arrival after 22:00). The skill prioritizes these conditions to determine the required hotel, ensuring consistency across similar scenarios.

## HT09-005

The revised skill prioritizes the lead guest's arrival method (b) and meeting timing (a) as the primary factors, followed by stay duration (c), arrival time (d), and defaults to Hechuan. However, cross_feedback examples show inconsistencies, particularly when multiple conditions overlap. The target label is **Qinglan Hotel**, selected when **b is true (train arrival)** and **a is false (meeting after 09:00)**.

**Condition on the public facts:**\
1. **If b is true and a is false**, select **Qinglan Hotel**.\
2. **If c is true**, select **Yunbo Hotel**.\
3. **If d is true**, select **Songting Hotel**.\
**Default:** **Hechuan Hotel**.\

**Predicted correctness:**\
- **True** for cases meeting the first condition (b true and a false).\
- **Unknown** for other scenarios due to conflicting cross_feedback examples (e.g., when b is true but the correct answer varies).\

This structure aligns with the in_bucket example but acknowledges uncertainty in cases where overlapping conditions (e.g., b and c) create contradictions.

## HT09-006

The revised skill selects **Songting Hotel** when the hotel arrival is at or after 22:00 on the scheduled check-in date (**d is true**). If the stay includes at least three consecutive nights (**c is true**), the correct hotel is **Yunbo Hotel**. If neither condition is met, the default is **Hechuan Hotel**. This rule aligns with the in_bucket records (where Songting was correct when d was true) and cross_feedback examples (where Yunbo was correct when c was true). The target label is **Songting Hotel**, as it consistently aligns with the observed correctness in cases where d is true.

**Predicted Correctness**:\
- **If d is true** (arrival at or after 22:00), select **Songting Hotel**.\
- **If c is true** (three consecutive nights), select **Yunbo Hotel**.\
- **Otherwise**, default to **Hechuan Hotel**.\

This rule explains the in_bucket records (Songting correct when d was true) and accounts for cross_feedback counterexamples (Yunbo correct when c was true). The target label is **Songting Hotel** based on the observed pattern in the in_bucket data.\

**Uncertainty**:\
The rule does not explicitly account for the lead guest's first visit (e) or the number of travelers (f), which may influence outcomes in edge cases. However, the in_bucket data provides strong support for prioritizing d and c, while cross_feedback examples highlight potential exceptions. The revised skill remains consistent with the in_bucket evidence but acknowledges limitations in handling scenarios where d and c overlap or other conditions (e, f) interact.

## HT09-007

**Revised Skill**:\
The **Yunbo Hotel** is selected if **any of the following conditions** is met:\
- **a** (a meeting starts strictly before 09:00 on the day after check-in),\
- **b** (the lead guest arrives via train, excluding coach, flight, or car),\
- or **c** (the booking covers at least three consecutive nights).\

**Predicted Correctness**:\
- **True** if **a**, **b**, or **c** is true (based on in_bucket records).\
- **False** for cross_feedback cases where **d** (arrival time ≥ 22:00) or **e** (first visit) override these conditions.\

**Uncertainty**:\
The rule assumes **a**, **b**, and **c** are sufficient, but cross_feedback examples show that **d** and **e** can influence the choice. For instance, a first-time visitor arriving after 22:00 or a multi-night stay with a train arrival might still select a different hotel. The rule does not explicitly account for these interactions, leaving uncertainty in cases where **a**, **b**, or **c** overlap with **d** or **e**.\

**Target Label**: Yunbo Hotel\
**Condition**: If **a** is true, or **b** is true, or **c** is true, select Yunbo Hotel.\
**Predicted Correctness**: True for in_bucket records; false for cross_feedback cases where **d** or **e** alter the outcome.
