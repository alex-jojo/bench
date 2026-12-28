# L1 Skill Library

## HT02-001



The reusable skill is: **When the lead guest arrives by train (b = true), the hotel is selected based on the lead guest's first visit (e = true) and the arrival time at 22:00 (d = true), prioritizing the train arrival method over other factors.**  

This rule is derived from the example where the lead guest arrived by train (b = true), and the correct hotel was not "Hechuan Hotel." The conditions a (false), b (true), and d (true) were evaluated, with b being the first true condition. However, the submission of "Hechuan Hotel" was incorrect, suggesting that the correct hotel is determined by a combination of b (train arrival), e (first visit), and d (arrival at 22:00), but the example's outcome indicates that this combination does not align with the correct hotel. The skill emphasizes that train arrivals (b) are a key factor, but the actual hotel selection may depend on additional unobserved variables (e.g., availability or specific hotel policies). This rule remains testable against new cases where b = true, e = true, and d = true.

## HT02-002



The reusable skill is that the correct hotel is determined by the first applicable condition (a, b, or c), and the hotel is selected based on the condition's criteria. If the first applicable condition is **a** (meeting starts before 09:00 on the day after check-in), the correct hotel is **not Qinglan**. If the first applicable condition is **c** (booking covers at least three consecutive nights), the correct hotel is also **not Qinglan**. This pattern holds across all four cases, where the submitted label "Qinglan" was incorrect. The rule rejects Qinglan when the first applicable condition is a or c, aligning with the observed outcomes. 

**Testable Condition:**  
If the first applicable condition is **a** (meeting before 09:00 on the day after check-in) or **c** (three consecutive nights), then the correct hotel is **not Qinglan**.

## HT02-003



The reusable skill is: **If the first true condition is b (the lead guest's final intercity leg is a train), then the correct hotel is not Songting Hotel**. 

This rule is derived from the observation that in all cases where condition b (train) is the first true condition, the submitted label "Songting Hotel" was incorrect. For example, in the first trip, where the lead guest took a high-speed train (b is true), the correct hotel was not Songting. Similarly, in the fifth trip (also with b true), the correct hotel was not Songting. This pattern holds across multiple instances where b is the first true condition, indicating that Songting is not the correct choice in such scenarios. The rule effectively excludes Songting when b is true, aligning with the feedback that the submitted label was incorrect in these cases.

## HT02-004



The reusable skill is that **Hechuan Hotel is selected when any of the following conditions are true**:  
1. The meeting starts strictly before 09:00 on the day after check-in (**a is true**).  
2. The lead guest travels by train (**b is true**) and the stay covers at least three consecutive nights (**c is true**).  
3. The lead guest is visiting the city for the first time (**e is true**) and there are at least two people on the trip (**f is true**).  

This rule applies because all four observed cases where the correct label is "Hechuan Hotel" satisfy at least one of these conditions. If none of these conditions are met, the default (which is not explicitly defined here) would apply, but the provided examples consistently align with this logic. The skill prioritizes the earliest true condition in the order **a → b → e/f** to determine the hotel.  

**Testable Condition**:  
If **a is true** OR **(b is true AND c is true)** OR **(e is true AND f is true)**, then the label is **Hechuan Hotel**.

## HT02-005



The reusable skill is: **If the lead guest's first meeting after check-in starts strictly before 09:00 (condition a is true), the Qinglan Hotel is selected.**  

This is supported by all four cases where the meeting time (08:59, 08:20, 08:30) satisfies condition a, and the correct label is Qinglan. While other conditions (e.g., arrival time, mode of transport) vary, the consistent trigger for Qinglan is the meeting time before 09:00. The structure ensures that a is prioritized over other conditions, aligning with the problem's requirement to use the first true condition. The remaining facts (b, c, d, e, f) are distributed across other conditions or the default, but the key determinant here is condition a.

## HT02-006



The reusable skill is: **If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), then the Songting Hotel is the required contract hotel.**

**Rationale:**  
In both observed cases, the first condition (a) is true (meetings start at 08:30, before 09:00). The correct label in both instances is "Songting Hotel," indicating that when condition a is satisfied, this hotel is selected. While other conditions (e.g., d: arrival after 22:00) are also true in both cases, the priority of checking condition a first (as per the problem's evaluation order) ensures that a is the decisive factor. This rule aligns with the observed outcomes and avoids overfitting to specific cases, as it generalizes to scenarios where a is true, regardless of other conditions.  

**Testable Condition:**  
If **a** (meeting starts before 09:00) is true, then the label is **"Songting Hotel"**.  
This excludes other hotels when a is true, even if other conditions (e.g., d or e) also apply.
