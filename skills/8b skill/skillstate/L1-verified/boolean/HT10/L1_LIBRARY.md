# L1 Skill Library

## HT10-001

The reusable skill is to prioritize the first true condition among the three: **a (meeting before 09:00)**, **b (arrival by train)**, and **c (3+ consecutive nights)**. The correct hotel is determined by the first true condition in this order. If none are met, the default hotel is selected. The mapping is:\
- **Condition a (meeting before 09:00)** → **Yunbo Hotel**\
- **Condition b (arrival by train)** → **Songting Hotel**\
- **Condition c (3+ nights)** → **Qinglan Hotel**\
- **Default (none of a, b, c)** → **Hechuan Hotel**\

This rule ensures that the hotel aligns with the trip's urgency (early meeting), transportation mode (train), or duration (long stay), prioritizing these factors in sequence. The submitted label "Hechuan Hotel" was incorrect because it likely corresponded to the default case, but the actual conditions (e.g., train arrival or early meeting) required a different hotel.

## HT10-002

The reusable skill is to prioritize conditions **a (meeting before 09:00)**, **c (three consecutive nights)**, and **d (arrival at or after 22:00)** in that order. If none are met, default to **Qinglan Hotel**. This rule ensures the correct hotel is selected by aligning with the first true condition, which accounts for early meetings, extended stays, or late arrivals. Since the submitted label (Qinglan) was incorrect in all cases, the correct labels must correspond to the prioritized conditions (e.g., **Songting** for **a**, **Yunbo** for **c**, **Hechuan** for **d**).

**Testable Condition:**\
If **a** is true, select **Songting Hotel**. If **c** is true, select **Yunbo Hotel**. If **d** is true, select **Hechuan Hotel**. Otherwise, select **Qinglan Hotel**.\
This rule excludes **Qinglan Hotel** as the correct choice when any of the prioritized conditions are met, ensuring alignment with the observed outcomes.

## HT10-003

The reusable skill is: **When condition a (a meeting starts strictly before 09:00 on the day after check-in) is true, the correct hotel is not Yunbo Hotel.**\

This rule is derived from the observation that in the given case, condition a was met (meeting at 08:30), yet the submitted label "Yunbo Hotel" was incorrect. Since the first true condition (a) dictates the selection, the correct hotel must align with the logic of condition a, which excludes Yunbo in this scenario. This rule can be tested by verifying if other cases with condition a true also select non-Yunbo hotels.

## HT10-004

The skill is: If the first meeting after check-in occurs strictly before 09:00 (condition a is true), then the required hotel is **Hechuan Hotel**. This rule is derived from the example where a true condition a (meeting at 08:45) directly mapped to the correct label "Hechuan Hotel". It prioritizes early morning meetings as a decisive factor, overriding other conditions (e.g., b, c, d) due to the ordered evaluation. This testable condition aligns with the observed outcome in the provided trajectory.

## HT10-005

The skill is to select the Qinglan Hotel when the booking includes three consecutive nights (condition c) or when the meeting starts before 09:00 (condition a) and it is the lead guest's first visit (condition e). This rule aligns with all observed cases where Qinglan Hotel was correct, as it captures scenarios where either extended stays or early meetings combined with first-time visits necessitate this choice.

**Testable Condition**:\
If (c is true) OR (a is true AND e is true), then Qinglan Hotel is the correct selection.\

This rule prioritizes extended stays (c) and early meetings with first-time visits (a + e) as key factors, ensuring consistency across the provided examples.

## HT10-006

The reusable skill is: **If the meeting starts before 09:00 on the day after check-in (condition a) or the lead guest arrives by train (condition b), select the Songting Hotel.** This rule aligns with both observed cases where Songting Hotel was correct. In the first case, the meeting began at 08:30 (a true), and in the second, the lead guest arrived by high-speed train (b true). The rule excludes scenarios where neither a nor b applies, deferring to other conditions or the default.

## HT10-007

The reusable skill is determined by the combination of the lead guest's visit history (e) and the mode of arrival (b). If the lead guest has visited the city before (e = false) and arrives by train (b = true), select **Yunbo Hotel**. If the lead guest is visiting for the first time (e = true) and arrives by train (b = true), select **Qinglan Hotel**. This rule aligns with the observed patterns in the examples, where the correct hotel choice depends on these two factors.

**Testable Condition**:\
If the lead guest has visited the city before (e = false) and the arrival is by train (b = true), then the correct hotel is **Yunbo Hotel**. If the lead guest is visiting for the first time (e = true) and the arrival is by train (b = true), the correct hotel is **Qinglan Hotel**. This rule excludes other hotels based on these specific conditions.
