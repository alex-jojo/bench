# L1 Skill Library

## HT07-001

The reusable skill is to prioritize hotels based on the combination of conditions **a** (meeting before 09:00) and **b** (train arrival) when both are true, or **c** (three consecutive nights) when true. If neither applies, default to another hotel. This rule avoids selecting **Hechuan Hotel** in cases where a and b are true or c is true, as both examples incorrectly chose it.

**Testable condition**:\
If **(a AND b)** is true, select **Yunbo Hotel**.\
If **c** is true, select **Qinglan Hotel**.\
Otherwise, use the default (e.g., **Songting Hotel**).\

This rule leverages the observed patterns where **Hechuan Hotel** was rejected despite meeting conditions that align with other hotels, ensuring alignment with the correct selection criteria.

## HT07-002

The reusable skill prioritizes conditions in the order **a > d > c > e > f**, selecting the hotel corresponding to the first true condition. If none apply, the default is chosen.

**Skill:** If the first meeting is strictly before 09:00 (a), choose the hotel meeting **a**. If not, check if arrival is at or after 22:00 (d). If not, check for three consecutive nights (c). If not, check if it's the lead guest's first visit (e). If not, check for multiple travelers (f). If all false, default to the remaining hotel.

**Testable Condition:** The correct hotel is determined by the first true condition in the order **a → d → c → e → f**, with the default as the fallback. This ensures alignment with the priority of early morning meetings (a) and arrival timing (d) over other factors.

**Rationale:** The submitted label (Qinglan Hotel) was incorrect in all cases, suggesting the correct hotel aligns with the first applicable condition. For example, in trips where **a** is true (e.g., 08:45 meeting), the correct hotel would prioritize **a**, while trips with **d** (arrival after 22:00) would prioritize **d**. This structure ensures consistency across scenarios.

## HT07-003

**Skill:** If either condition **a** (meeting starts before 09:00 on the day after check-in) or **b** (lead guest arrives via train, not coach/flight/car) is true, the correct hotel is not "Songting Hotel." This rule excludes "Songting Hotel" in scenarios where early morning meetings or train arrivals occur, aligning with the observed incorrect submissions for these cases.

**Testable Condition:**\
If **a** is true OR **b** is true, then the submitted label should not be "Songting Hotel."\
This condition leverages the observed pattern that both incorrect submissions (for "Songting Hotel") occurred when **a** or **b** was true, suggesting the correct hotel is selected based on other criteria (e.g., **c**, **d**, or **f**) in these scenarios.

## HT07-004

The reusable skill is to prioritize conditions **a** (meeting before 09:00), **b** (train arrival), and **c** (three consecutive nights) in that order. If any of these conditions are true, the corresponding hotel is selected: **Songting Hotel** for **a**, **Hechuan Hotel** for **b**, or **Qinglan Hotel** for **c**. If all three are false, **Yunbo Hotel** is the default. This rule excludes **Yunbo Hotel** when any of the prioritized conditions are met, as observed in the incorrect submissions where **Yunbo** was chosen despite **a** or **c** being true. The skill is testable by checking the first true condition among **a**, **b**, and **c** to determine the correct hotel.

## HT07-005

The reusable skill is to select **Hechuan Hotel** when **either a (meeting starts before 09:00 on the day after check-in)** or **b (train arrival)** is true. This rule aligns with all three observations where the correct choice was Hechuan Hotel, as these conditions were met in each case.

**Testable Condition:** If **a is true** OR **b is true**, then the correct hotel is **Hechuan Hotel**. This rule prioritizes scenarios requiring early morning meetings or train arrivals, ensuring alignment with the lead guest's travel logistics and meeting schedules.

## HT07-006

The reusable skill is: **When the lead guest arrives before 22:00 on the check-in date (d = false), the trip involves a flight (b = false), and the stay is for fewer than three consecutive nights (c = false), select "Qinglan Hotel" as the default.**\

This rule aligns with the observation where all three conditions (a, b, c) are false, triggering the default option. The key pattern is prioritizing the default hotel when arrival times, intercity travel modes, and stay duration do not meet any of the specific conditions. The testable condition is:\
**If (d = false) AND (b = false) AND (c = false), then the correct label is "Qinglan Hotel."**\
This excludes other hotels and ensures the default is applied in scenarios with no explicit matching criteria.

## HT07-007

The reusable skill is: If the lead guest's first meeting after check-in starts before 09:00 (a), or the lead guest arrives via train (b), or this is their first visit to the city (e), then **Songting Hotel** is the correct choice. This rule prioritizes these conditions in order, selecting Songting Hotel whenever any of them is true. The default (for cases where none apply) would be another hotel, but the provided data confirms Songting Hotel is correct when a, b, or e holds.

**Testable Condition**: If **a**, **b**, or **e** is true, then the correct label is **Songting Hotel**. This rule aligns with all four observations, where Songting Hotel was selected when at least one of these conditions was met.

## HT07-008

The reusable skill is to select **Yunbo Hotel** when the trip includes **three consecutive nights (c)** and the **lead guest's first visit (e)**, with the meeting starting **after 09:00** (a false). This pattern aligns with both observations, where the conditions **c** (three nights) and **e** (first visit) are true, and **a** (meeting before 09:00) is false. The skill prioritizes **c** as the decisive factor, ensuring Yunbo Hotel is chosen when the stay spans three consecutive nights, regardless of arrival time or transport type.

**Testable condition:** If the stay is for three consecutive nights (**c**) and the lead guest is visiting the city for the first time (**e**), and the meeting starts **after 09:00** (**a false**), then select **Yunbo Hotel**. This rule excludes other hotels in such scenarios, leveraging the overlap of these conditions in the provided examples.
