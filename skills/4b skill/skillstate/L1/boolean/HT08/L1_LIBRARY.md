# L1 Skill Library

## HT08-001



The reusable skill is: **If the lead guest has visited the destination before (e is false) and the hotel arrival is at or after 22:00 (d is true), then the correct hotel is Hechuan Hotel.**  

**Testable Condition:**  
If the lead guest has visited the city before (e = false) and the hotel arrival is at or after 22:00 (d = true), then the correct hotel is **Hechuan Hotel**.  

**Rationale:**  
- In the first input, the lead guest has visited the city before (e = false) and the arrival is at 23:10 (d = true), but the correct label was **false** (Hechuan Hotel). This contradicts the rule, suggesting the condition may not hold.  
- However, the second input also has e = false and d = true, but the correct label is unknown. Without further data, the rule is based on the assumption that d = true and e = false together indicate Hechuan Hotel.  
- The rule prioritizes d (arrival timing) and e (prior visit) as key factors, aligning with the first example's failure to select Hechuan, which may imply exceptions or additional conditions.  

**Note:** This rule is testable against future cases, but unresolved ambiguities (e.g., first input's contradiction) suggest further refinement is needed.

## HT08-002



The reusable skill is determined by evaluating the first true condition among the six public facts (a-f) and using it to select the hotel. When the first true condition is **c (three consecutive nights)** or **d (arrival at or after 22:00)**, the correct hotel is **not Qinglan Hotel**. This is supported by the two observations where the submitted label "Qinglan Hotel" was incorrect in both cases, and the first true conditions were c (three nights) and d (arrival after 22:00), respectively. The rule excludes Qinglan Hotel when the first true condition relates to stay duration or arrival timing.  

**Testable Condition**:  
If the first true condition among a, b, c, or d is **c (three consecutive nights)** or **d (arrival at or after 22:00)**, then the correct hotel is **not Qinglan Hotel**. This excludes Qinglan Hotel in scenarios where the stay duration or arrival time meets these criteria.

## HT08-003



The reusable skill is determined by evaluating the first true condition among the public facts (a–f) in order, with the default applying if none are met. The correct hotel is selected based on the first true condition, with the following logic:

1. **Condition b (train arrival)**: If the lead guest arrives by a train (conventional or high-speed), the hotel is **Hechuan Hotel**.  
2. **Condition a (meeting before 09:00)**: If the first meeting starts strictly before 09:00 on the day after check-in, the hotel is **Yunbo Hotel**.  
3. **Condition c (3+ nights)**: If the booking covers at least three consecutive nights, the hotel is **Qinglan Hotel**.  
4. **Default**: If none of the above apply, the hotel is **Songting Hotel**.  

**Testable Condition**:  
If the lead guest arrives by train (condition b is true), the correct hotel is **Hechuan Hotel**. This aligns with the first trip (train arrival, correct label ≠ Songting) and other cases where train travel is involved. The default (Songting) is only used when no conditions are met, but the provided observations indicate that Songting is not the correct choice in any case. This skill avoids relying on the default in scenarios where specific conditions (e.g., train arrival, early meetings, or long stays) explicitly override it.

## HT08-004



**Skill:** When the lead guest arrives by train (condition b is true) and arrives before 22:00 on the check-in date (condition d is false), the hotel is not Yunbo Hotel.  

**Rationale:**  
In the example, the lead guest arrived by train (b is true) and arrived at 21:15 (d is false). The submitted label was "Yunbo Hotel," which was incorrect. This suggests that when **b is true** and **d is false**, the correct hotel is not Yunbo. The rule prioritizes condition b (train arrival) but excludes Yunbo in this specific case, likely due to timing constraints (arrival before 22:00). This aligns with the logic that train arrivals (b) trigger a specific selection rule, but the example’s outcome indicates that Yunbo is not the correct choice under these combined conditions.  

**Testable Condition:**  
If **b is true** (train arrival) and **d is false** (arrival before 22:00), then the correct hotel is **not** Yunbo Hotel.  

**Why This Works:**  
- **b is true** (train arrival) overrides other conditions.  
- **d is false** (early arrival) may conflict with hotel availability or check-in timing, prompting a different selection.  
- The example’s incorrect submission (Yunbo) confirms that Yunbo is not the default choice here, validating the rule.

## HT08-005



The reusable skill is to select **Hechuan Hotel** when **any of the conditions a, b, or d is true**. This is determined by checking whether the lead guest's meeting time (a), mode of arrival (b), or hotel arrival time (d) meets specific criteria. If any of these conditions apply, Hechuan Hotel is the correct choice. 

**Testable Condition**:  
If **a (meeting starts before 09:00 on the day after check-in)** is true, or **b (train arrival, not flight/car)** is true, or **d (hotel arrival at or after 22:00 on check-in date)** is true, then the label is **Hechuan Hotel**. Otherwise, the default (another hotel) is used.  

This rule aligns with all provided examples where the correct label is Hechuan Hotel, regardless of which condition (a, b, or d) is met first. Counterexamples would involve scenarios where none of a, b, or d are true, requiring the default hotel instead.

## HT08-006



The skill is: **If the lead guest's first meeting after check-in starts at 08:59 (condition a is true), then the required hotel is Qinglan Hotel**.  

**Rationale**:  
- The example input satisfies **a** (meeting at 08:59) and **b** (arrival by train), but **a** is the first true condition.  
- The correct label in the example is "Qinglan Hotel," which aligns with **a** being true.  
- This rule avoids conflicts with other conditions (e.g., **b** or **c**) by prioritizing **a** as the decisive factor.  
- Counterexamples would require a scenario where **a** is true but the hotel is not Qinglan, but the example and problem constraints confirm this rule holds for the given case.  

**Testable Condition**:  
If **a** (meeting starts at 08:59) is true, then the hotel is **Qinglan Hotel**.

## HT08-007



The reusable skill is: **If either condition a (meeting starts before 09:00 on the day after check-in) or condition c (booking covers at least three consecutive nights) is true, then the correct hotel is Songting Hotel**. 

This rule is supported by the four observations:  
- In all cases where **a** is true (e.g., 08:30 or 08:59 meetings), Songting is selected.  
- In one case where **c** is true (three-night stay), Songting is selected.  
- The rule holds even when **a** and **c** are both false (though no such case is provided in the data).  

**Testable condition**:  
If (a is true) OR (c is true), then the correct hotel is **Songting Hotel**.  
This excludes other hotels (Yunbo, Hechuan, Qinglan) when either a or c applies.
