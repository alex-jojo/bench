# L1 Skill Library

## HT07-001

**Revised Skill:**\
The target label is determined by the following conditions:\
1. **If (a AND b) is true**, select **Yunbo Hotel**.\
2. **If c is true and arrival is after 22:00 (d = true)**, select **Qinglan Hotel**.\
3. **If c is true and arrival is before 22:00 (d = false)**, select **Yunbo Hotel**.\
4. **Otherwise**, default to **Songting Hotel**.\

**Predicted Correctness:**\
- The rule avoids selecting **Hechuan Hotel** in all cases where conditions a, b, or c apply, as observed in counterexamples.\
- For cases where none of the conditions apply, **Songting Hotel** is selected by default.\

**Uncertainty:**\
- The interaction between **c** (three consecutive nights) and **a** (meeting before 09:00) remains ambiguous in some scenarios (e.g., when both c and a/b are true). However, the revised rule prioritizes **a AND b** over **c** to align with observed outcomes.\
- Cases where **d = true** (arrival after 22:00) and **c = true** are explicitly addressed to select **Qinglan Hotel**, resolving ambiguity in arrival timing.\

This rule aligns with the observed patterns in the data, ensuring **Hechuan Hotel** is excluded when conditions a, b, or c are met, while prioritizing **Yunbo** and **Qinglan** based on specific criteria.

## HT07-002

The reusable skill prioritizes conditions in the order **a > d > c > e > f**, selecting the hotel corresponding to the first true condition. If none apply, the default is chosen.

**Skill:** If the first meeting is strictly before 09:00 (a), choose the hotel meeting **a**. If not, check if arrival is at or after 22:00 (d). If not, check for three consecutive nights (c). If not, check if it's the lead guest's first visit (e). If not, check for multiple travelers (f). If all false, default to the remaining hotel.

**Testable Condition:** The correct hotel is determined by the first true condition in the order **a → d → c → e → f**, with the default as the fallback. This ensures alignment with the priority of early morning meetings (a) and arrival timing (d) over other factors.

**Rationale:** The submitted label (Qinglan Hotel) was incorrect in all cases, suggesting the correct hotel aligns with the first applicable condition. For example, in trips where **a** is true (e.g., 08:45 meeting), the correct hotel would prioritize **a**, while trips with **d** (arrival after 22:00) would prioritize **d**. This structure ensures consistency across scenarios.

## HT07-003

