# L1 Skill Library

## HT08-001

The skill is: **If the lead guest arrives by train (b = true) and the arrival time is after 22:00 on the check-in date (d = true), then the correct hotel is not Hechuan Hotel.**\

This rule explains both observations where Hechuan Hotel was submitted but marked incorrect. In both cases, the arrival method (train) and arrival time (after 22:00) align with the conditions, indicating the correct hotel selection should exclude Hechuan. The rule is testable by checking for the conjunction of **b = true** and **d = true**, which consistently correlates with the rejection of Hechuan Hotel in the provided examples.

## HT08-002

The skill is to reject "Qinglan Hotel" when either the stay spans three consecutive nights (condition c) or the hotel arrival occurs after 22:00 on the check-in date (condition d). This rule aligns with the observed cases where both instances had either c or d true, yet "Qinglan Hotel" was incorrectly selected. The condition ensures that hotels meeting these criteria are excluded from being chosen as Qinglan, preserving the correct alternative based on the feedback.

**Testable Condition:**\
If (c is true OR d is true), then the submitted label "Qinglan Hotel" is incorrect. This rule systematically excludes Qinglan in scenarios where either a three-night stay or late arrival (after 22:00) occurs, aligning with the historical feedback.

## HT08-003

The revised skill redefines the selection criteria by prioritizing **a (meeting before 09:00)** over **b (train arrival)** and **c (three consecutive nights)**, and adjusting the hotel mappings to align with observed correct outcomes. The conditions are evaluated in the order of **a**, **b**, **c**, and **default (Songting Hotel)**.

**Target Label:** Qinglan Hotel\
**Condition:** If the first meeting starts strictly before 09:00 (a = true), select **Qinglan Hotel**.\
**Predicted Correctness:** True (when a is true, Qinglan is correct).\

**Target Label:** Hechuan Hotel\
**Condition:** If the lead guest arrives by a train (b = true), select **Hechuan Hotel**.\
**Predicted Correctness:** True (when b is true, Hechuan is correct).\

**Target Label:** Yunbo Hotel\
**Condition:** If the booking covers at least three consecutive nights (c = true), select **Yunbo Hotel**.\
**Predicted Correctness:** True (when c is true, Yunbo is correct).\

**Target Label:** Songting Hotel\
**Condition:** If none of a, b, or c are true, default to **Songting Hotel**.\
**Predicted Correctness:** True (when all conditions are false).\

**Key Adjustments:**\
1. **Prioritization:** The revised rule prioritizes **a (meeting time)** over **b (train arrival)** and **c (three nights)**, as cross-feedback examples showed that meeting times (a) were critical for correct hotel selection.\
2. **Correct Mappings:**\
   - **a = true** → **Qinglan Hotel** (corrected from Yunbo in the original rule).\
   - **b = true** → **Hechuan Hotel** (retained, as train arrivals consistently mapped to Hechuan in valid cases).\
   - **c = true** → **Yunbo Hotel** (corrected from Qinglan in the original rule).\
3. **Eliminated Conflicts:** The original rule’s incorrect mappings (e.g., c → Qinglan) were replaced with mappings that align with cross-validated examples where three-night stays correctly mapped to Yunbo.\

**Uncertainty:**\
- The rule does not address scenarios where multiple conditions (e.g., a and b) are true simultaneously, leaving such cases unresolved.\
- The priority order of **a > b > c** is based on observed patterns, but further validation is needed for edge cases.

## HT08-004

**Skill:** When the lead guest arrives by train (condition b is true) and the trip includes at least three consecutive nights (condition c is true), the correct hotel is not Yunbo Hotel. This rule excludes Yunbo in scenarios where train arrival and multi-night stays are prioritized, aligning with the example where these conditions were met but Yunbo was incorrect.

**Testable Condition:** If (b is true) AND (c is true), then the label is not "Yunbo Hotel". This condition leverages the combination of train arrival and multi-night stays to reject Yunbo, ensuring the correct hotel is selected based on the prioritized conditions.

## HT08-005

The skill is to select the **Hechuan Hotel** when **three consecutive nights (c = true)** and either **a meeting starts before 09:00 (a = true)** or **arrival is at or after 22:00 (d = true)**. This condition consistently aligns with all five correct cases where Hechuan was chosen, as each scenario satisfies **c = true** and at least one of **a** or **d** being true. The rule prioritizes hotels that accommodate extended stays (≥3 nights) and aligns with early meetings or late arrivals, which likely reflect operational needs for flexibility or coordination.

**Testable condition:** If **c = true** (three consecutive nights) **AND** (**a = true** OR **d = true**), then select **Hechuan Hotel**.\
**Rejection:** This rule excludes Hechuan only when **c = false** or both **a = false** and **d = false**.

## HT08-006

The reusable skill is to select "Qinglan Hotel" when **condition a** (a meeting starts strictly before 09:00 on the day after check-in) is true. This aligns with the example where a is true, and the correct label is Qinglan Hotel. The rule prioritizes condition a over other conditions, as it is evaluated first. If a is true, Qinglan Hotel is the correct choice regardless of other conditions (e.g., b, c, or f). This rule is testable and excludes other hotels when a is satisfied.

## HT08-007

The target label is **Songting Hotel**. The condition is: **(a OR c) AND NOT d**. This means the hotel is selected if either (a) the meeting starts strictly before 09:00 on the day after check-in **or** (c) the stay spans three consecutive nights, **and** the hotel arrival is before 22:00 on the check-in date (i.e., **d is false**).

**Predicted correctness**: If the condition holds, Songting Hotel is selected. If the condition does not hold, the selection falls to other hotels (e.g., Hechuan, Qinglan, or Yunbo) based on additional unobserved rules.

**Uncertainty**: The revised rule does not account for other factors like the type of intercity leg (b) or the number of travelers (f), which may influence hotel selection in unobserved cases.
