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

**Revised Skill:**\
The correct hotel selection depends on whether the lead guest arrives by train (condition b = true) and whether it is their first visit to the city (condition e = true). If both are true, select **Songting Hotel**. If the stay includes three consecutive nights (condition c = true), select **Yunbo Hotel**. If neither condition applies, default to **Qinglan Hotel**. This rule prioritizes train arrivals and first visits to ensure alignment with observed cases where Songting was correct, while addressing multi-night stays with Yunbo.\

**Target Label:** Songting Hotel\
**Condition:** If (b = true AND e = true), select Songting Hotel.\
**Predicted Correctness:** True for cases where the lead guest arrives by train and it is their first visit, and false otherwise.\

**Rationale:**\
- The cross_feedback examples show that **Songting Hotel** is correct when the lead guest arrives by train (b = true) and it is their first visit (e = true), regardless of stay duration.\
- Cases where the stay is three nights (c = true) but the correct answer was Songting suggest that **c** is not the sole determinant.\
- The original rule's prioritization of **c** over **b** and **e** was incorrect, as train arrivals and first visits consistently correlate with **Songting**.\
- The revised condition explicitly ties **Songting** to **b** and **e**, ensuring alignment with observed data.\

**Uncertainty:**\
- Cases where **b = true** but **e = false** (e.g., returning guests) may require further refinement to determine whether **Yunbo** or **Qinglan** is appropriate.\
- The role of **d** (arrival time) and **f** (number of travelers) remains unobserved in the data.

## HT12-003

The reusable skill is: **If the first meeting starts strictly before 09:00 on the day after check-in (a = true), then the correct hotel is not "Songting Hotel."** This rule is derived from observing that all three incorrect submissions (marked "Songting Hotel") involved a meeting starting before 09:00 (a = true). The rejection of "Songting Hotel" in these cases implies that when a is true, the correct hotel must be one of the other three options (Yunbo, Hechuan, or Qinglan). The condition a directly triggers a rejection of "Songting Hotel," aligning with the observed pattern of incorrect submissions. This rule is testable by checking whether the meeting time (a) meets the threshold, and if so, excluding "Songting Hotel" as the correct choice.

## HT12-004

The correct hotel selection depends on the interplay between the lead guest's first visit (e) and the meeting's early start time (a). When both **e** (first visit) and **a** (meeting before 09:00) are true, the submitted label "Yunbo Hotel" is invalid. This suggests that **e AND a** conditions prioritize a hotel with early check-in flexibility and amenities for first-time visitors, excluding Yunbo. The skill is: **If the lead guest is on their first visit (e) and the meeting starts before 09:00 (a), select a hotel other than Yunbo**. This rule rejects Yunbo in such scenarios, aligning with the observed incorrect submission.

## HT12-005

The reusable skill is: **If the first meeting after check-in starts strictly before 09:00 (condition a is true), select the Hechuan Hotel.** This rule aligns with the observed example where a true condition a (08:30 meeting) corresponded to the correct label "Hechuan Hotel." It prioritizes early morning meetings as a decisive factor, overriding other conditions like arrival time or group size. This testable condition ensures consistency in selecting Hechuan Hotel for trips with pre-09:00 meetings, regardless of other variables.

## HT12-006

The revised skill is: **If condition a (a meeting starts strictly before 09:00 on the day after check-in) is true, the correct hotel is Qinglan Hotel. If condition e (this is the lead guest's first visit to the destination city) is true, the correct hotel is Hechuan Hotel. If condition c (the booking covers at least three consecutive nights) is true, the correct hotel is Songting Hotel. If none of these conditions are met, the default is Qinglan Hotel.**

**Target Label:** Qinglan Hotel\
**Condition:** If condition a is true, Qinglan Hotel is selected. If condition e is true, Hechuan Hotel is selected. If condition c is true, Songting Hotel is selected. If none are true, default to Qinglan Hotel.\
**Predicted Correctness:** True (for cases where condition a is true, Qinglan Hotel is correct). However, this rule remains uncertain for scenarios where other conditions (e, c) override a, as evidenced by cross-feedback examples. The rule aligns with in_bucket cases but may conflict with cases where e or c are true and override a.

## HT12-007

The reusable skill is determined by evaluating the first true condition among the ordered facts, prioritizing **a (meeting before 09:00)**, then **b (train arrival)**, and finally **d (arrival after 22:00)**. If all are false, the default is **Qinglan Hotel**.

**Skill Rule**:\
If the lead guest’s first meeting after check-in starts **strictly before 09:00** (condition **a**), select **Songting Hotel**. If **a** is false but the lead guest arrives via **train** (condition **b**), choose **Yunbo Hotel**. If **a** and **b** are false but arrival is **after 22:00** (condition **d**), select **Hechuan Hotel**. Otherwise, default to **Qinglan Hotel**.\

This rule aligns with cases where **a** (early morning meetings) and **b** (train arrivals) are prioritized, while **d** (late-night arrivals) resolves ambiguity when **a** and **b** are false. The default ensures consistency when no conditions apply.
