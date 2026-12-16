# L1 Skill Library

## HT01-001

The reusable skill is: **If the meeting starts strictly before 09:00 (a is true), the hotel arrival is at or after 22:00 on the check-in date (d is true), and the lead guest is visiting the city for the first time (e is true), then the correct hotel is not Hechuan Hotel.**

This rule aligns with all instances where "Hechuan Hotel" was submitted and marked incorrect. In these cases, the conditions a, d, and e were all true, suggesting the correct hotel must differ. The skill avoids Hechuan in scenarios where the trip requires early morning meetings, late-night arrivals, and a first-time visit, prioritizing hotels that accommodate these logistical constraints.

## HT01-002

The reusable skill is to prioritize hotels based on the lead guest's intercity transportation method (train) and the number of consecutive nights, with the train condition taking precedence when met. Specifically, if the lead guest arrives by train (b = true) and the stay includes at least three consecutive nights (c = true), select the hotel associated with these conditions. If the lead guest arrives by train (b = true) but the stay is shorter than three nights (c = false), default to the hotel linked to the arrival time cutoff (d). This rule accounts for the examples where train travel and multi-night stays were key factors, excluding incorrect submissions like "Songting Hotel" and "Yunbo Hotel" in the given cases. The skill is testable by checking the intercity leg and stay duration first, then applying the arrival time rule as a fallback.

## HT01-003

The reusable skill is to **avoid selecting "Yunbo Hotel" when the lead guest's arrival time (d) is after 22:00 on the check-in date and the first meeting starts strictly before 09:00 the following day (a is true)**. This pattern emerges from the two cases where "Yunbo Hotel" was submitted but marked incorrect: both involved a late arrival (d = true) and an early meeting (a = true). The skill leverages the interplay of arrival timing (d) and meeting scheduling (a) to exclude Yunbo in such scenarios, prioritizing hotels that align with these overlapping constraints.

## HT01-004

The reusable skill is to select the **Hechuan Hotel** when either the meeting starts strictly before 09:00 on the day after check-in (**a is true**) or the booking covers at least three consecutive nights (**c is true**). This rule aligns with both observations, where the first case satisfied **a** and the second satisfied **c**, leading to the correct selection of Hechuan Hotel in both instances. The skill prioritizes these conditions to ensure alignment with the company’s travel requirements for early meetings or extended stays.

**Testable Condition**: If **(a is true) OR (c is true)**, then the submitted label is **Hechuan Hotel**.

## HT01-005

The reusable skill is determined by evaluating the following conditions in order:\
1. **If the meeting starts strictly before 09:00 on the day after check-in (a = true)**, select **Qinglan Hotel**.\
2. **If the lead guest arrives by train (b = true) and this is their first visit (e = true)**, select **Qinglan Hotel**.\
3. **If the stay is three consecutive nights (c = true) and arrival is at or after 22:00 on the check-in date (d = true)**, select **Yunbo Hotel**.\
4. **If there are at least two people on the trip (f = true)**, select **Hechuan Hotel**.\
5. **If none of the above conditions apply**, default to **Qinglan Hotel**.\

This rule prioritizes the earliest true condition, ensuring consistency with the observed correct labels. For example, trips with early meetings (a = true) or first-time train arrivals (b + e = true) consistently select Qinglan, while trips with late arrivals and three-night stays (c + d = true) select Yunbo, and trips with multiple travelers (f = true) select Hechuan. The default ensures Qinglan is chosen when no other conditions are met.

## HT01-006

The reusable skill is: **If the lead guest's intercity leg is a train (condition b is true), select Yunbo Hotel.** This rule aligns with the observed case where a high-speed train (b = true) led to the correct label "Yunbo Hotel." The condition prioritizes train-based arrivals, as they trigger b = true, which overrides other factors like arrival time (d) or meeting timing (a). This rule is testable and excludes other hotels when b is true, as demonstrated in the example.
