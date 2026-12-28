# L1 Skill Library

## HT01-001



The reusable skill is that **if the lead guest's final intercity leg into the destination city is by train (condition b is true), then the required hotel is not Hechuan**. This is derived from the examples where a train journey (b = true) consistently led to the correct hotel being excluded (Hechuan), while other conditions (like flight or bus) did not trigger this exclusion. The rule leverages condition b to determine the hotel, aligning with the observed outcomes where train travel (b = true) resulted in the correct hotel being non-Hechuan. 

**Testable Condition:**  
If the lead guest's final intercity leg is a train (condition b is true), then the submitted label is not "Hechuan". This excludes Hechuan when the travel mode is a train, regardless of other conditions.

## HT01-002



The reusable skill is: **If the lead guest's final intercity leg is a train (condition b is true), then the correct hotel is not Songting Hotel.**  

**Rationale:**  
In both observed cases, condition **b** (train) is true, and the correct hotel is not Songting. This suggests that when the lead guest arrives by train, Songting is excluded. The rule aligns with the first true condition (b) determining the label, but the correct hotel in these cases is not Songting, indicating that the hotel selection depends on other factors (e.g., stay duration, first visit status, or arrival timing). This rule can be tested against new cases where **b** is true, excluding Songting as the correct option.  

**Testable Condition:**  
If **b** (train) is true, then the correct hotel is not Songting Hotel.  
This excludes Songting when the lead guest’s final intercity leg is a train, aligning with the observed outcomes.

## HT01-003



The reusable skill is: **If the lead guest arrives at the hotel at or after 22:00 on the check-in date (condition d is true), the correct hotel is Songting Hotel.**  

**Testable Condition:**  
If **d** (arrival at or after 22:00) is true, then the correct hotel is "Songting Hotel". This rule is derived from the two examples where both cases had **d = true** (arrival after 22:00), and the submitted label "Yunbo Hotel" was incorrect. The first example also had **b = true** (train arrival), but the correct hotel was not Yunbo, suggesting that **d** alone determines the choice in this context. The second example had **b = false** (flight), but **d = true** still applies, indicating that **d** is the critical factor. This rule excludes "Yunbo Hotel" in scenarios where **d** is true, aligning with the observed incorrect submissions.  

**Rationale:**  
- **d = true** (arrival after 22:00) consistently appears in both examples, and the correct hotel is not "Yunbo Hotel" in either case.  
- The rule prioritizes **d** as the decisive condition, overriding other factors like **b** (transport mode) or **f** (number of travelers).  
- This rule is testable against future cases: if **d** is true, "Songting Hotel" is the correct choice; otherwise, evaluate other conditions.

## HT01-004



The reusable skill is: **If the first true condition among a (meeting before 09:00) or c (3 consecutive nights) is met, the correct hotel is Hechuan Hotel.**  

**Rationale**:  
In both observed cases, the correct label was "Hechuan Hotel" when the first true condition was either **a** (meeting at 08:59) or **c** (3-night stay). The second case (flight arrival, 23:00 arrival) triggered condition **c**, while the first case (coach arrival, 21:59 arrival) triggered condition **a**. Both scenarios align with the rule that **a** or **c** being the first true condition leads to Hechuan. This pattern suggests that the hotel selection prioritizes these two conditions over others (e.g., b, d, e, f) when they are the first applicable.  

**Testable Condition**:  
If the first true condition among **a** or **c** is satisfied, then the correct hotel is **Hechuan Hotel**.  
**Rejection**: If the first true condition is **b**, **d**, **e**, or **f**, the label is not Hechuan.

## HT01-005



The skill is to select "Qinglan Hotel" when the lead guest's first meeting on the day after check-in starts at **08:59** (condition **a** is true), or when the lead guest is visiting the city for the **first time** (condition **e** is true), or when the hotel arrival is at or after **22:00** on the check-in date (condition **d** is true), or when the **default** (no conditions apply) is used. This pattern holds across all observed cases where "Qinglan Hotel" was correct, regardless of other factors like the number of travelers or transportation mode. The key trigger is the combination of early morning meetings, first-time visits, or late arrivals, which prioritize Qinglan as the preferred option. 

**Testable Condition:**  
If **a** (meeting at 08:59) is true, or **d** (arrival ≥22:00) is true, or **e** (first visit) is true, or **all conditions are false** (default), then the hotel is **Qinglan Hotel**.

## HT01-006



The reusable skill is: **If the lead guest's final intercity leg is a train (condition b is true), then the hotel is Yunbo Hotel.**  

**Testable Condition:**  
If the lead guest's route is a high-speed train (or conventional train) into the destination city (b = true), then the correct hotel is "Yunbo Hotel." This rule is derived from the example where a train route (b = true) was associated with the correct label "Yunbo Hotel." The condition prioritizes the train route over other factors (e.g., meeting time, arrival timing, or group size) when determining the hotel. This aligns with the problem's structure, where condition b (train route) is evaluated first and overrides other criteria when true.  

**Validation:**  
This rule would apply to cases where the lead guest arrives via train, regardless of other factors (e.g., one-night stay, prior visits, or group size). If the route is not a train (b = false), other conditions (a, d, etc.) would take precedence. The example confirms that when b is true, "Yunbo Hotel" is the correct choice.
