# L1 Skill Library

## HT03-001

The reusable skill is to select the hotel based on whether the meeting starts before 09:00 (a) and the arrival is after 22:00 (d). If both conditions are true, the correct hotel is **Yunbo Hotel**. This rule aligns with the first two observations, where a and d were true, and the submitted label (Hechuan Hotel) was incorrect. The third observation, where a and d were false, would fall back to the default, but the focus here is on the cases where a and d are true.

**Testable Condition:** If the meeting starts strictly before 09:00 (a) and the arrival time is at or after 22:00 (d), then the correct hotel is **Yunbo Hotel**. This rule excludes the incorrect submission of Hechuan Hotel in the observed cases.

## HT03-002

The reusable skill is to **exclude Qinglan Hotel** when the first true condition among **a (meeting starts before 09:00)** or **b (lead guest arrives via train)** is met. This rule is derived from the observation that in both incorrect submissions, Qinglan was chosen despite these conditions being true, indicating it is not the correct selection for such scenarios.

**Testable condition**: If **a OR b** is true, then the correct hotel is **not Qinglan Hotel**. This rule avoids selecting Qinglan when the trip involves an early morning meeting or a train arrival, aligning with the observed pattern of incorrect submissions.

## HT03-003

The reusable skill is to prioritize hotels based on the lead guest's intercity transport method (b) and the duration of the stay (c). If the lead guest arrives by train (b = true), select **Yunbo Hotel**. If the stay spans three consecutive nights (c = true), select **Hechuan Hotel**. If neither applies, default to **Qinglan Hotel**. This rule aligns with the observed cases where train arrivals (b = true) corresponded to Yunbo, and three-night stays (c = true) to Hechuan, while the default (Qinglan) avoids the incorrect Songting Hotel in the first case.

**Testable Condition**:\
If the lead guest's final intercity leg is a train (b = true), select **Yunbo Hotel**. If the booking covers at least three consecutive nights (c = true), select **Hechuan Hotel**. Otherwise, default to **Qinglan Hotel**.\
This rule excludes Songting Hotel in scenarios where b or c are true, ensuring alignment with the observed outcomes.

## HT03-004

The reusable skill is to avoid selecting **Yunbo Hotel** when **any of the following conditions** are true:\
- **a** (a meeting starts strictly before 09:00 on the day after check-in),\
- **c** (a booking covers at least three consecutive nights),\
- **d** (hotel arrival is at or after 22:00 on the check-in date).\

This rule is derived from two observations where **Yunbo Hotel** was incorrectly submitted. In both cases, **a**, **c**, or **d** was true. The skill rejects **Yunbo Hotel** in these scenarios, as the correct hotel must align with the first true condition in the evaluation order, and **Yunbo** failed in both instances.

## HT03-005

The reusable skill is: **If the first meeting starts strictly before 09:00 on the day after check-in (fact a is true), the required hotel is Hechuan Hotel.** This condition directly aligns with the example where a is true (meeting at 08:59) and the correct label is Hechuan Hotel. The rule prioritizes fact a as the first condition, ensuring it overrides other potential criteria. This skill is testable by checking whether the meeting time precedes 09:00, which uniquely maps to Hechuan Hotel in the given context.

## HT03-006

The correct hotel is determined by the first true condition in the ordered sequence of **a (meeting before 09:00)**, **b (train arrival)**, and **c (three consecutive nights)**. If none are true, the default is **Songting Hotel**. This prioritizes early meetings, train arrivals, and multi-night stays to select the appropriate hotel. In the example, **a** was true (meeting at 08:20), triggering **Qinglan Hotel** as the correct choice.

**Testable condition**:\
If **a** is true, select **Qinglan Hotel**. If **a** is false but **b** is true, select **Yunbo Hotel**. If **a** and **b** are false but **c** is true, select **Hechuan Hotel**. Otherwise, default to **Songting Hotel**.\

This rule aligns with the example where **a** (meeting before 09:00) directly influenced the selection, ensuring consistency across similar scenarios.

## HT03-007

The reusable skill is to select the **Songting Hotel** when the lead guest arrives by **train (b = true)**, regardless of other conditions. This is supported by all four observations where the submitted label was correct, and the common factor is the train arrival (b = true). The rule prioritizes train travel (b) as the decisive condition, ensuring Songting Hotel is chosen in such cases.

**Testable Condition**: If the lead guest's intercity leg is a train (b = true), select the Songting Hotel. This rule excludes other hotels in scenarios where train arrival is confirmed, aligning with the observed pattern where Songting Hotel was consistently correct.

## HT03-008

The reusable skill is to select **Yunbo Hotel** when **either** (a) the arrival time is after 22:00 on the check-in date **and** the lead guest arrives by train **or** the stay spans at least three consecutive nights, **or** (b) the lead guest arrives by train **and** there are at least two travelers. This rule aligns with all four correct submissions, where Yunbo Hotel was chosen when these combinations of conditions (d + b/c or b + f) were met.

**Testable Condition**:\
If **(d is true AND (b is true OR c is true))** OR **(b is true AND f is true)**, then **Yunbo Hotel** is the correct choice. This excludes other labels for the given scenario.
