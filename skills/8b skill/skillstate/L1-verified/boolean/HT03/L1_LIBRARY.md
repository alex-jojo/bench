# L1 Skill Library

## HT03-001

**Revised Skill:**\
The hotel selection prioritizes three conditions in order:\
1. **If the meeting starts before 09:00 (a = true) AND the arrival is after 22:00 (d = true)**, select **Yunbo Hotel**.\
2. **If the lead guest arrives by train (b = true) AND the stay spans three consecutive nights (c = true)**, select **Qinglan Hotel**.\
3. **If the lead guest is visiting for the first time (e = true) AND the trip includes at least two people (f = true)**, select **Hechuan Hotel**.\
Default: **Songting Hotel**.\

**Target Label:** **Yunbo Hotel** (for conditions a and d true).\
**Predicted Correctness:** True for a and d true; false for conflicting cases (e.g., b and c true overriding a and d).\

**Key Rationale:**\
- **Yunbo Hotel** is chosen when a and d are true, aligning with cross_feedback examples where this combination was correct.\
- **Qinglan Hotel** is reserved for train arrivals (b = true) with three-night stays (c = true), addressing cases where previous rules failed.\
- **Hechuan Hotel** is selected for first-time visitors (e = true) with group trips (f = true), resolving contradictions in cross_feedback data.\
- **Songting Hotel** is the default for all other scenarios.\

**Uncertainty:**\
- The interaction between b (train arrival) and c (three-night stay) remains ambiguous in some cases.\
- The role of f (group size) in overriding other conditions is not fully validated.\

This structure ensures all six facts (a, b, c, d, e, f) are used once across conditions, resolving contradictions in cross_feedback data.

## HT03-002

**Revised Skill**:\
The correct hotel is determined by prioritizing the lead guest's arrival method (condition b) and the meeting time (condition a). **Qinglan Hotel** is selected when **b (train arrival)** is true **and** **a (meeting before 09:00)** is true **and** **d (arrival after 22:00)** is true. This aligns with the observed pattern where Qinglan was correct in scenarios involving train arrivals, early meetings, and late arrivals (after 22:00). The rule excludes Qinglan when **d is false** (arrival before 22:00) or **f (group size ≥2)** is true.\

**Target Label**: Qinglan Hotel\
**Condition**: If **b (train arrival)** is true **and** **a (meeting before 09:00)** is true **and** **d (arrival after 22:00)** is true, then **Qinglan Hotel** is correct.\
**Predicted Correctness**: True for cases meeting these conditions, false otherwise.\

**Uncertainty**:\
- Scenarios where **d is false** (arrival before 22:00) or **f is true** (group size ≥2) remain unresolved, as counterexamples show conflicting outcomes.\
- The role of **e (first visit)** and **c (three consecutive nights)** is unobserved, leaving their impact on selection unclear.\

**Key Adjustments**:\
- The original rule incorrectly prioritized **d being false** for Qinglan. Counterexamples show that **d being true** (arrival after 22:00) is a critical factor.\
- The revised rule explicitly ties Qinglan to **b, a, and d** being true, reflecting the observed pattern in cross_feedback.

## HT03-003

**Revised Skill:**\
The target label is **Hechuan Hotel** when the booking covers at least three consecutive nights (c = true). If the lead guest is visiting the city for the first time (e = true) and arrives by train (b = true), select **Songting Hotel**. If the arrival time is before 22:00 on the check-in date (d = false), select **Songting Hotel**. Otherwise, default to **Qinglan Hotel**. This rule prioritizes three-night stays (c = true) over first-time train arrivals (e = true and b = true) and arrival times (d = false), aligning with observed cases where three-night stays corresponded to Hechuan, first-time train arrivals to Songting, and defaults to Qinglan in non-matching scenarios.\

**Condition:**\
If the booking spans three consecutive nights (c = true), select **Hechuan Hotel**. If the lead guest’s first visit (e = true) and arrives by train (b = true), or the arrival time is before 22:00 (d = false), select **Songting Hotel**. Otherwise, default to **Qinglan Hotel**.\

**Predicted Correctness:**\
This rule excludes Songting Hotel in scenarios where c = true, ensuring alignment with observed outcomes. However, the exact mapping of d remains uncertain in some cases, leaving unobserved scenarios open.

## HT03-004

**Revised Skill**\
The target label is **Yunbo Hotel**, but the selection logic must be adjusted to prioritize conditions **b**, **e**, and **f** when **a**, **c**, or **d** are false.\

**Condition**:\
1. **Exclude Yunbo Hotel** if **a**, **c**, or **d** is true.\
2. If all of **a**, **c**, and **d** are false, evaluate the remaining conditions **b**, **e**, and **f** in order:\
   - If **b** is true (train arrival), select **Songting Hotel**.\
   - If **e** is true (first visit), select **Hechuan Hotel**.\
   - If **f** is true (multiple travelers), select **Qinglan Hotel**.\
   - If none of **b**, **e**, or **f** apply, default to **Yunbo Hotel**.\

