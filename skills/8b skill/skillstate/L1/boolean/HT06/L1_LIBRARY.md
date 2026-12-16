# L1 Skill Library

## HT06-001

The reusable skill is to select **Yunbo Hotel** when **condition a (meeting starts before 09:00 on the day after check-in)** is true **and** **condition d (arrival at or after 22:00 on the check-in date)** is also true. This rule rejects "Hechuan Hotel" in such scenarios, as the example shows it was incorrectly selected despite meeting these criteria. The combination of early morning meetings and late-night arrivals likely aligns with Yunbo Hotel's operational flexibility, while Hechuan Hotel's constraints (e.g., check-in timing or amenities) make it unsuitable. This testable condition ensures the correct hotel is chosen when both a and d are true.

## HT06-002

The reusable skill is to prioritize the condition where the meeting starts strictly before 09:00 on the day after check-in (a = true) and the stay includes three consecutive nights (c = true), which together rule out Qinglan Hotel as the correct choice. This is because both instances with a = true and c = true had Qinglan as the submitted label, which was incorrect. The skill is: **If a is true and c is true, the correct hotel is not Qinglan**. This condition leverages the overlap of early morning meetings and extended stays to exclude Qinglan, aligning with the observed pattern of incorrect submissions.

## HT06-003

The correct hotel selection is determined by the first true condition among **a (meeting before 09:00)**, **b (train arrival)**, and **d (arrival after 22:00)**. If none of these are met, the default is **Songting Hotel**. Since all submissions were **Songting Hotel** and marked as incorrect, the rule implies that **Songting Hotel** is only correct when **a**, **b**, or **d** are false. Thus, the skill is: **If any of a, b, or d is true, the correct hotel is not Songting**. The first true condition among a, b, d determines the correct hotel, and Songting is only valid when all three are false.

**Testable Condition**: If the submitted label is **Songting Hotel**, it is correct **only if** none of the conditions **a**, **b**, or **d** are true. Otherwise, the correct hotel corresponds to the first true condition in the order **a → b → d**.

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

The reusable skill is selecting **Qinglan Hotel** when the lead guest arrives by train (condition b is true) **and** at least one of the following is true: the first meeting starts before 09:00 (a), the hotel arrival is after 22:00 on the check-in date (d), or the trip includes multiple travelers (f). This rule aligns with all observed correct selections where Qinglan Hotel was chosen, as it consistently satisfies the combination of train arrival (b) and at least one of the additional conditions (a, d, or f).

**Testable Condition**: If (b is true) **and** (a is true **or** d is true **or** f is true), then select **Qinglan Hotel**. This rule excludes other hotels by focusing on train arrival and specific timing/traveler-related criteria.

## HT06-007

The reusable skill is: **If the first meeting after check-in starts strictly before 09:00 (condition a) and the lead guest arrives via train (condition b), then select the Songting Hotel.** This rule aligns with the example where a is true (meeting at 08:30), b is true (high-speed train), and the default selection matches the correct label. The prioritization of condition a over other factors (like arrival time or stay duration) ensures consistency in selecting Songting Hotel for early-morning meetings.

## HT06-008

The reusable skill is: **If the trip involves a train arrival (b), a three-night stay (c), or a meeting starting before 09:00 on the day after check-in (a), select the Yunbo Hotel.** This rule aligns with the two correct observations, where both cases satisfied at least one of these conditions (train arrival, three nights, or early meeting). The skill prioritizes these factors to reliably choose Yunbo Hotel when they apply.
