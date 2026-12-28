# L1 Skill Library

## HT02-001



The revised skill is: **When the lead guest arrives by train (b = true), the hotel is selected based on whether it is the lead guest's first visit (e = true or false) and the arrival time at 22:00 (d = true). If the lead guest is visiting for the first time (e = true), the hotel is not Hechuan; if they have visited before (e = false), the hotel is Hechuan.**  

**Target Label:** Hechuan Hotel  
**Condition on Public Facts:**  
- **b = true** (train arrival)  
- **d = true** (arrival at or after 22:00)  
- **e = false** (not a first visit)  

**Predicted Correctness:** True  

**Explanation:**  
The rule is derived from the cross-feedback examples where:  
1. When the lead guest arrives by train (b = true), the hotel selection hinges on whether it is their first visit (e) and arrival time (d).  
2. If the lead guest is not visiting for the first time (e = false), the correct hotel is **Hechuan Hotel** (as confirmed in the third cross-feedback example).  
3. If the lead guest is visiting for the first time (e = true), the correct hotel is not Hechuan, aligning with the first cross-feedback example where the submitted label was incorrect.  

The conditions are evaluated in order, and **b = true** (train arrival) is the first true condition. The hotel is then determined by the combination of **e = false** (not a first visit) and **d = true** (arrival at 22:00 or later), leading to the selection of **Hechuan Hotel**. This rule accounts for the observed patterns in the examples and aligns with the constraints provided.

## HT02-002



The correct hotel selection is determined by the first applicable condition among a, b, c, d, e, f. The revised rule is as follows:

**Target Label:** "Qinglan Hotel"  
**Condition:** If the first applicable condition is **a** (meeting starts before 09:00 on the day after check-in) **or** **c** (booking covers at least three consecutive nights), the correct hotel is **not Qinglan**. However, if the first applicable condition is **d** (hotel arrival at or after 22:00 on the check-in date), the correct hotel is **Qinglan**. This aligns with the observed counterexamples where Qinglan was correct when **d** was true, even if **a** or **c** were also true.  

**Predicted Correctness:**  
- **a or c** → Not Qinglan  
- **d** → Qinglan  

This rule accounts for the counterexamples where Qinglan was correct despite **a** or **c** being true, by prioritizing **d** when it applies. The default (fourth option) is not explicitly defined here but is implied to resolve cases where none of the first three conditions apply.  

**Uncertainty:**  
- When multiple conditions (e.g., **a** and **d**) are true, the rule prioritizes **d** over **a** or **c**, but the exact priority of overlapping conditions remains unverified.  
- Cases where **e** (first visit) or **f** (trip size) interact with other conditions are not fully clarified by the provided data.  

This revised rule balances the original constraints with the counterexamples, ensuring consistency with both the in_bucket and cross_feedback data.

## HT02-003



