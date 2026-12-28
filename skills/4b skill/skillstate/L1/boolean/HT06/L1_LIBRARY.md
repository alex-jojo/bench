# L1 Skill Library

## HT06-001



The reusable skill is: **If the lead guest's final intercity leg is a train (b is true) and the arrival is at or after 22:00 on the check-in date (d is true), then the hotel is determined by the number of travelers (f is true) and the first visit (e is true), prioritizing hotels that accommodate group stays and first-time visitors.** 

This rule applies because the example had a train (b true), arrival after 22:00 (d true), and two travelers (f true) with a first visit (e true). The incorrect choice of "Hechuan Hotel" suggests that the correct hotel should align with these factors, such as a hotel that offers group accommodations or is suitable for first-time visitors. The skill emphasizes evaluating both the mode of transport and arrival timing to select a hotel that meets group and destination-specific requirements.

## HT06-002



The reusable skill is: **If condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, then the correct hotel is not Qinglan Hotel.**  

This is derived from the two observations where the submitted label "Qinglan Hotel" was incorrect in both cases. In both trips, the meeting started at 08:59 (first trip) or 08:30 (second trip), satisfying condition a. Since the correct hotel in both cases was not Qinglan, the skill rejects Qinglan when a is true. This aligns with the rule that the first true condition determines the hotel, and in these cases, the correct hotel must be one of the other three options. The skill is testable by checking if condition a is true and rejecting Qinglan as the label.

## HT06-003



The reusable skill is: **If the lead guest's final intercity leg is a train (condition b is true), then the correct hotel is Hechuan. If the meeting starts before 09:00 (condition a is true), the correct hotel is Yunbo. If the hotel arrival is at or after 22:00 (condition d is true), the correct hotel is Qinglan. If none of these apply, the default is Songting.**

**Testable Condition:**  
If the lead guest's final intercity leg is a train (b) **and** the meeting starts before 09:00 (a) **or** the hotel arrival is at or after 22:00 (d), then the correct hotel is determined by the first true condition among these. If none are true, the default is Songting. This prioritizes the first true condition (a, b, or d) to select the hotel, ensuring alignment with the problem's logic of using the first applicable rule.  

This skill avoids Songting in all cases by leveraging the first true condition (a, b, or d) to choose among the other hotels, as evidenced by the four trips where Songting was incorrect.

## HT06-004



The reusable skill is: **If the lead guest's first visit to the destination city (e) is true and the hotel arrival is at or after 22:00 (d) on the check-in date, the correct hotel is not Yunbo Hotel.** 

**Testable Condition:**  
If **e** (first visit) is true and **d** (arrival at or after 22:00) is true, then the correct hotel is not Yunbo Hotel. This aligns with the observed cases where the submitted label "Yunbo Hotel" was incorrect when conditions e and d were true. The rule excludes Yunbo Hotel in scenarios involving first visits with late arrivals, ensuring the correct hotel selection based on these factors.

## HT06-005



The skill is: **If none of the conditions a, (b AND c), or (d AND e) are true, then the hotel is Hechuan Hotel**.  

**Explanation:**  
The conditions are evaluated in order. If the first three conditions (a, b AND c, d AND e) are all false, the default (Hechuan Hotel) is selected. This aligns with the example where both trips triggered the default, as none of the three conditions were met. The logic hinges on the interplay of the six facts (a-f), where the absence of specific criteria (e.g., meeting time, train travel, or arrival cutoff) leads to the default choice. Counterexamples would involve trips where at least one of the three conditions is true, requiring a different hotel.

## HT06-006



The reusable skill is determined by the lead guest's mode of arrival. If the lead guest arrives by a train (conventional or high-speed), the required hotel is **Qinglan Hotel**. This is supported by all provided examples where a train arrival (condition b) consistently maps to Qinglan, regardless of other factors like meeting times or prior visits. 

**Testable Condition**:  
If the lead guest's final intercity leg into the destination city is a train (condition b is true), then the contract hotel is **Qinglan Hotel**.  

This rule holds across all examples, as train arrivals (b = true) always result in Qinglan being the correct choice, while other conditions (e.g., a = true) do not override this when b is also true. The logic aligns with the problem's structure, where condition b (train arrival) directly determines the hotel in these scenarios.

## HT06-007



The reusable skill is: **If the lead guest's first meeting after check-in starts strictly before 09:00 (condition a is true), then the Songting Hotel is selected.**  

**Rationale:**  
In the provided example, the lead guest's meeting starts at 08:30 (before 09:00), satisfying condition **a**. This triggers the selection of the **Songting Hotel**, as confirmed by the correct label. The rule holds because condition **a** is evaluated first and overrides other conditions (e.g., **b** for train travel or **e** for first-time visits). This pattern aligns with the requirement that the first true condition determines the hotel. The skill is testable by checking if **a** is true (meeting before 09:00) and applying Songting Hotel as the result.  

**Testable Condition:**  
If **a** (meeting starts strictly before 09:00 on the day after check-in) is true, then the **Songting Hotel** is the correct choice.

## HT06-008



**Skill:** If the lead guest's intercity leg is a train (condition **b** is true), the hotel is **Yunbo Hotel**.  

**Testable Condition:**  
If the lead guest's intercity transportation is a train (b = true), then the hotel is **Yunbo Hotel**.  

**Rationale:**  
In both examples, the lead guest traveled by high-speed train (b = true), and the correct hotel was **Yunbo Hotel**. The other conditions (e.g., arrival time, first visit, or meeting time) did not override this rule. The skill holds even when arrival times fall before 22:00 (d = false) or when the lead guest has visited before (e = false), as long as **b** is true. This aligns with the observed outcomes and confirms that **b** is the decisive factor in selecting **Yunbo Hotel**.  

**Note:** This rule excludes other hotels (e.g., Songting, Hechuan, Qinglan) when **b** is true, regardless of other conditions.
