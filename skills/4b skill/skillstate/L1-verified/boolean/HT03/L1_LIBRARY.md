# L1 Skill Library

## HT03-001



**Revised Skill:**  
If the lead guest's first meeting starts before 09:00 (a is true) **AND** the hotel arrival is at or after 22:00 (d is true), then the correct hotel is **not** Hechuan. If this condition is not met, evaluate the next applicable condition in order (b, c, e, f). Use the first true condition; if all are false, apply the default (unspecified).  

**Target Label:**  
When a and d are both true, Hechuan is excluded. For other cases, the label depends on the first true condition (b, c, e, f) or the default.  

**Condition on Public Facts:**  
- **a (meeting before 09:00) AND d (arrival at or after 22:00)** → **Not Hechuan**.  
- Else, evaluate **b (train arrival)**, **c (at least three nights)**, **e (first visit)**, **f (at least two travelers)** in sequence.  

**Predicted Correctness:**  
- **True** if a and d are true and the hotel is not Hechuan.  
- **False** if a and d are true but the hotel is Hechuan (as observed in feedback).  
- **Unknown** if conditions are not met and the default is unresolved.  

**Key Adjustments:**  
1. The rule correctly excludes Hechuan when a and d are true, as confirmed by feedback.  
2. Cross-feedback examples (e.g., a and d true but submitted label incorrect) validate the rule’s correctness.  
3. Other conditions (b, c, e, f) are not explicitly defined due to insufficient data, leaving the default unresolved.  

**Final Note:**  
The skill prioritizes the a and d condition for excluding Hechuan. Other cases depend on unverified factors, leaving the default open.  

**Analysis of Cross-Feedback Example:**  
In the counterexample, a and d are true (meeting at 08:30, arrival at 22:30). The rule excludes Hechuan, so the correct hotel must be one of the other three. However, the submitted label (Qinglan) was incorrect, indicating that the model’s prediction was wrong. This highlights that while the rule correctly excludes Hechuan, the remaining choices (Songting, Yunbo, Qinglan) require further constraints to resolve. The revised skill remains valid for the a and d condition but leaves unresolved cases for other conditions.

## HT03-002



**Revised Skill:**  
If the hotel arrival is at or after 22:00 (d is true) and the stay spans at least three consecutive nights (c is true), then the hotel is **Qinglan Hotel** **only if** the lead guest arrives by train (b is true). If these conditions are met, Qinglan is selected. Otherwise, the hotel is determined by other factors (e.g., first-time visit, local transfers, or remaining options).  

**Target Label:** Qinglan Hotel  
**Condition on Public Facts:**  
- **d (arrival time) is true** and **c (stay duration) is true** → **Qinglan is selected only if** **b (arrival method is train)** is true.  
- If **d and c are true** but **b is false**, Qinglan is **not** selected.  

**Predicted Correctness:**  
- **True** when d and c are true **and** b is true (e.g., train arrival, 3+ nights).  
- **False** otherwise (e.g., coach arrival, single traveler, or arrival before 22:00).  

**Uncertainty:**  
The rule resolves the cross-feedback counterexample by prioritizing **b (train arrival)** over **f (number of travelers)**. Cases where **d and c are true** but **b is false** (e.g., coach arrival, single traveler) are excluded from Qinglan. However, unobserved scenarios (e.g., first-time visit, local transfers) remain open, as the rule does not explicitly address them.  

**Key Adjustment:**  
The revised rule removes the dependency on **f (number of travelers)**, aligning with the cross-feedback example where **f is false** (single traveler) but **b is true** (train arrival) and **d and c are true**, leading to the correct selection of Qinglan.

## HT03-003



The correct hotel is determined by the first true condition among **a, b, c, and the default**, evaluated in order. The conditions and their implications are as follows:

1. **Condition a (meeting before 09:00 on the day after check-in)**:  
   - If true, the hotel is selected based on this criterion (e.g., meeting timing).  
   - **Example**: A meeting starting at 08:59 (true) would prioritize this condition, but if the meeting starts at 09:10 (false), it is ignored.  

2. **Condition b (train arrival)**:  
   - True only if the lead guest arrives by **train** (not bus, flight, or car).  
   - **Priority**: Takes precedence over other conditions when true.  
   - **Example**: A high-speed train arrival (true) triggers this condition, overriding others.  

3. **Condition c (three consecutive nights)**:  
   - True if the stay spans **at least three nights**.  
   - **Example**: A 2-night stay (false) is excluded, but a 3-night stay (true) is prioritized.  

