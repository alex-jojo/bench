# L1 Skill Library

## HT07-001



The reusable skill is: **If the lead guest has visited the destination city before (e is true), then the correct hotel is not "Hechuan Hotel"**.  

**Testable Condition**:  
If condition **e** (first visit to the destination city) is **false**, then the label "Hechuan Hotel" is **not** the correct choice. This is supported by the two observations where the lead guest has visited the city before (e is true), and the correct label was false for "Hechuan Hotel". The rule excludes "Hechuan Hotel" when the lead guest has prior experience, aligning with the observed outcomes.  

**Rationale**:  
In both cases, the lead guest has visited the city before (e is true), and the correct label was false. This suggests that "Hechuan Hotel" is not selected when the lead guest has prior visits, likely due to pre-existing preferences or alternative criteria. The rule is testable by checking the truth of **e** and applying this exclusion.

## HT07-002



The reusable skill is determined by evaluating the first true condition among a, d, c, and b in sequence, with each condition mapping to a specific hotel. 

**Skill:**  
If **condition a** (meeting before 09:00 on the day after check-in) is true, the hotel is **Songting Hotel**. If **condition d** (arrival at or after 22:00 on check-in date) is true, the hotel is **Yunbo Hotel**. If **condition c** (booking for at least three consecutive nights) is true, the hotel is **Hechuan Hotel**. If **condition b** (train travel into city) is true, the hotel is **Qinglan Hotel**. If none apply, the default is **Qinglan Hotel**.  

**Rationale:**  
- **Condition a** (meeting before 09:00) prioritizes hotels with early check-in flexibility (Songting).  
- **Condition d** (arrival after 22:00) favors hotels accommodating late arrivals (Yunbo).  
- **Condition c** (three-night stay) aligns with hotels for extended stays (Hechuan).  
- **Condition b** (train travel) selects Qinglan for train-specific logistics.  
- The default (Qinglan) is used when no conditions apply, but this is overridden by the first true condition.  

**Testable Rule:**  
If the lead guest’s first meeting is before 09:00 on the day after check-in (**a**), choose **Songting Hotel**. If arrival is at or after 22:00 on check-in date (**d**), choose **Yunbo Hotel**. If the stay spans at least three nights (**c**), choose **Hechuan Hotel**. If the final intercity leg is a train (**b**), choose **Qinglan Hotel**. Otherwise, default to **Qinglan Hotel**.  

This rule systematically assigns hotels based on the first applicable condition, ensuring alignment with the problem’s constraints and feedback.

## HT07-003



The skill is that if the hotel arrival is after 22:00 (d is true), the lead guest has visited the city before (e is false), and the lead guest arrives by train (b is true), then the correct hotel is not "Songting Hotel". This is derived from the two cases where the submitted label was "Songting Hotel" but the correct label was false, and both cases met these conditions (d, e, and b). The condition checks for a combination of arrival timing, prior visit, and transportation mode to exclude Songting in such scenarios. 

**Testable Condition:**  
If **d** (arrival at or after 22:00) is true, **e** (first visit) is false, and **b** (train arrival) is true, then the correct hotel is not "Songting Hotel".

## HT07-004



The correct hotel selection depends on whether the lead guest is visiting the destination for the first time (e) and whether the hotel arrival is at or after 22:00 (d). If both conditions are true, the hotel is not Yunbo. This is supported by the two examples: in the first case, e and d are true, and the correct hotel is not Yunbo. In the second case, e and d are false, but the incorrect label (Yunbo) is still submitted, suggesting the rule applies only when e and d are true. 

**Skill:**  
If the lead guest is visiting the destination for the first time (e) and the hotel arrival is at or after 22:00 (d), then the correct hotel is not Yunbo. This condition overrides the default selection when both e and d are true.

## HT07-005



The reusable skill is: **If the lead guest's final intercity leg into the destination city is by train (including high-speed train), then the required hotel is Hechuan Hotel.**  

This is supported by the three observations:  
1. In the first trip, the lead guest arrives by high-speed train (b is true), and the correct hotel is Hechuan.  
2. In the second trip, the lead guest arrives by high-speed train (b is true), and the correct hotel is Hechuan.  
3. In the third trip, the lead guest arrives by intercity train (b is true), and the correct hotel is Hechuan.  

The condition aligns with the rule that **train arrivals (b = true)** directly determine the hotel selection, overriding other factors like meeting times (a) or stay duration (c). This rule is testable by checking whether the lead guest’s intercity transport is a train. If true, Hechuan is the required hotel. If false, other conditions (e.g., a, c, d, e, f) would apply, but in the given cases, b being true consistently leads to Hechuan.

## HT07-006



The skill is that when the lead guest's trip meets **none of the three priority conditions (a, b, c)**—specifically, when the meeting does not start before 09:00 (a is false), the arrival is not via train (b is false), and the stay is not for at least three nights (c is false)—the default choice is **Qinglan Hotel**. This applies when all three conditions are false, as the example demonstrates. The rule is tested by checking whether the lead guest's trip satisfies any of these three conditions; if not, the default label is Qinglan Hotel. 

**Testable Condition:**  
If **a is false**, **b is false**, and **c is false**, then the submitted label is **Qinglan Hotel**.

## HT07-007



The skill is: **If the lead guest's first meeting on the day after check-in starts strictly before 09:00 (condition a is true), then the Songting Hotel is selected.**  

**Rationale:**  
- In the first trip, condition **a** is true (meeting at 08:20), and the correct label is "Songting Hotel."  
- Other trips where **a** is false (e.g., meetings at 14:00 or 08:30) do not trigger this rule, but their correct labels are not explicitly provided.  
- The rule aligns with the first case and avoids conflicts with other conditions (e.g., **b** for trains or **d** for late arrivals).  
- This condition directly maps to the first true condition in the first trip, ensuring the label is chosen based on meeting timing, which is a critical factor in hotel selection.  

**Testable Condition:**  
If **a** (meeting before 09:00 on the day after check-in) is true, then the correct label is **Songting Hotel**.  
This excludes other hotels when **a** is true, aligning with the observed outcome in the first trip.

## HT07-008



The skill is: **If the lead guest is visiting the destination city for the first time (e), there are at least two travelers (f), and the hotel stay spans three consecutive nights (c), then the required hotel is Yunbo Hotel.**  

This rule is derived from the two observations where all three conditions (e, f, c) were true, and the correct label was "Yunbo Hotel." The conditions a, b, d were false in both cases, and the first true condition (e, f, c) directly mapped to the label. The rule holds regardless of arrival timing (d) or meeting time (a), as the three conditions (e, f, c) consistently triggered the correct label in the examples.
