# L1 Skill Library

## HT11-001

The reusable skill is: **If the lead guest has visited the city before (e = true) and the arrival time is after 22:00 on the check-in date (d = true), select "Qinglan Hotel." If the meeting starts before 09:00 (a = true) and there are at least two people (f = true), select "Yunbo Hotel." Otherwise, default to "Songting Hotel."**

This rule aligns with the observations where Hechuan Hotel was incorrect. In the first case (e = true, d = true), Qinglan Hotel would be selected. In the second case (a = true, f = true), Yunbo Hotel would be selected, both differing from the submitted Hechuan Hotel. The skill prioritizes first-time visitors with late arrivals and early meetings with multiple travelers, avoiding the incorrect default.

## HT11-002

The skill involves prioritizing conditions related to arrival time (d) and meeting timing (a), as these are critical for aligning with the company's logistical requirements. Specifically, if the arrival time is after 22:00 (d = true), the hotel should accommodate late arrivals. If the first meeting starts strictly before 09:00 (a = true), the hotel must support early morning meetings. If neither condition is met, the default hotel (likely Hechuan Hotel) is selected. This approach ensures alignment with the company's need for seamless travel and meeting schedules, avoiding hotels like Qinglan Hotel, which failed in both observed cases. Testable condition: **If d is true (arrival ≥ 22:00) or a is true (meeting < 09:00), prioritize hotels with late-check-in or early-meeting compatibility. Otherwise, default to Hechuan Hotel.**

## HT11-003

The reusable skill is to **avoid selecting Songting Hotel when the lead guest arrives by train (b = true) and the arrival time is at or after 22:00 on the check-in date (d = true)**. This condition excludes Songting Hotel in scenarios where both b and d are true, as both observed cases with these factors had Songting incorrectly selected. The rule prioritizes train arrival (b) and late-night check-in (d) as critical differentiators, mapping to a non-Songting option.

## HT11-004

The correct hotel selection is determined by evaluating the conditions in order. If the meeting starts strictly before 09:00 (a is true) and the arrival is at or after 22:00 (d is true), choose **Hechuan Hotel**. If the lead guest arrives by train (b is true) and it's their first visit (e is true), choose **Qinglan Hotel**. If the stay spans at least three consecutive nights (c is true), choose **Songting Hotel**. The default (Yunbo Hotel) is used only when none of these conditions apply. This rule excludes Yunbo in scenarios where a and d are true or b and e are true, aligning with the observed incorrect submissions.

## HT11-005

The reusable skill is to select **Hechuan Hotel** when **any of the following conditions is true**:\
1. **a** (a meeting starts strictly before 09:00 on the day after check-in),\
2. **e** (the lead guest's first visit to the destination city),\
3. **c** (the booking covers at least three consecutive nights).\

If none of these conditions are met, the default (e.g., another hotel) is used. This rule aligns with all observed correct submissions, where Hechuan was chosen when at least one of these conditions held. The order of evaluation (a → e → c) ensures prioritization of earlier conditions, but the core logic hinges on the presence of **a, e, or c** being true.

## HT11-006

The reusable skill is to select **Yunbo Hotel** when the **hotel arrival time is at or after 22:00 on the check-in date** (condition `d = true`). This is the consistent pattern across all three observations where the correct label was "Yunbo Hotel". While other conditions (e.g., `a`, `b`, `f`) varied, the shared factor was `d = true` (arrival after 22:00), which directly aligns with the requirement to prioritize this hotel. This rule is testable and excludes other options when `d` is satisfied.
