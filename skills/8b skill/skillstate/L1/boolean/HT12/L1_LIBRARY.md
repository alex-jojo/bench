# L1 Skill Library

## HT12-001

**Skill:**\
If the first meeting starts strictly before 09:00 on the day after check-in (**a** is true), select **Songting Hotel**. If the lead guest arrives via train (**b** is true), select **Yunbo Hotel**. If the booking covers at least three consecutive nights (**c** is true), select **Hechuan Hotel**. Otherwise, default to **Qinglan Hotel**.\

**Rationale:**\
The conditions are evaluated in order (a → b → c), and the first true condition determines the hotel. The historical submissions (all labeled "Hechuan Hotel") were incorrect, but the skill aligns with the observed patterns:\
- **a** (early meeting) → **Songting**\
- **b** (train arrival) → **Yunbo**\
- **c** (three nights) → **Hechuan**\
- Default (no a/b/c) → **Qinglan**\

This rule prioritizes meeting timing, arrival mode, and stay duration, which are critical factors in hotel selection. Unresolved alternatives (e.g., overlapping conditions) are preserved, as the skill is designed to test against the first applicable condition.

## HT12-002

The reusable skill is to select the hotel based on the lead guest's mode of arrival (train vs. flight) and the duration of the stay. If the lead guest arrives by train (condition b = true), prioritize a hotel that accommodates early arrivals (e.g., Hechuan Hotel). If the stay includes three consecutive nights (condition c = true), select a hotel optimized for extended stays (e.g., Yunbo Hotel). If neither condition applies, default to Qinglan Hotel. This rule leverages the distinction between train arrivals (b) and multi-night stays (c) to differentiate between hotels, ensuring the correct choice when the submitted label (Qinglan) is invalid.

**Testable condition:** If condition b (train arrival) is true, select Hechuan Hotel; if condition c (three consecutive nights) is true, select Yunbo Hotel; otherwise, default to Qinglan Hotel. This rule aligns with the observed cases where Qinglan was incorrect, as the correct hotels for train arrivals and multi-night stays would not be Qinglan.

## HT12-003

The reusable skill is: **If the first meeting starts strictly before 09:00 on the day after check-in (a = true), then the correct hotel is not "Songting Hotel."** This rule is derived from observing that all three incorrect submissions (marked "Songting Hotel") involved a meeting starting before 09:00 (a = true). The rejection of "Songting Hotel" in these cases implies that when a is true, the correct hotel must be one of the other three options (Yunbo, Hechuan, or Qinglan). The condition a directly triggers a rejection of "Songting Hotel," aligning with the observed pattern of incorrect submissions. This rule is testable by checking whether the meeting time (a) meets the threshold, and if so, excluding "Songting Hotel" as the correct choice.

## HT12-004

The correct hotel selection depends on the interplay between the lead guest's first visit (e) and the meeting's early start time (a). When both **e** (first visit) and **a** (meeting before 09:00) are true, the submitted label "Yunbo Hotel" is invalid. This suggests that **e AND a** conditions prioritize a hotel with early check-in flexibility and amenities for first-time visitors, excluding Yunbo. The skill is: **If the lead guest is on their first visit (e) and the meeting starts before 09:00 (a), select a hotel other than Yunbo**. This rule rejects Yunbo in such scenarios, aligning with the observed incorrect submission.

## HT12-005

The reusable skill is: **If the first meeting after check-in starts strictly before 09:00 (condition a is true), select the Hechuan Hotel.** This rule aligns with the observed example where a true condition a (08:30 meeting) corresponded to the correct label "Hechuan Hotel." It prioritizes early morning meetings as a decisive factor, overriding other conditions like arrival time or group size. This testable condition ensures consistency in selecting Hechuan Hotel for trips with pre-09:00 meetings, regardless of other variables.

## HT12-006

The reusable skill is: **If condition a (a meeting starts strictly before 09:00 on the day after check-in) is true, the correct hotel is Qinglan Hotel.**\

This rule aligns with both observed cases where Qinglan Hotel was selected when a meeting began before 09:00. The first true condition (a) overrides other factors, and Qinglan Hotel is consistently chosen in these scenarios. However, this rule does not account for other conditions (b, c, or the default) and may conflict if future cases with different conditions also select Qinglan Hotel.

## HT12-007

The reusable skill is determined by evaluating the first true condition among the ordered facts, prioritizing **a (meeting before 09:00)**, then **b (train arrival)**, and finally **d (arrival after 22:00)**. If all are false, the default is **Qinglan Hotel**.

**Skill Rule**:\
If the lead guest’s first meeting after check-in starts **strictly before 09:00** (condition **a**), select **Songting Hotel**. If **a** is false but the lead guest arrives via **train** (condition **b**), choose **Yunbo Hotel**. If **a** and **b** are false but arrival is **after 22:00** (condition **d**), select **Hechuan Hotel**. Otherwise, default to **Qinglan Hotel**.\

This rule aligns with cases where **a** (early morning meetings) and **b** (train arrivals) are prioritized, while **d** (late-night arrivals) resolves ambiguity when **a** and **b** are false. The default ensures consistency when no conditions apply.
