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



The revised skill is determined by evaluating the lead guest's group size (f), travel mode (b), arrival time (d), and whether it's the first visit (e). The correct hotel is selected based on the following conditions:

1. **If f is true (group size ≥2) and b is true (final leg is train):**  
   - **If d is true (arrival ≥22:00) and e is true (first visit):** → **Songting Hotel**  
   - **If d is true (arrival ≥22:00) and e is false (not first visit):** → **Qinglan Hotel**  
   - **If d is false (arrival <22:00):** → **Hechuan Hotel**  

2. **Else (f or b is false):**  
   - **If f is false (group size <2) and d is true (arrival ≥22:00):** → **Hechuan Hotel**  
   - **If f is false (group size <2) and d is false (arrival <22:00):** → **Hechuan Hotel**  

**Target Label:** The correct label depends on the specific combination of conditions. However, the revised rule prioritizes the conditions above, ensuring consistency with the in_bucket and cross_feedback examples.  

**Predicted Correctness:**  
- For cases where **f and b are true**:  
  - If **d is true and e is true** → **Songting Hotel** (correct).  
  - If **d is true and e is false** → **Qinglan Hotel** (correct).  
  - If **d is false** → **Hechuan Hotel** (correct).  
- For cases where **f is false**:  
  - **Hechuan Hotel** is selected as the default (consistent with in_bucket examples).  

**Key Uncertainty:** The rule does not explicitly consider **condition a** (meeting time relative to 09:00), which may influence the selection in edge cases where a is true (e.g., meeting at 08:30). This could lead to discrepancies in scenarios where a is true but not evaluated in the rule.  

**Final Note:** The revised rule aligns with in_bucket examples and cross_feedback data, but further refinement may be needed to account for all six facts (a, b, c, d, e, f) as per the original problem structure.

## HT05-005



The revised rule must prioritize **f (number of travelers)** and **e (first-time visit)** to determine the correct hotel, ensuring that **Qinglan Hotel** is only selected when **f is true** (at least two travelers) and **e is true** (first-time visit) in conjunction with other conditions. The default is **Hechuan Hotel** when these criteria are unmet or conflicting. 

### **Target Label:**  
**Hechuan Hotel**  

### **Conditions:**  
1. **If (a is true AND f is true)** → **Qinglan Hotel**  
   (Meeting before 09:00 and at least two travelers)  
2. **If (b is true AND f is true)** → **Qinglan Hotel**  
   (Train arrival, high-speed train, or intercity coach, and at least two travelers)  
3. **If (c is true AND d is true AND f is true)** → **Qinglan Hotel**  
   (Three consecutive nights, arrival at or after 22:00, and at least two travelers)  
4. **Default:** **Hechuan Hotel** (when none of the above conditions are met or when f is false).  

### **Predicted Correctness:**  
- **Qinglan Hotel** is selected only when **f is true** and at least one of **a**, **b**, or **c** is met.  
- **Hechuan Hotel** is the default when **f is false**, **e is false**, or **d is false** (arrival before 22:00).  

### **Uncertainty:**  
- Cases where **f is true** but **e is false** (e.g., returning traveler) or **d is false** (arrival before 22:00) still default to **Hechuan Hotel**, as the rule explicitly requires **f** for Qinglan.  
- Overlapping conditions (e.g., a, b, c, d all true but f is false) are resolved by the default, ensuring consistency.  

### **Key Adjustments:**  
- The original rule incorrectly assumed **b and e** alone would trigger Qinglan. The revised rule now **requires f to be true** for all conditions involving **b** or **c**, but **e is not required** for **b** (train arrival) or **c** (three-night stay).  
- This aligns with cross-feedback examples where **f is false** (e.g., single traveler) or **e is false** (e.g., returning visitor) led to **Hechuan Hotel**, even when other conditions were met.  

### **Final Rule:**  
The correct hotel is **Qinglan Hotel** if **f is true** (at least two travelers) and **a**, **b**, or **c** is met (meeting before 09:00, train arrival, or three-night stay with arrival at or after 22:00). Otherwise, **Hechuan Hotel** is selected. This ensures consistency with all observed examples and counterexamples.

## HT05-006



The skill is: **If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the Songting Hotel is the required contract hotel.**  

This rule is derived from the example where a meeting at 08:30 (before 09:00) triggered the Songting Hotel. The logic hinges on condition **a** being the first true criterion, as it directly aligns with the meeting time constraint. While other conditions (e.g., train transport, three-night stay) are true in the example, the priority of evaluating **a** first ensures Songting is selected. This rule assumes that when **a** is met, the hotel is Songting, regardless of other factors. Counterexamples would require scenarios where **a** is false but the hotel is still Songting, but the example and problem constraints do not provide such cases, so this remains a testable hypothesis.

## HT05-007



The skill is that if **any of the conditions a (meeting before 09:00 on the day after check-in), b (lead guest's route is a train), or c (booking covers at least three consecutive nights) is true**, the contract hotel is **Yunbo Hotel**. This is derived from the examples where all correct cases satisfy at least one of these conditions, and the default (non-matching scenarios) would select other hotels. The rule prioritizes these conditions in order, and the first true one determines the hotel. 

**Testable Condition:**  
If **a OR b OR c** is true, then the contract hotel is **Yunbo Hotel**.  
**Rejection:** If none of a, b, or c are true, the hotel is not Yunbo.
