# L1 Skill Library

## HT09-001



The skill is: **If the lead guest arrives at or after 22:00 on the check-in date (d is true) and is visiting the city for the first time (e is true), then the hotel must be "Hechuan Hotel."**  

**Rationale:**  
In the given example, the lead guest arrives at 23:10 (d is true) and is visiting the city for the first time (e is true). The three conditions (a, b, c) are all false, so the default (d) applies. Since d and e are both true, the correct hotel is "Hechuan Hotel," not "Qinglan Hotel." This aligns with the feedback that "Qinglan Hotel" was incorrect. The rule prioritizes d and e as key factors when they are true, ensuring the hotel meets arrival timing and first-visit criteria.  

**Testable Condition:**  
If **d (arrival ≥ 22:00) AND e (first visit)** are both true, then the correct hotel is **Hechuan Hotel**.  
This rule excludes "Qinglan Hotel" in scenarios where d and e are true, as demonstrated in the example.

## HT09-002



The correct hotel selection is determined by the first true condition among the six facts (a-f), with the default applying if none are true. The key revised rule is: **If the hotel arrival is at or after 22:00 on the check-in date (condition d is true), the correct hotel is Songting Hotel**. This aligns with the observed cases where d is true (arrival after 22:00), and the correct label is Songting Hotel. 

**Target Label:** Songting Hotel  
**Condition:** d (arrival at or after 22:00 on the check-in date) is true.  
**Predicted Correctness:** True (Songting Hotel is correct when d is true).  

**Explanation:**  
- **In the in_bucket cases**, all four instances have d as false (arrival at 20:30), and the correct label is not Songting Hotel.  
- **In cross_feedback cases**, when d is true (e.g., arrival at 23:00 or 00:20), the correct label is Songting Hotel. This contradicts the initial rule (a → not Songting) and confirms that d is the critical condition.  
- **Other conditions (a, b, c, e, f)** are secondary but may interact with d. For example, if d is true, Songting is chosen regardless of a (meeting time) or b (arrival mode).  

**Uncertainty:**  
- If d is false, the correct hotel depends on the first true condition among a-f. However, the data does not provide sufficient examples to fully resolve conflicts between a, e, or f in such scenarios.  
- The default (unobserved cases) remains open, as no explicit examples are provided.  

This revised rule prioritizes condition d as the decisive factor, ensuring consistency with the observed data.

## HT09-003



The revised rule must reconcile the contradictions in the original skill with the cross-feedback examples. The key adjustments are:  
- **Condition b (train arrival)** maps to **Qinglan Hotel** (contradicting the original "Hechuan Hotel").  
- **Condition c (three consecutive nights)** maps to **Hechuan Hotel** (contradicting the original "Qinglan Hotel").  
- **Condition d (arrival at or after 22:00)** maps to **Songting Hotel** (consistent with the original).  
- **Yunbo Hotel** is always invalid.  

**Target Label:**  
- **Qinglan Hotel** when condition **b** is true.  
- **Hechuan Hotel** when condition **c** is true.  
- **Songting Hotel** when condition **d** is true.  

**Condition on Public Facts:**  
- **b** (train arrival): Qinglan Hotel.  
- **c** (three consecutive nights): Hechuan Hotel.  
- **d** (arrival at or after 22:00): Songting Hotel.  
- **Default**: Yunbo Hotel is invalid.  

**Predicted Correctness:**  
- **Qinglan Hotel** is correct when **b** is true.  
- **Hechuan Hotel** is correct when **c** is true.  
- **Songting Hotel** is correct when **d** is true.  
- **Yunbo Hotel** is incorrect in all scenarios.  

**Uncertainty:**  
- The original rule’s mapping for **b** and **c** was inconsistent with cross-feedback examples. The revised rule aligns with the observed data, but the mapping for **b** (train arrival) to **Qinglan Hotel** and **c** (three nights) to **Hechuan Hotel** remains unverified due to limited evidence.  
- The default (Yunbo Hotel) is explicitly invalid, as confirmed by all cross-feedback examples.  

This revised rule resolves contradictions in the cross-feedback data while retaining the original structure of evaluating conditions in order.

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
