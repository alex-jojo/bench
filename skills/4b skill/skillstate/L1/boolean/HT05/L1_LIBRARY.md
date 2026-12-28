# L1 Skill Library

## HT05-001



The reusable skill is to evaluate the first true condition among **a (meeting before 09:00)**, **b (intercity leg is train)**, and **c (3 consecutive nights)**. If a condition is met, the corresponding hotel is selected as follows:  
- **a → Songting Hotel**  
- **b → Yunbo Hotel**  
- **c → Hechuan Hotel**  
If none apply, the default is **Qinglan Hotel**.  

This rule aligns with the observed patterns in the examples, where the first true condition (a, b, or c) determines the hotel, and the default is used when none of the conditions are met. The logic ensures that factors like early meetings, train travel, or multi-night stays prioritize specific hotels, while the default applies when no explicit condition is satisfied.

## HT05-002



The correct hotel selection depends on whether the lead guest's meeting starts strictly before 09:00 on the morning after check-in (condition **a**). If **a** is true, the hotel is not **Songting Hotel**. This is supported by the two examples where **a** was true (meetings at 08:30 and 08:30), but **Songting Hotel** was incorrectly labeled. The rule rejects **Songting Hotel** when **a** is true, as the conditions for **a** (early meeting) override the hotel selection. 

**Skill:** If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (**a** is true), then **Songting Hotel** is not the correct choice. This condition prioritizes the meeting timing over other factors, ensuring the hotel aligns with the itinerary's constraints.

## HT05-003



The reusable skill is: **If the lead guest arrives by train (b is true) and the arrival time is at or after 22:00 (d is true), then the hotel is not Yunbo Hotel.**  

**Rationale:**  
In the example, the lead guest arrives by train (b = true) and arrives at 23:10 (d = true). The submitted label ("Yunbo Hotel") was incorrect, implying the correct hotel must differ. This suggests that when **b and d are both true**, the hotel selection excludes Yunbo. This aligns with the condition that trains (b = true) prioritize arrival timing (d = true) for hotel assignment, and the example’s outcome rules out Yunbo in this scenario.  

**Testable Condition:**  
If **b (train arrival) is true** and **d (arrival ≥ 22:00) is true**, then the hotel is **not Yunbo Hotel**. This avoids overfitting to the example but reflects the observed exclusion of Yunbo in the given case.

## HT05-004



The reusable skill is determined by evaluating the lead guest's travel mode and group size. If the lead guest is traveling with at least two people (f is true) and the final intercity leg is by train (b is true), the hotel is "Hechuan Hotel". 

**Testable Condition**:  
If the lead guest is traveling with at least two people (f) and the final intercity leg is a train (b), then the contract hotel is **Hechuan Hotel**.  

This rule aligns with the first example where two travelers (f = true) and a train (b = true) lead to the correct choice of Hechuan Hotel. The other examples, with fewer travelers or different transport modes, would fall under alternative conditions not specified here.

## HT05-005



The reusable skill is that **if any of the conditions a (meeting before 09:00), b (arrival by train), or c (three consecutive nights) is true, the hotel is Qinglan**. This is supported by the three observations:  
- In the first trip, condition **a** (meeting at 08:59) is true → Qinglan.  
- In the second trip, condition **b** (train arrival) is true → Qinglan.  
- In the third trip, condition **c** (three nights) is true → Qinglan.  

This pattern holds across all cases, where the first true condition (a, b, or c) directly maps to Qinglan. The rule excludes other hotels when none of these conditions apply, but the provided examples consistently validate Qinglan under these scenarios.  

**Testable Condition**:  
If **a OR b OR c** is true, then the hotel is **Qinglan Hotel**.

## HT05-006



The skill is: **If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the Songting Hotel is the required contract hotel.**  

This rule is derived from the example where a meeting at 08:30 (before 09:00) triggered the Songting Hotel. The logic hinges on condition **a** being the first true criterion, as it directly aligns with the meeting time constraint. While other conditions (e.g., train transport, three-night stay) are true in the example, the priority of evaluating **a** first ensures Songting is selected. This rule assumes that when **a** is met, the hotel is Songting, regardless of other factors. Counterexamples would require scenarios where **a** is false but the hotel is still Songting, but the example and problem constraints do not provide such cases, so this remains a testable hypothesis.

## HT05-007



The skill is that if **any of the conditions a (meeting before 09:00 on the day after check-in), b (lead guest's route is a train), or c (booking covers at least three consecutive nights) is true**, the contract hotel is **Yunbo Hotel**. This is derived from the examples where all correct cases satisfy at least one of these conditions, and the default (non-matching scenarios) would select other hotels. The rule prioritizes these conditions in order, and the first true one determines the hotel. 

**Testable Condition:**  
If **a OR b OR c** is true, then the contract hotel is **Yunbo Hotel**.  
**Rejection:** If none of a, b, or c are true, the hotel is not Yunbo.
