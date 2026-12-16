# L1 Skill Library

## HT05-001

The reusable skill is to prioritize conditions **a**, **b**, and **c** in order, selecting the hotel corresponding to the first true condition. If none are met, default to **Qinglan Hotel**. The correct hotel is determined by:\
- **Condition a (meeting before 09:00)** → **Yunbo Hotel** (when true).\
- **Condition b (train arrival)** → **Hechuan Hotel** (when true).\
- **Condition c (3 consecutive nights)** → **Songting Hotel** (when true).\
- **Default** → **Qinglan Hotel** (if all three conditions are false).\

This rule aligns with the observed patterns where submissions for **Qinglan Hotel** were incorrect, implying the correct hotels for conditions **a**, **b**, and **c** are **Yunbo**, **Hechuan**, and **Songting**, respectively. The default remains **Qinglan Hotel** for scenarios where none of the conditions apply.\

**Testable condition**: If the first true condition among **a**, **b**, or **c** is met, select the corresponding hotel (Yunbo for **a**, Hechuan for **b**, Songting for **c**). Otherwise, choose **Qinglan Hotel**.

## HT05-002

The reusable skill is: **If condition a (a meeting starts strictly before 09:00 on the day after check-in) is true, the correct hotel is not "Songting Hotel."** This rule aligns with both observations, where condition a was true in both cases, and the submitted label "Songting Hotel" was incorrect. The skill avoids selecting Songting when a meeting begins before 09:00, ensuring alignment with the correct hotel selection based on this specific timing constraint.

## HT05-003

**Skill:** If the lead guest arrives at or after 22:00 on the scheduled check-in date (d = true) and the trip is the first visit to the destination (e = true), the required hotel is **Songting Hotel**.\

**Rationale:**\
The example input satisfies **d = true** (arrival at 23:10) and **e = true** (first visit). The submitted label "Yunbo Hotel" was incorrect, implying the correct hotel must align with these conditions. Since **d** and **e** are both true, the rule prioritizes **Songting Hotel** as the correct choice, rejecting "Yunbo" and other options. This condition is testable and avoids conflicts with other facts (e.g., **b = true** for train arrival, which might otherwise trigger a different hotel). The skill ensures alignment with arrival timing and first-time visitor status, which are critical for logistical coordination.

## HT05-004

The reusable skill is: **When the lead guest's first visit to the destination city (e) is true and the hotel arrival is before 22:00 on the check-in date (d is false), select the Hechuan Hotel.**\

This rule aligns with all three observations:\
1. **First input**: e (first visit) and d (arrival at 20:30) are true → Hechuan.\
2. **Second input**: e (first visit) and d (arrival at 20:30) are true → Hechuan.\
3. **Third input**: e (first visit) and d (arrival at 19:30) are true → Hechuan.\

The condition prioritizes the lead guest’s first visit (e) and early arrival (d false) as key factors, ensuring consistency across scenarios where these criteria are met.

## HT05-005

The skill is: If the lead guest arrives by train (b = true) or the first meeting starts before 09:00 (a = true), select Qinglan Hotel. This condition aligns with all three observations where Qinglan was correct, as each case met either b (train arrival) or a (early meeting). The priority of conditions ensures that the first true condition (a or b) directly maps to Qinglan, overriding other factors like arrival time (d) or stay length (c).

## HT05-006

The reusable skill is to prioritize the condition **a** (meeting starts strictly before 09:00 on the day after check-in) as the deciding factor. If this condition is true, the **Songting Hotel** is selected, regardless of other factors. This aligns with the example where the meeting at 08:30 triggered the correct choice, suggesting that early morning meetings directly influence the hotel selection. The skill assumes that **a** is the highest priority condition in the evaluation sequence, overriding other conditions like arrival time (d) or first-time visits (e). This rule is testable: if **a** is true, the label must be **Songting Hotel**; otherwise, other conditions or the default apply.

## HT05-007

The reusable skill is to select **Yunbo Hotel** when **any of the conditions a (meeting before 09:00), b (intercity leg is train), or d (arrival at or after 22:00 on check-in date)** is true. This rule aligns with all three observed cases where Yunbo Hotel was correct, as each instance satisfied at least one of these conditions. The order of evaluation (a → b → d) ensures the first true condition determines the choice, and the presence of any true condition among these three consistently maps to the correct label.

**Skill:** If **a is true**, **b is true**, or **d is true**, then **Yunbo Hotel** is the correct choice.
