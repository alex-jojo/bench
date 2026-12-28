# L1 Skill Library

## HT03-001



**Skill:** If the lead guest's first meeting starts before 09:00 (a is true) and the hotel arrival is at or after 22:00 (d is true), then the correct hotel is not Hechuan.  

**Rationale:**  
In the first two observations, both **a** (meeting before 09:00) and **d** (arrival at or after 22:00) are true, yet the submitted label "Hechuan" was incorrect. This pattern suggests that when both conditions are met, Hechuan is excluded. The third observation (a and d false) does not trigger this rule, leaving the default (unspecified) to determine the correct hotel. This rule aligns with the feedback that Hechuan was incorrect in the first two cases, while the third case’s outcome remains unresolved.  

**Testable Condition:**  
If **a** (meeting before 09:00) **AND** **d** (arrival at or after 22:00) are both true, then the correct hotel is **not** Hechuan.

## HT03-002



The correct hotel selection depends on the combination of arrival time and stay duration. If the hotel arrival is at or after 22:00 (d is true) and the stay spans at least three consecutive nights (c is true), the hotel is not Qinglan. This is inferred from the examples where the submitted label "Qinglan Hotel" was incorrect in both cases meeting these conditions. The rule rejects Qinglan in such scenarios, suggesting the correct hotel is determined by other factors like the number of travelers or arrival method. 

**Skill:**  
If the hotel arrival is at or after 22:00 (d is true) and the stay is for at least three consecutive nights (c is true), then the hotel is not Qinglan.

## HT03-003



The reusable skill is that the correct hotel is determined by the first true condition among the three ordered conditions (a, b, c), with the default applying if none are true. Specifically:  
- **Condition b** (train arrival) takes precedence when true, as it aligns with the lead guest’s first-time visit and high-speed train travel in two of the cases.  
- **Condition d** (arrival at or after 22:00) applies when the lead guest arrives late, as in the first case.  
- **Condition f** (at least two travelers) is irrelevant in the first case (single guest) but critical in the second and third cases (two travelers).  

**Testable Condition**:  
If the lead guest arrives by train (b is true) and the stay is for three consecutive nights (c is true), the hotel is selected based on the train arrival (b). If the arrival is at or after 22:00 (d is true), the hotel is selected based on that. If the first true condition is not met, the default (e.g., "Qinglan Hotel") is used.  

This rule rejects "Songting Hotel" in the provided cases because the correct hotel aligns with the first true condition (b or d), not the submitted label.

## HT03-004



The correct hotel selection is determined by the first true condition among the six facts (a-f), with the default being "Yunbo Hotel." When the first true condition is **a (meeting starts before 09:00)**, the hotel is **Songting Hotel**. When the first true condition is **c (3 consecutive nights)**, the hotel is **Hechuan Hotel**. When the first true condition is **d (arrival at or after 22:00)**, the hotel is **Qinglan Hotel**. If none of these conditions apply, the default is **Yunbo Hotel**. This rule aligns with the observed outcomes where "Yunbo Hotel" was incorrect in both cases, as the first true conditions (a and c) pointed to other hotels. The skill rejects "Yunbo Hotel" when the first true condition is a or c, as confirmed by the feedback.

## HT03-005



The reusable skill is: **If condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, the correct hotel is Hechuan Hotel**.  

**Testable Condition**:  
If the lead guest's first meeting on the day after check-in begins at **08:59 or earlier**, then the hotel must be **Hechuan Hotel**.  

**Rationale**:  
- The example input satisfies condition a (meeting at 08:59), and the correct hotel is Hechuan.  
- Conditions b (train arrival) and c (3 nights) are irrelevant here because a is the first true condition.  
- This rule aligns with the example and the logic that condition a overrides other factors when true.  

**Counterexample Check**:  
If a meeting starts at 09:00 or later, condition a is false, and the hotel selection would depend on other conditions (e.g., b, c, or the default). However, without further examples, this rule remains valid for the given instance.

## HT03-006



**Skill:** If the lead guest's first meeting starts strictly before 09:00 on the morning after the scheduled check-in date (condition **a** is true), then the required hotel is **Qinglan Hotel**.  

**Rationale:**  
- The example input satisfies **a** (meeting at 08:20, before 09:00) and **b** (arrival by train), but **a** is evaluated first. Since **a** is true, the hotel is selected based on **a**'s rule.  
- The correct label in the example is **Qinglan Hotel**, aligning with this condition.  
- This rule prioritizes **a** as the primary criterion, ensuring the hotel matches the meeting timing constraint, which is critical for accommodating early morning meetings.  

**Testable Condition:**  
If **a** is true (meeting starts before 09:00 on the day after check-in), then the contract hotel is **Qinglan Hotel**.  

**Note:** This rule assumes **a** is the first applicable condition and overrides other factors (e.g., train arrival or multi-night stays). Counterexamples would require scenarios where **a** is false but the label still aligns with **Qinglan Hotel**, but the provided data supports this rule as valid.

## HT03-007



The skill is: **If the lead guest's final intercity leg is a train (condition b is true), then the correct hotel is Songting Hotel.**  

**Rationale:**  
All four examples have the lead guest arriving by train (condition b is true), and the correct label is always Songting Hotel. This pattern holds despite variations in arrival time (d) and meeting times (a). The train mode of transport (b) consistently triggers the selection of Songting Hotel, suggesting a direct correlation between the intercity leg type and the hotel choice.  

**Testable Condition:**  
If **b = true** (the lead guest's final intercity leg is a train), then the submitted label **"Songting Hotel"** is correct. This rule applies regardless of other conditions (e.g., arrival time, meeting time, or group size), as all examples with b = true result in Songting Hotel being the correct choice.

## HT03-008



The skill is that the **Yunbo Hotel** is selected when **any of the following conditions are true**:  
- The lead guest's final intercity leg is a **train** (condition **b** is true),  
- The hotel arrival is at or after **22:00** on the scheduled check-in date (condition **d** is true),  
- The booking covers **at least three consecutive nights** (condition **c** is true).  

This rule applies because in all provided examples, the correct hotel is **Yunbo Hotel** whenever **b**, **c**, or **d** is true. The first true condition among **a**, **b**, **c**, or **d** determines the selection, and the default (when none apply) also aligns with **Yunbo Hotel** in the given cases. The rule rejects other hotels (e.g., Songting, Hechuan, Qinglan) when **b**, **c**, or **d** are false.  

**Testable Condition**:  
If **(b OR c OR d)** is true, then the submitted label **"Yunbo Hotel"** is correct.