The revised skill is: **If condition b (the lead guest's final intercity leg is a train) is the first true condition, then the correct hotel is not Songting Hotel**. This rule is derived from the consistent pattern in the in_bucket records where b being true (train) leads to Songting being incorrect. However, cross_feedback examples show that when b is true, the correct hotel may not be Songting but could be another option (e.g., Hechuan or Yunbo), indicating that Songting is only excluded when b is the first true condition, not necessarily the sole determinant. The target label is **Hechuan Hotel**, as it aligns with the first true condition (b) in some cases where Songting was excluded. The condition on the public facts is: **If b is true, then Songting is not the correct hotel**. The predicted correctness is **false** for Songting when b is true, but **unknown** for other hotels when b is true due to conflicting cross_feedback examples. 

**Target Label**: Hechuan Hotel  
**Condition on Public Facts**: If condition b (train) is the first true condition, then Songting Hotel is excluded.  
**Predicted Correctness**: Songting Hotel is incorrect when b is true; other hotels (Hechuan, Yunbo, Qinglan) remain uncertain due to conflicting cross_feedback examples.

## HT02-004



The reusable skill is that **Hechuan Hotel is selected when any of the following conditions are true**:  
1. The meeting starts strictly before 09:00 on the day after check-in (**a is true**).  
2. The lead guest travels by train (**b is true**) and the stay covers at least three consecutive nights (**c is true**).  
3. The lead guest is visiting the city for the first time (**e is true**) and there are at least two people on the trip (**f is true**).  

This rule applies because all four observed cases where the correct label is "Hechuan Hotel" satisfy at least one of these conditions. If none of these conditions are met, the default (which is not explicitly defined here) would apply, but the provided examples consistently align with this logic. The skill prioritizes the earliest true condition in the order **a → b → e/f** to determine the hotel.  

**Testable Condition**:  
If **a is true** OR **(b is true AND c is true)** OR **(e is true AND f is true)**, then the label is **Hechuan Hotel**.

## HT02-005



The revised skill must prioritize **condition a (meeting time)** and **condition e (first visit)** as critical factors, while ensuring consistency with observed data and counterexamples. Here is the refined rule:

---

### **Revised Skill**  
**If the lead guest's first meeting after check-in starts strictly before 09:00 (condition a is true) and this is **not** their first visit to the city (condition e is false), then select the Qinglan Hotel.**  
**Otherwise**, evaluate the next conditions in order:  
- **b (train arrival)**: If true, select the hotel based on the lead guest's final intercity leg (train).  
- **c (three consecutive nights)**: If true, select the hotel based on the booking duration.  
- **d (arrival at or after 22:00)**: If true, select the hotel based on arrival timing.  
- **f (at least two travelers)**: If true, select the hotel based on group size.  
**If none of these conditions are true, default to the hotel that aligns with the most common pattern in the data.**

---

### **Target Label**  
**Qinglan Hotel** (when **a is true and e is false**).  

---

### **Key Conditions**  
1. **a (Meeting time)**: True if the first meeting starts at 08:59 or earlier.  
2. **e (First visit)**: True if the lead guest has visited the city before.  
3. **Priority**: **a is evaluated first**, but **e can override a in specific cases** (e.g., when a is true but e is also true, other conditions take precedence).  
4. **Uncertainty**:  
   - When **a is true and e is true**, the correct label depends on **b, c, d, or f**, which are not fully resolved by the current rule.  
   - **Condition b (train arrival)** is true for trains (not coaches, flights, or cars), but the hotel selection logic for b is not explicitly defined in the revised skill.  

---

### **Predicted Correctness**  
- **Qinglan Hotel**: Correct when **a is true and e is false**.  
- **Other hotels (Hechuan, Songting, Yunbo)**: Selected when **a is false or e is true**, or when other conditions (b, c, d, f) are true.  
- **Uncertainty**: When **a is true and e is true**, the correct label depends on **b, c, d, or f**, which require further clarification.  

---

### **Final Notes**  
The revised skill aligns with the in_bucket and cross_feedback data but acknowledges **uncertainty in cases where a and e are both true**. The rule prioritizes **a over e** in most scenarios, but **e can override a in specific contexts** (e.g., when other conditions like b or c are true). Further refinement is needed to resolve ambiguity in cases where **a and e are both true**.

## HT02-006



The reusable skill is: **If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), then the Songting Hotel is the required contract hotel.**

**Rationale:**  
In both observed cases, the first condition (a) is true (meetings start at 08:30, before 09:00). The correct label in both instances is "Songting Hotel," indicating that when condition a is satisfied, this hotel is selected. While other conditions (e.g., d: arrival after 22:00) are also true in both cases, the priority of checking condition a first (as per the problem's evaluation order) ensures that a is the decisive factor. This rule aligns with the observed outcomes and avoids overfitting to specific cases, as it generalizes to scenarios where a is true, regardless of other conditions.  

**Testable Condition:**  
If **a** (meeting starts before 09:00) is true, then the label is **"Songting Hotel"**.  
This excludes other hotels when a is true, even if other conditions (e.g., d or e) also apply.
