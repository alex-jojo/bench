# L1 Skill Library

## HT09-001



The skill is: **If the lead guest arrives at or after 22:00 on the check-in date (d is true) and is visiting the city for the first time (e is true), then the hotel must be "Hechuan Hotel."**  

**Rationale:**  
In the given example, the lead guest arrives at 23:10 (d is true) and is visiting the city for the first time (e is true). The three conditions (a, b, c) are all false, so the default (d) applies. Since d and e are both true, the correct hotel is "Hechuan Hotel," not "Qinglan Hotel." This aligns with the feedback that "Qinglan Hotel" was incorrect. The rule prioritizes d and e as key factors when they are true, ensuring the hotel meets arrival timing and first-visit criteria.  

**Testable Condition:**  
If **d (arrival ≥ 22:00) AND e (first visit)** are both true, then the correct hotel is **Hechuan Hotel**.  
This rule excludes "Qinglan Hotel" in scenarios where d and e are true, as demonstrated in the example.

## HT09-002



The skill is determined by the first true condition among the six facts (a-f), with the default applying if all are false. The key pattern across the four cases is that **when the lead guest’s first meeting starts strictly before 09:00 (condition a is true)**, the correct hotel is **not Songting Hotel**. This is observed in all four cases where a is true, and the correct label is false. 

**Testable Condition:**  
If **a (meeting starts before 09:00)** is true, then the correct hotel is **not Songting Hotel**. This rule excludes Songting Hotel in scenarios where the first meeting is at 08:30 or 08:59, aligning with the observed outcomes where the correct label is false. The condition is validated by the consistent exclusion of Songting Hotel in all four cases where a is true, despite the other facts (e.g., train arrival, first visit, etc.) being mixed.

## HT09-003



The correct hotel is determined by the first true condition among a, b, c, d, e, f. If the first true condition is **b** (train arrival), the hotel is **Hechuan Hotel**. If the first true condition is **c** (three consecutive nights), the hotel is **Qinglan Hotel**. If the first true condition is **d** (arrival at or after 22:00), the hotel is **Songting Hotel**. The submitted label "Yunbo Hotel" is incorrect in all cases, indicating that the correct hotel aligns with the first true condition's mapping. 

**Testable Condition:**  
If the first true condition among a, b, c, d, e, f is **b** (train arrival), then the correct hotel is **Hechuan Hotel**. If the first true condition is **c** (three consecutive nights), the correct hotel is **Qinglan Hotel**. If the first true condition is **d** (arrival after 22:00), the correct hotel is **Songting Hotel**. Otherwise, the default (not applicable in provided examples) would resolve to the remaining option.

## HT09-004



The skill is: **If the hotel arrival is at or after 22:00 on the check-in date (d is true) or the stay is for at least three consecutive nights (c is true), then the hotel is Hechuan Hotel.**

**Rationale:**  
The two examples provided both result in "Hechuan Hotel" as the correct choice. In the first case, the stay is for three nights (c is true), and in the second, the arrival is after 22:00 (d is true). These conditions align with the observed outcomes. The rule captures that when either **c** (three consecutive nights) or **d** (arrival after 22:00) is true, Hechuan Hotel is selected. This pattern holds across the examples and adheres to the problem's constraints. The condition is testable and avoids conflicts with other facts (e.g., e and f) that are not part of the triggering criteria.

## HT09-005



The reusable skill is: **If the lead guest's final intercity leg into the destination is a train (condition b is true), then the required hotel is Qinglan Hotel.**  

This is derived from the example where the lead guest arrived by high-speed train (b = true) and the correct hotel was Qinglan Hotel. The conditions are evaluated in order, and since b is true, the rule applies. The skill generalizes that train travel (as opposed to flights, buses, or cars) triggers the selection of Qinglan Hotel, even though other conditions (like arrival time or first visit) may also apply. The example confirms this rule holds for this specific case, and the skill is testable against other instances where b is true.

## HT09-006



The reusable skill is: **If the hotel arrival is at or after 22:00 on the scheduled check-in date (condition d is true), then the required hotel is Songting Hotel.**  

This is supported by all three observations:  
1. In the first case, arrival at 22:30 (d = true) and the label is Songting.  
2. In the second case, arrival at 22:30 (d = true) and the label is Songting.  
3. In the third case, arrival at 23:00 (d = true) and the label is Songting.  

The condition is testable by checking whether the arrival time meets or exceeds 22:00 on the check-in date. If true, Songting is the required hotel. Counterexamples (e.g., arrivals before 22:00) would not trigger this rule, but the provided data consistently validates this pattern.

## HT09-007



The reusable skill is to select the **Yunbo Hotel** when **any of the conditions a, b, or c is true**. This is determined by evaluating the public facts in order:  
- **a** (meeting starts before 09:00 on the day after check-in)  
- **b** (arrival by train, not coach, flight, or car)  
- **c** (booking covers at least three consecutive nights)  

If **any of these conditions is true**, the **Yunbo Hotel** is the correct choice. If all three are false, the default (another hotel) is used. This rule holds across all examples, where the correct label is always **Yunbo Hotel** when a, b, or c applies. The logic is validated by the examples, where each case meets at least one of the three conditions.  

**Testable Condition**:  
If **a** is true, or **b** is true, or **c** is true, then the **Yunbo Hotel** is the correct choice. Otherwise, the default (non-Yunbo) applies.
