# L1 Skill Library

## HT06-001

The reusable skill is to select **Yunbo Hotel** when **condition a (meeting starts before 09:00 on the day after check-in)** is true **and** **condition d (arrival at or after 22:00 on the check-in date)** is also true. This rule rejects "Hechuan Hotel" in such scenarios, as the example shows it was incorrectly selected despite meeting these criteria. The combination of early morning meetings and late-night arrivals likely aligns with Yunbo Hotel's operational flexibility, while Hechuan Hotel's constraints (e.g., check-in timing or amenities) make it unsuitable. This testable condition ensures the correct hotel is chosen when both a and d are true.

## HT06-002

The reusable skill is to prioritize the condition where the meeting starts strictly before 09:00 on the day after check-in (a = true) and the stay includes three consecutive nights (c = true), which together rule out Qinglan Hotel as the correct choice. This is because both instances with a = true and c = true had Qinglan as the submitted label, which was incorrect. The skill is: **If a is true and c is true, the correct hotel is not Qinglan**. This condition leverages the overlap of early morning meetings and extended stays to exclude Qinglan, aligning with the observed pattern of incorrect submissions.

## HT06-003

**Revised Skill**:\
The correct hotel selection is determined by the first true condition in the order **a → b → d**, with the following mappings:\
- **a (meeting before 09:00)** → **Hechuan Hotel**\
- **b (train arrival)** → **Qinglan Hotel**\
- **d (arrival after 22:00)** → **Qinglan Hotel**\
If none of these conditions are true, the default is **Songting Hotel**.\

**Target Label**: The correct hotel is determined by the first true condition in the specified order.\

**Predicted Correctness**:\
- If **a** is true → **Hechuan Hotel** is correct.\
- If **b** is true → **Qinglan Hotel** is correct.\
- If **d** is true → **Qinglan Hotel** is correct.\
- If all are false → **Songting Hotel** is correct.\

**Uncertainty**:\
- The exact mapping of conditions to hotels (e.g., why **b** and **d** both map to **Qinglan Hotel**) remains unobserved in the data.\
- Cases where **a**, **b**, and **d** overlap (e.g., both **b** and **d** true) are not explicitly tested.\

**Key Observations**:\
- All in_bucket records where **a**, **b**, or **d** were true were incorrectly labeled as **Songting Hotel**, aligning with the revised rule.\
- Cross_feedback examples confirm that **Hechuan Hotel** is correct when **a** is true and **Qinglan Hotel** is correct when **b** or **d** is true.\
- The default **Songting Hotel** is only valid when **a**, **b**, and **d** are all false, which is not explicitly tested in the data.

## HT06-004

The reusable skill is to prioritize hotels based on specific conditions related to the trip's arrival method, meeting timing, and stay duration. If **any of the following is true**:\
1. The first meeting starts strictly before 09:00 on the day after check-in (a),\
2. The lead guest arrives by train (b), or\
3. The stay includes at least three consecutive nights (c),\
then **Yunbo Hotel is not the correct choice**. This rule excludes Yunbo in scenarios where the trip involves early meetings, train travel, or extended stays, aligning with the observed pattern where submitted labels for these cases were incorrect. The default option (when all conditions are false) would then apply to other hotels.

## HT06-005

The reusable skill is to select **Hechuan Hotel** when the trip includes **three consecutive nights** of stay (**condition c**) and the lead guest is visiting the city for the first time (**condition e**). This aligns with both observed cases, where **c** and **e** were true, and the correct label was **Hechuan Hotel**. The rule prioritizes **c** (three consecutive nights) as the first true condition in the ordered evaluation, ensuring consistency across scenarios with overlapping conditions.\

**Testable condition**: If **c** (three consecutive nights) is true **and** **e** (first visit) is true, select **Hechuan Hotel**. This rule excludes other hotels by satisfying the first true condition in the ordered evaluation.

## HT06-006

**Revised Skill:**\
The target label is **Qinglan Hotel** when the lead guest arrives by train (condition **b** is true) **and** at least one of the following is true:\
- The first meeting starts strictly before 09:00 on the day after check-in (condition **a** is true),\
- The hotel arrival is at or after 22:00 on the check-in date (condition **d** is true),\
- **OR** the trip includes multiple travelers (condition **f** is true).\

However, this rule is **not universally valid**. Counterexamples exist where **b** is true and **a/d/f** is true, but the correct label is not Qinglan (e.g., when **f** is true and other conditions are met). These exceptions suggest the rule may require additional constraints, such as excluding cases where the lead guest has visited the city before (**e** is true) or when the stay is for fewer than three nights (**c** is false).\

**Predicted Correctness:**\
For the in_bucket records, the rule aligns with the observed correctness (all **true**). For cross_feedback records, the rule fails in cases where **b** is true and **a/d/f** is true but the correct label is not Qinglan. Thus, the rule is **partially valid** but incomplete.\

**Uncertainty:**\
The role of condition **e** (first visit) and the number of nights (**c**) remains unobserved in the data. The rule may need to exclude scenarios where **e** is true or **c** is false to avoid contradictions.

## HT06-007

The reusable skill is: **If the first meeting after check-in starts strictly before 09:00 (condition a) and the lead guest arrives via train (condition b), then select the Songting Hotel.** This rule aligns with the example where a is true (meeting at 08:30), b is true (high-speed train), and the default selection matches the correct label. The prioritization of condition a over other factors (like arrival time or stay duration) ensures consistency in selecting Songting Hotel for early-morning meetings.

## HT06-008

The reusable skill is: **If the trip involves a train arrival (b), a three-night stay (c), or a meeting starting before 09:00 on the day after check-in (a), select the Yunbo Hotel.** This rule aligns with the two correct observations, where both cases satisfied at least one of these conditions (train arrival, three nights, or early meeting). The skill prioritizes these factors to reliably choose Yunbo Hotel when they apply.
