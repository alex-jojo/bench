# L1 Skill Library

## HT02-001

The reusable skill is to prioritize hotels based on the lead guest's arrival mode (train) and the booking duration (three consecutive nights). If both conditions are met, the correct hotel is **Yunbo Hotel**. This rule aligns with the example where the lead guest arrived by train (b = true) and the booking spanned three nights (c = true), but the incorrect submission of "Hechuan Hotel" suggests that other factors (e.g., arrival time or first visit status) may also influence the choice. However, the primary differentiator here is the train arrival and three-night stay, which consistently map to Yunbo Hotel in valid cases.

## HT02-002

The reusable skill is to prioritize hotels based on the lead guest's arrival mode (train vs. flight) and meeting timing. If the lead guest arrives by train (b = true) **and** the first meeting starts strictly before 09:00 (a = true), the correct hotel is not Qinglan. This rule excludes Qinglan in cases where both conditions are met, as seen in the first trip (train arrival + 08:59 meeting). Other combinations (e.g., flight arrival, meeting at 09:00 or later) may still require further differentiation, but this rule reliably rules out Qinglan in specific scenarios.

**Testable Condition**: If `a` (meeting before 09:00) **and** `b` (train arrival) are both true, the correct hotel is not Qinglan. This excludes Qinglan in cases where the lead guest arrives by train and has an early meeting, aligning with the observed incorrect submissions for Qinglan in such scenarios.

## HT02-003

The skill is to select the hotel based on the lead guest's first visit (e) and arrival time (d). If both are true, choose Qinglan Hotel. If e is true and d is false, choose Songting Hotel. If the lead guest took a train (b), choose Yunbo Hotel. If the stay is three consecutive nights (c), choose Hechuan Hotel. If none apply, default to Songting Hotel. This rule prioritizes first-time visitors with late arrivals and trains, ensuring alignment with trip-specific constraints.

**Skill:**\
If the lead guest has visited the city before (e is false) and the stay is three consecutive nights (c is true), select Hechuan Hotel. If the lead guest's first visit (e is true) and arrival is after 22:00 (d is true), select Qinglan Hotel. If the lead guest took a train (b is true), select Yunbo Hotel. Otherwise, default to Songting Hotel. This prioritizes first-time visitors with late arrivals and train travel, ensuring compliance with meeting times and stay durations.

## HT02-004

The reusable skill is to prioritize the hotel based on the combination of conditions:\
**If the lead guest's intercity leg is a train (b = true) and the stay spans at least three consecutive nights (c = true), then check the arrival time (d). If arrival is at or after 22:00 on the check-in date (d = true), select Yunbo Hotel. If arrival is before 22:00 (d = false), select Hechuan Hotel. If the lead guest is visiting for the first time (e = true) and there are at least two travelers (f = true), select Qinglan Hotel. If none of these apply, default to Songting Hotel.**\

This rule aligns with the observed patterns:\
- **Yunbo Hotel** is chosen when **b, c, and d** are true (e.g., high-speed train, three nights, arrival ≥22:00).\
- **Hechuan Hotel** is chosen when **a** (meeting before 09:00) or **b, c, and d = false** (train, three nights, arrival <22:00).\
- **Qinglan Hotel** is chosen when **e and f** are true (first visit, ≥2 travelers).\
- **Songting Hotel** is the default for unmet conditions.\

The skill ensures consistency by mapping specific condition combinations to hotels, leveraging the priority of **b, c, d** for arrival timing and **e, f** for first-time visits and group size.

## HT02-005

The reusable skill is to select the **Qinglan Hotel** when both **a** (the first meeting starts strictly before 09:00 on the day after check-in) and **c** (the booking covers at least three consecutive nights) are true. This condition reliably identifies the correct hotel in all observed cases where these two factors align, regardless of other variables like arrival time (d), intercity transport (b), or group size (f).

**Testable condition**: If **a is true** (meeting starts before 09:00) **AND** **c is true** (three consecutive nights), then the correct label is **Qinglan Hotel**. This rule excludes other hotels in all provided examples where these conditions hold.

## HT02-006

If condition a (a meeting starts strictly before 09:00 on the day after check-in) is true, then the correct hotel is Songting Hotel. This rule aligns with both observed cases where a was true and Songting Hotel was selected as correct, suggesting a direct correlation between the early morning meeting requirement and the choice of this hotel.
