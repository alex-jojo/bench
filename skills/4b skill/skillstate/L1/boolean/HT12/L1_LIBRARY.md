# L1 Skill Library

## HT12-001



**Skill:** If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), then the hotel is **Songting Hotel**.  

**Testable Condition:**  
If the lead guest's first meeting begins before 09:00 on the day after check-in (condition a is true), then the contract hotel is **Songting Hotel**.  

**Rationale:**  
- In the second trip, the meeting starts at 08:45 (before 09:00), triggering condition a. Since the submitted label was Hechuan (incorrect), the correct hotel must be Songting (as per the skill).  
- In the third trip, the meeting starts at 08:20 (also before 09:00), reinforcing that condition a dictates the hotel.  
- If condition a is false, the hotel is determined by other conditions (e.g., train travel, late arrival, or group size). This rule aligns with the observed patterns where a true condition directly maps to a specific hotel.  

**Rejection:** This rule excludes **Hechuan Hotel** when condition a is true, as seen in the first trip (where the submitted label was Hechuan but incorrect).

## HT12-002



**Skill:**  
If the lead guest arrives at the hotel at or after 22:00 on the scheduled check-in date (condition **d** is true) **and** this is their first visit to the destination city (condition **e** is true), then the contract hotel is **Hechuan Hotel**.  

**Rationale:**  
In the first observation, the lead guest arrives at 22:30 (d is true) and this is their first visit (e is true), so Hechuan Hotel is the correct choice. The submitted label "Qinglan Hotel" was incorrect. In the second observation, the lead guest arrives at 23:00 (d is true) and this is their first visit (e is true), so Hechuan Hotel is also the correct choice. The submitted label "Qinglan Hotel" was incorrect here as well. This condition aligns with the observed outcomes where d and e are true, and the correct hotel is Hechuan.  

**Testable Condition:**  
If **d** (arrival at or after 22:00) **and** **e** (first visit) are both true, then the hotel is **Hechuan Hotel**.  
**Rejection:** If this condition is met, "Qinglan Hotel" is excluded.

## HT12-003



The reusable skill is: **If the lead guest's first meeting starts strictly before 09:00 on the day after check-in (condition a is true), the hotel is not Songting Hotel.**  

**Rationale:**  
In all three examples, condition **a** (meeting starts before 09:00) is true, and the submitted label (Songting Hotel) is incorrect. This suggests that when **a** is true, Songting is excluded. The rule leverages the fact that **a** is the first true condition in these cases, and the correct hotel must align with the remaining facts (e.g., arrival time, travel mode, or group size). While the exact mapping to other hotels (e.g., Hechuan, Yunbo, Qinglan) is unresolved, the exclusion of Songting when **a** is true is a consistent pattern across the examples.  

**Testable Condition:**  
If **a** (meeting starts before 09:00) is true, then the hotel is not Songting Hotel. This excludes Songting when the first meeting is early, aligning with the observed incorrect submissions.

## HT12-004



**Skill:** If the hotel arrival time is before 22:00 on the check-in date (d is false), then the correct hotel is not "Yunbo Hotel."  

**Rationale:**  
In the provided example, the lead guest arrives at 20:30 (before 22:00), making condition **d** false. Despite the first visit (e is true) and other conditions being false, the correct hotel is not "Yunbo Hotel." This suggests that when **d** is false (arrival before 22:00), the hotel selection excludes "Yunbo Hotel." The rule aligns with the example's outcome and avoids overfitting to isolated cases by focusing on the arrival time cutoff.  

**Testable Condition:**  
If **d** is false (arrival before 22:00), then the submitted label is not "Yunbo Hotel."  

**Validation:**  
This rule would reject "Yunbo Hotel" in scenarios where the arrival time is before 22:00, regardless of other factors like first visit (e) or group size (f). It avoids conflicting with cases where **d** is true (arrival at or after 22:00), where "Yunbo Hotel" might be valid.

## HT12-005



The skill is: **If the lead guest's first meeting starts strictly before 09:00 on the day after check-in (condition a is true), then the required hotel is Hechuan Hotel**.  

**Rationale**:  
In the provided example, condition a is true (meeting at 08:30), and the correct hotel is Hechuan Hotel. This aligns with the rule that a true condition (a) directly maps to Hechuan Hotel. The example also satisfies other facts (e.g., first visit, three-night stay), but the first true condition (a) determines the label. This rule is testable: if a is true, Hechuan is correct; if a is false, other conditions (e.g., b, c, d, e, f) take precedence. Counterexamples would require cases where a is true but the correct hotel differs, but the example confirms this rule as valid.  

**Testable Condition**:  
If **a** (meeting starts before 09:00 on the day after check-in) is true, then the correct hotel is **Hechuan Hotel**.

## HT12-006



The reusable skill is: **If the lead guest arrives by train (condition b is true), then the hotel is Qinglan.**  

**Testable Condition:**  
If the lead guest arrives by train (b = true), then the correct hotel is "Qinglan Hotel."  

**Rationale:**  
In both observed cases, the lead guest arrived by train (b = true), and the correct hotel was "Qinglan Hotel." The first true condition in both cases was **b**, and the default (if none of the three conditions apply) would map to another hotel. This pattern aligns with the rule that train arrivals (b = true) directly prioritize Qinglan, regardless of other factors like meeting times (a) or stay duration (c). The rule is consistent with the provided examples and avoids conflicts with other conditions (e.g., a = false, c = false in the first case).  

**Counterexample Check:**  
If a case had b = false (e.g., arrival by flight or coach), the rule would not apply, and another condition (e.g., a = true or c = true) would determine the hotel. This preserves the uniqueness of the rule for train arrivals.

## HT12-007



The skill is: **If the lead guest's first meeting on the day after check-in starts strictly before 09:00 (condition a is true), then the required hotel is Songting Hotel**.  

This rule is supported by the examples where the correct answer is Songting Hotel. In cases where the meeting begins before 09:00 (e.g., 08:20, 08:30), the hotel is Songting, regardless of other factors like arrival time, travel mode, or trip duration. The rule prioritizes condition a as the first valid criterion, aligning with the problem’s structure of evaluating conditions in order. Counterexamples (e.g., meetings at 09:30) would trigger different rules, but the provided examples consistently confirm this pattern.
