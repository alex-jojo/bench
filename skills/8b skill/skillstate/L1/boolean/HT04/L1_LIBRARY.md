# L1 Skill Library

## HT04-001

The reusable skill is to prioritize the condition **a (meeting before 09:00)** first. If true, select **Yunbo Hotel**. If false, check **b (train arrival)**; if true, select **Qinglan Hotel**. If false, check **c (three+ nights)**; if true, select **Songting Hotel**. If all false, default to **Hechuan Hotel**. This rule ensures that early meetings (a) override other factors, as they require immediate hotel readiness. The incorrect submission of **Hechuan Hotel** for a case with **a = true** (meeting at 08:20) confirms that **Yunbo Hotel** should be prioritized in such scenarios.

## HT04-002

The skill is to prioritize hotels based on the lead guest's first visit status and the mode of intercity travel. If the lead guest arrives by train (b) and it is their first visit to the city (e), the correct hotel is not Qinglan. This is because both observations involved train arrival (b) and either a first visit (e) or an early meeting (a), yet Qinglan was incorrectly selected. The rule excludes Qinglan in scenarios where train travel (b) aligns with either a first visit (e) or an early morning meeting (a), suggesting these conditions map to alternative hotels.\

**Testable condition**: If (b is true AND (e is true OR a is true)), then the correct hotel is not Qinglan. This rule accounts for the observed cases where Qinglan was incorrectly chosen despite meeting these conditions.

## HT04-003

The reusable skill is determined by prioritizing the lead guest's intercity arrival method (b) and the number of travelers (f). If the lead guest arrives by train (b = true), select **Hechuan Hotel**. If there are at least two people (f = true), select **Yunbo Hotel**. Otherwise, default to the hotel associated with the first true condition among a, c, or d. This rule aligns with the observed outcomes: **Hechuan Hotel** for train arrivals and **Yunbo Hotel** for group trips.

**Testable Condition:**\
If the lead guest arrives by train (b = true) or the trip includes at least two people (f = true), the correct hotel is **Hechuan Hotel** (for b) or **Yunbo Hotel** (for f), respectively. Otherwise, evaluate conditions a (early meeting), c (three nights), or d (arrival after 22:00) to select the matching hotel.

## HT04-004

**Skill:**\
If the lead guest arrives by train (b is true) and the hotel arrival is at or after 22:00 on the check-in date (d is true), then the correct hotel is not Yunbo Hotel.\

**Rationale:**\
In the first example, both conditions (b and d) are true, and the submitted label (Yunbo Hotel) was incorrect. This suggests that when these conditions overlap, Yunbo is not the optimal choice. The second example lacks both conditions (b and d are false), so the rule does not apply. The skill focuses on prioritizing hotels other than Yunbo in scenarios where train travel and late arrivals align, ensuring alignment with the lead guest's early morning meeting needs and potential logistical constraints.

## HT04-005

The reusable skill is to select the **Hechuan Hotel** when **any of the following conditions are met**:\
- The first meeting on the day after check-in starts **strictly before 09:00** (condition **a** is true).\
- The lead guest’s intercity leg is a **train** (condition **b** is true).\
- The booking covers **at least three consecutive nights** (condition **c** is true).\
- If all three conditions (a, b, c) are false, the default is **Hechuan Hotel**.\

This rule prioritizes early morning meetings, train arrivals, and extended stays, aligning with the observed pattern where Hechuan was consistently chosen across all cases. The default ensures coverage even when none of the specific conditions apply.

## HT04-006

The reusable skill is: **If the lead guest arrives by train (b is true) and the arrival time is after 22:00 (d is true), then Qinglan Hotel is the correct choice.** This condition prioritizes train arrival and late-night check-in, which aligns with the example where both factors were true, leading to the correct selection. The rule excludes other labels by focusing on these specific triggers, ensuring Qinglan is chosen when these conditions are met.

## HT04-007

The reusable skill is: **If the lead guest arrives by train (condition b is true), select the Songting Hotel.**

**Testable Condition:**\
When the lead guest's intercity leg is a train (b = true), the required hotel is **Songting Hotel**. This rule aligns with the first observation where the lead guest took a high-speed train (b = true) and the correct hotel was Songting. Other scenarios with different intercity modes (e.g., flight) or conditions (e.g., first visit) would trigger alternative rules or defaults. The skill prioritizes train arrivals as the decisive factor for selecting Songting, ensuring consistency across similar cases.
