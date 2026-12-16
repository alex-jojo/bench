# L1 Skill Library

## HT01-001

**Revised Skill:**\
If the lead guest is visiting the city for the first time (e is true) and either the meeting starts strictly before 09:00 (a is true) or the hotel arrival is at or after 22:00 on the check-in date (d is true), then the correct hotel is not Hechuan Hotel.\

**Target Label:** Hechuan Hotel\
**Condition on Public Facts:**\
The rule explicitly excludes Hechuan Hotel when **e is true and (a is true OR d is true)**. In all other cases, the rule does not apply, and the correctness of "Hechuan Hotel" depends on unobserved factors (e.g., b, c, f).\

**Predicted Correctness:**\
If the input satisfies **e and (a OR d)**, the label "Hechuan Hotel" is incorrect. Otherwise, the rule does not apply, and the label may or may not be correct based on unobserved conditions.\

**Uncertainty:**\
The rule does not address scenarios where **e is true but neither a nor d is true**, or where **other conditions (b, c, f)** are critical. These cases remain unobserved and could influence the correct label.\

**Key Observations:**\
- The rule aligns with the in_bucket records where **e and (a OR d)** are true, excluding Hechuan Hotel as expected.\
- The cross_feedback counterexample (e true, a and d false) highlights gaps in the rule, as the correct label was not Hechuan, but the rule does not apply.\
- No further counterexamples were found, leaving uncertainty about unobserved conditions.

## HT01-002

The reusable skill is to prioritize hotels based on the lead guest's intercity transportation method (train) and the number of consecutive nights, with the train condition taking precedence when met. Specifically, if the lead guest arrives by train (b = true) and the stay includes at least three consecutive nights (c = true), select the hotel associated with these conditions. If the lead guest arrives by train (b = true) but the stay is shorter than three nights (c = false), default to the hotel linked to the arrival time cutoff (d). This rule accounts for the examples where train travel and multi-night stays were key factors, excluding incorrect submissions like "Songting Hotel" and "Yunbo Hotel" in the given cases. The skill is testable by checking the intercity leg and stay duration first, then applying the arrival time rule as a fallback.

## HT01-003

**Revised Skill:**\
The target label is **Yunbo Hotel**, which should be excluded when **d = true (arrival after 22:00)** and **a = true (meeting before 09:00 the next day)**. This aligns with in_bucket records where Yunbo was incorrectly selected under these conditions. Cross_feedback reveals that **Hechuan Hotel** was also invalid in overlapping scenarios involving **e = true (first visit)**, **d = true**, and **a = true**, but these cases are not fully resolved.\

**Condition:**\
If **d = true and a = true**, select any hotel except Yunbo.\

**Predicted Correctness:**\
- **Yunbo Hotel**: False (invalid in d+a=true cases).\
- **Other hotels (Hechuan, Songting, Qinglan)**: Uncertain (cross_feedback shows inconsistencies, particularly when e = true).\

**Uncertainty:**\
The rule prioritizes excluding Yunbo in d+a=true scenarios. However, cross_feedback indicates that other hotels may also be invalid in specific combinations (e.g., d+a+e=true), but these cases lack consistent patterns. Thus, the revised skill confirms Yunbo's exclusion in d+a=true cases but leaves other hotels' validity unresolved.

## HT01-004

The revised skill selects **Hechuan Hotel** when **a is true** (meeting starts strictly before 09:00 the day after check-in) **and** **d is false** (arrival before 22:00 on the check-in date). If **c is true** (three consecutive nights) **and** **d is true** (arrival at or after 22:00), it also selects Hechuan Hotel. Otherwise, it defaults to **Qinglan Hotel** when **e is true** (first visit) **and** **f is true** (multiple travelers). This rule accounts for counterexamples by prioritizing arrival timing and first-visit status for overrides.

**Target Label**: Hechuan Hotel\
**Condition**: If (a is true AND d is false) OR (c is true AND d is true), then Hechuan Hotel. Else, if e is true AND f is true, Qinglan Hotel.\
**Predicted Correctness**: True for in_bucket cases where a/c and d align, False for counterexamples where e/f override.

## HT01-005

The reusable skill is determined by evaluating the following conditions in order:\
1. **If the meeting starts strictly before 09:00 on the day after check-in (a = true)**, select **Qinglan Hotel**.\
2. **If the lead guest arrives by train (b = true) and this is their first visit (e = true)**, select **Qinglan Hotel**.\
3. **If the stay is three consecutive nights (c = true) and arrival is at or after 22:00 on the check-in date (d = true)**, select **Yunbo Hotel**.\
4. **If there are at least two people on the trip (f = true)**, select **Hechuan Hotel**.\
5. **If none of the above conditions apply**, default to **Qinglan Hotel**.\

This rule prioritizes the earliest true condition, ensuring consistency with the observed correct labels. For example, trips with early meetings (a = true) or first-time train arrivals (b + e = true) consistently select Qinglan, while trips with late arrivals and three-night stays (c + d = true) select Yunbo, and trips with multiple travelers (f = true) select Hechuan. The default ensures Qinglan is chosen when no other conditions are met.

## HT01-006

The revised skill is: **If condition a (meeting starts strictly before 09:00 on the day after check-in) is true, select Qinglan Hotel. If condition a is false but condition d (arrival at or after 22:00 on the check-in date) is true, select Qinglan Hotel. If both a and d are false but condition b (train arrival) is true, select Yunbo Hotel. Otherwise, use the default hotel (Songting or Hechuan, depending on unobserved cases).**\

**Target label:** Qinglan Hotel (when a or d is true) or Yunbo Hotel (when b is true and a/d are false).\
**Condition on public facts:** Evaluate conditions in order: **a** (meeting time), **d** (arrival time), **b** (train arrival). The first true condition determines the hotel.\
**Predicted correctness:** For the in_bucket record, the correct label was **Yunbo Hotel** (b true, a/d false). For cross_feedback records, the correct label was **Qinglan Hotel** when a or d was true, and **Yunbo Hotel** was incorrect in those cases. The rule now accounts for prioritizing meeting time (a) and arrival time (d) over train arrival (b), aligning with observed patterns.\

**Uncertainty:** The default hotel (Songting/Hechuan) remains unobserved in the data. If a, d, and b are all false, the selection depends on unrecorded factors.