**Revised Skill:**\
The target label is **"Hechuan Hotel"**. The correct hotel is **Hechuan Hotel** if **condition b** (the lead guest's intercity leg is a train) is true. If **b** is false, check **conditions e and f** (first visit and at least two people). If both are true, **Yunbo Hotel** is correct. If **e and f** are false, check **condition d** (arrival after 22:00 on check-in date). If **d** is true, **Qinglan Hotel** is correct. If all conditions are false, **Songting Hotel** is the default.\

**Predicted Correctness:**\
- If **b** is true → **Hechuan Hotel** is correct.\
- If **b** is false and **e and f** are true → **Yunbo Hotel** is correct.\
- If **b** is false, **e and f** are false, and **d** is true → **Qinglan Hotel** is correct.\
- If all conditions are false → **Songting Hotel** is correct.\

**Uncertainty:**\
Cases where **b** is false, **e and f** are false, and **d** is false remain unresolved. The correct hotel may depend on unobserved factors (e.g., **a** or **c**). The original rule's focus on **e and f** was invalid, as counterexamples show **Hechuan Hotel** can be correct even when **e and f** are false.\

**Target Label:** "Hechuan Hotel"\
**Condition:** **b** is true (train arrival).\
**Predicted Correctness:** True (if **b** is true).\
**Uncertainty:** Cases where **b** is false and other conditions are unmet remain unresolved.

## HT07-004

The revised skill prioritizes conditions **b** (train arrival), **a** (meeting before 09:00), and **c** (three consecutive nights) in that order. If any of these conditions are true, the corresponding hotel is selected: **Hechuan Hotel** for **b**, **Songting Hotel** for **a**, or **Qinglan Hotel** for **c**. If all three are false, **Yunbo Hotel** is the default. This rule accounts for cases where train arrival (b) overrides earlier conditions (a) and ensures consistency with observed correct outcomes.

**Target label**: **Hechuan Hotel** (when **b** is true)\
**Condition**: If the lead guest arrives via train (b = true), select **Hechuan Hotel**.\
**Predicted correctness**: True for cases where **b** is true and no higher-priority condition applies.\

**Uncertainty**: The role of arrival time (d) and stay duration (c) remains ambiguous in some scenarios, as their impact on selection is not fully resolved by the current evidence.

## HT07-005

**Revised Skill:**\
The correct hotel selection prioritizes **Hechuan Hotel** when **b (train arrival)** and **d (arrival after 22:00 on check-in date)** are both true, or **a (meeting starts before 09:00 on the day after check-in)** and **d** are both true. If these conditions are not met, select **Yunbo Hotel** if **e (first visit)** is true, or **Songting Hotel** if **f (group size ≥2)** is true. If neither **e** nor **f** is true, the default is **Qinglan Hotel**.\

**Target Label:** Hechuan Hotel\
**Condition:**\
- If **(b AND d)** OR **(a AND d)** → **Hechuan Hotel**.\
- Else, if **e** is true → **Yunbo Hotel**.\
- Else, if **f** is true → **Songting Hotel**.\
- Else → **Qinglan Hotel**.\

**Predicted Correctness:**\
- True for in_bucket records meeting **Hechuan** conditions (e.g., train arrival + arrival after 22:00).\
- False for cross_feedback cases where **Hechuan** conditions are unmet but **Songting** or **Yunbo** should be selected (e.g., group size ≥2 without Hechuan conditions).\

**Key Adjustments:**\
- **Hechuan** requires **d (arrival after 22:00)** in conjunction with **b (train)** or **a (early meeting)** to avoid prior errors.\
- **Songting** is prioritized over **Yunbo** when **f (group size ≥2)** is true, even if **e** is false.\
- **Qinglan** is the default when **e** and **f** are both false, though no in_bucket examples match this scenario.\

**Uncertainty:**\
- Overlapping conditions (e.g., **b, a, d** all true) remain unresolved due to lack of explicit examples.\
- Cases where **f** is true but **Hechuan** conditions are unmet (e.g., car arrival + 23:10 arrival) are resolved by selecting **Songting**, but cross_feedback highlights potential mispredictions in such scenarios.

## HT07-006

The revised skill is: **If (d = false) AND (b = false) AND (c = false) AND (a = false), then select "Qinglan Hotel."** This condition ensures the default hotel is chosen only when the lead guest arrives before 22:00 (d = false), travels by flight (b = false), stays fewer than three nights (c = false), and the first meeting starts at or after 09:00 on the day after check-in (a = false).

**Target label:** Qinglan Hotel\
**Condition:** (d = false) AND (b = false) AND (c = false) AND (a = false)\
**Predicted correctness:** True\

**Uncertainty:** When (a = true), the correct hotel selection depends on additional factors (e.g., first visit, group size), which are not fully resolved by the current data. Other conditions (e, f) may influence the outcome, but their exact role remains unclear.

## HT07-007

The reusable skill is: If the lead guest's first meeting after check-in starts before 09:00 (a), or the lead guest arrives via train (b), or this is their first visit to the city (e), then **Songting Hotel** is the correct choice. This rule prioritizes these conditions in order, selecting Songting Hotel whenever any of them is true. The default (for cases where none apply) would be another hotel, but the provided data confirms Songting Hotel is correct when a, b, or e holds.

**Testable Condition**: If **a**, **b**, or **e** is true, then the correct label is **Songting Hotel**. This rule aligns with all four observations, where Songting Hotel was selected when at least one of these conditions was met.

## HT07-008

**Revised Skill:**\
The revised skill selects **Yunbo Hotel** when the trip includes **three consecutive nights (c)**, the **lead guest's first visit (e)**, and the **meeting starts after 09:00 (a false)**. This aligns with in_bucket examples where **c**, **e**, and **a** are true/false as specified. However, cross_feedback counterexamples show that other combinations (e.g., **c** false, **e** true, **a** true) lead to different hotels like **Hechuan** or **Songting**. The rule remains: **If c is true, e is true, and a is false, select Yunbo Hotel**.\

**Target Label:** Yunbo Hotel\
**Condition:** If the stay spans three consecutive nights (**c**), the lead guest is visiting the city for the first time (**e**), and the meeting starts after 09:00 (**a false**), then select **Yunbo Hotel**.\
**Predicted Correctness:** True (for in_bucket examples), but uncertain for cases where **c** or **e** are false.\

**Key Uncertainties:**\
- When **c** is false (e.g., stay <3 nights) or **e** is false (e.g., prior visits), the correct hotel selection depends on other factors (e.g., **b** for train arrivals, **d** for arrival time, or **f** for group size), which are not fully captured in the current condition.\
- Cross_feedback examples demonstrate that **a** being true (meeting before 09:00) or **b**/**d** being true can override the original condition, but the exact priority of these factors remains unclear.\

This rule is consistent with in_bucket examples but does not address all scenarios, leaving uncertainty in cases where **c** or **e** are false.