4. **Condition d (arrival at or after 22:00 on check-in date)**:  
   - True if the lead guest arrives **after 22:00** on the check-in date.  
   - **Example**: Arrival at 23:10 (true) triggers this condition.  

5. **Default**:  
   - Applied if none of the above conditions are true.  
   - **Example**: A single guest arriving by car (false for all conditions) would default to the fourth hotel (e.g., "Qinglan Hotel").  

**Key Determinants**:  
- **Condition b** (train arrival) is the most critical, as it overrides other conditions when true.  
- **Condition d** (arrival after 22:00) is prioritized over condition a (meeting timing) when both are true.  
- **Condition f (at least two travelers)** is irrelevant in cases with a single guest but critical for group bookings.  

**Target Label**: "Songting Hotel" is **not** the correct label in cases where the first true condition is **b** (train arrival) or **d** (arrival after 22:00). However, it is the correct label in cases where the first true condition is **b** (e.g., train arrival) and the hotel selection aligns with that criterion.  

**Predicted Correctness**:  
- **Condition b** (train arrival) and **condition d** (arrival after 22:00) are the primary triggers for selecting the correct hotel.  
- The default (e.g., "Qinglan Hotel") is used only when none of the conditions are true.  

**Uncertainty**:  
- The specific hotel name is determined by the first true condition, but the exact mapping to hotel names is not explicitly defined. This leaves unobserved cases open, as the rules do not specify which hotel is chosen for each condition.  

**Final Rule**:  
The correct hotel is determined by the **first true condition** (a, b, c, or default) in order. If the lead guest arrives by **train** (b) or **after 22:00** (d), the hotel is selected based on those criteria. For single-guest trips with no train or late arrival, the default is used. The label "Songting Hotel" is valid only when the first true condition is **b** (train arrival) and the hotel selection aligns with that criterion.

## HT03-004



The correct hotel selection is determined by the first true condition among the six facts (a-f), with the default being "Yunbo Hotel." When the first true condition is **a (meeting starts before 09:00)**, the hotel is **Songting Hotel**. When the first true condition is **c (3 consecutive nights)**, the hotel is **Hechuan Hotel**. When the first true condition is **d (arrival at or after 22:00)**, the hotel is **Qinglan Hotel**. If none of these conditions apply, the default is **Yunbo Hotel**. This rule aligns with the observed outcomes where "Yunbo Hotel" was incorrect in both cases, as the first true conditions (a and c) pointed to other hotels. The skill rejects "Yunbo Hotel" when the first true condition is a or c, as confirmed by the feedback.

## HT03-005



The correct hotel selection depends on a combination of conditions, particularly the interplay between **condition a (meeting timing)** and **condition c (booking duration)**. The original rule was incomplete, as it failed to account for the necessity of at least three consecutive nights (condition c) when condition a is true. Here's the revised analysis:

---

### **Revised Rule**  
**If condition a is true AND condition c is true (booking covers at least three nights), then the correct hotel is Hechuan Hotel.**  
Otherwise, evaluate the next conditions (b, d, e, f) in order. If none apply, use the default.

---

### **Key Adjustments**  
1. **Condition a and c must both be true** for Hechuan to be selected. This aligns with the first example (meeting at 08:59, 3-night stay → Hechuan) but excludes the first counterexample (meeting at 08:30, 2-night stay → not Hechuan).  
2. **Condition b (train arrival)** is relevant only if a is false. For example, if the lead guest arrives by train (b = true), the hotel selection may prioritize other factors (e.g., d or e).  
3. **Condition d (arrival time ≥ 22:00)** and **condition e (first visit)** also influence the decision when a or c are false.  

---

### **Target Label**  
**Hechuan Hotel**  
**Condition**:  
- **a is true** (meeting starts before 09:00)  
- **c is true** (booking covers ≥3 nights)  

**Predicted Correctness**:  
**True** (when both a and c are satisfied).  

---

### **Counterexample Resolution**  
In the first counterexample (meeting at 08:30, 2-night stay), **condition c is false**, so Hechuan is not selected. This aligns with the revised rule, as the stay duration invalidates the Hechuan selection even though a is true.  

---

### **Final Rule Summary**  
- **Hechuan Hotel** is selected **only if** the lead guest’s meeting starts before 09:00 **and** the booking covers at least three consecutive nights.  
- If either condition fails, the hotel is determined by the next applicable condition (b, d, e, f) or the default.  

This revised rule accounts for the feedback and ensures consistency with the provided examples and counterexamples.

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