**Predicted Correctness**:\
- **Correct** when **a**, **c**, or **d** are false and no other conditions (b, e, f) override.\
- **Uncertain** when multiple conditions (e.g., **b** and **f**) apply simultaneously.\

**Key Adjustments**:\
- The original default to **Yunbo Hotel** when **a**, **c**, and **d** are false is invalid, as cross-feedback examples show that **b**, **e**, or **f** override this.\
- Mapping conditions **b**, **e**, and **f** to specific hotels (Songting, Hechuan, Qinglan) aligns with observed correct outcomes in cross-feedback.\
- The revised rule explicitly prioritizes **b**, **e**, and **f** to resolve ambiguities in the original logic.\

This revised skill ensures **Yunbo Hotel** is selected only when no overriding conditions (a, c, d) or competing conditions (b, e, f) apply.

## HT03-005

The revised skill is: **If the first meeting starts strictly before 09:00 on the day after check-in (fact a is true) and the booking covers at least three consecutive nights (fact c is true), and the lead guest arrives by intercity train (fact b is true), the required hotel is Qinglan Hotel.** This rule aligns with the cross_feedback example where all three conditions (a, c, b) are true, and the correct label is Qinglan Hotel. The in_bucket example, where a and c are true but b is false, correctly selects Hechuan Hotel, indicating that b is a critical differentiator.

**Target Label:** Hechuan Hotel (when a and c are true, b is false)\
**Condition:** (a AND c) is true AND b is false\
**Predicted Correctness:** True if a and c are true and b is false; false otherwise.\

The rule prioritizes fact a (meeting time) and fact c (consecutive nights) as primary criteria, but fact b (arrival method) acts as a secondary modifier. Remaining uncertainty exists for cases where b is true (train) and a/c are true, or when other conditions (e.g., d, e, f) are critical but not explicitly tested in the evidence.

## HT03-006

The correct hotel is determined by the first true condition in the ordered sequence of **a (meeting before 09:00)**, **b (train arrival)**, and **c (three consecutive nights)**. If none are true, the default is **Songting Hotel**. This prioritizes early meetings, train arrivals, and multi-night stays to select the appropriate hotel. In the example, **a** was true (meeting at 08:20), triggering **Qinglan Hotel** as the correct choice.

**Testable condition**:\
If **a** is true, select **Qinglan Hotel**. If **a** is false but **b** is true, select **Yunbo Hotel**. If **a** and **b** are false but **c** is true, select **Hechuan Hotel**. Otherwise, default to **Songting Hotel**.\

This rule aligns with the example where **a** (meeting before 09:00) directly influenced the selection, ensuring consistency across similar scenarios.

## HT03-007

**Revised Skill:**\
The correct hotel selection prioritizes the **Songting Hotel** when the lead guest arrives by **train (b = true)**, it is their **first visit to the city (e = true)**, and they are **traveling alone (f = false)**. This combination aligns with the in_bucket records where Songting was correct. However, when additional factors like the number of travelers (f), stay duration (c), or arrival time (d) differ, the correct hotel varies. For example, if the lead guest has visited before (e = false), arrival time (d) or stay duration (c) may override the default selection.\

**Condition:**\
If **(b = true AND e = true AND f = false)**, select **Songting Hotel**.\
If **(e = false)**, evaluate **d (arrival time)** and **c (stay duration)** to determine the hotel.\

**Predicted Correctness:**\
- **True** for in_bucket cases where b = true, e = true, and f = false.\
- **False** for cross_feedback cases where e = true but f = true (e.g., multiple travelers) or e = false with conflicting d/c values.\
- **Uncertain** for cases where e = true but f, c, or d differ, as cross_feedback shows conflicting outcomes.\

**Target Label:** Songting Hotel\
**Condition:** (b = true AND e = true AND f = false)\
**Predicted Correctness:** True for in_bucket cases, False for cross_feedback cases with e = true and f = true or e = false.

## HT03-008

The revised skill selects **Yunbo Hotel** when **the lead guest arrives by train (b is true)** and **at least one of the following is true**:\
- Arrival after 22:00 on the check-in date (d is true),\
- The stay spans three consecutive nights (c is true),\
- There are at least two travelers (f is true).\

This condition excludes cases where the lead guest arrives by coach (b is false) or when the required factors (d/c/f) are unmet, even if other conditions (like first visit or meeting times) might influence the choice.\

**Target Label**: Yunbo Hotel\
**Predicted Correctness**: True (when the condition is met)\
**Uncertainty**: Cases where the lead guest arrives by coach (b is false) or the required factors (d/c/f) are unmet, as these scenarios may involve other hotels (e.g., Hechuan, Songting) based on unobserved criteria.\

This revised rule aligns with the correct submissions in the in_bucket records and avoids the counterexamples by explicitly requiring train arrival (b) as a prerequisite for Yunbo Hotel selection.
