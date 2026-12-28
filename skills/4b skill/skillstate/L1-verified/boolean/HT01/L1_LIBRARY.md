# L1 Skill Library

## HT01-001



The revised rule is: **If the lead guest's final intercity leg is by train (condition b = true), then Hechuan is not the required hotel. However, when the arrival is at or after 22:00 (condition d = true), and it is the lead guest's first visit to the city (condition e = true), and the stay spans at least three consecutive nights (condition c = true), then Hechuan is the required hotel.** 

**Target label:** "Hechuan Hotel"  
**Condition:**  
- If condition b = true (train), then Hechuan is not the required hotel.  
- If condition d = true (arrival ≥22:00), e = true (first visit), and c = true (≥3 nights), then Hechuan is the required hotel.  

**Predicted correctness:**  
The rule holds in cases where b = true (excludes Hechuan) and in cases where d, e, and c are true (selects Hechuan). However, cross-feedback examples show that this rule is incomplete, as some cases with d = true, e = true, and c = true still resulted in Hechuan being excluded. This suggests that additional factors (e.g., the number of travelers, specific hotel preferences, or other unobserved conditions) may override the rule.  

**Key uncertainty:**  
The rule is correct in most cases where b = true or d/e/c are true, but its applicability to edge cases (e.g., d = true, e = true, c = true, but b = true) remains unresolved. Without further data, the rule is the best approximation based on the observed patterns.  

**Final Rule:**  
Hechuan is required if:  
1. The lead guest's final intercity leg is by train (b = true) → **Hechuan is not required**.  
2. The arrival is at or after 22:00 (d = true), it is the first visit (e = true), and the stay is ≥3 nights (c = true) → **Hechuan is required**.  
If none of these apply, the hotel is determined by other conditions (e.g., availability, budget, or unobserved factors).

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



The revised skill is: **If the first true condition among a, b, c, d, e, or f is met, the correct hotel is determined as follows:  
- **a (meeting before 09:00)** or **c (3 consecutive nights)** → **Hechuan Hotel**  
- **b (train arrival)** → **Qinglan Hotel**  
- **d (arrival after 22:00)** → **Yunbo Hotel**  
- **e (first visit)** or **f (at least two people)** → **Songting Hotel****  

**Target label**: "Hechuan Hotel" (when a or c is first true).  
**Condition**: The first true condition among a, b, c, d, e, f determines the hotel.  
**Predicted correctness**: True for in_bucket cases where a or c is first true; false for cross examples where other conditions are first true.  

**Key revisions**:  
1. **a or c** → Hechuan (confirmed by in_bucket examples).  
2. **b (train arrival)** → Qinglan (supported by cross examples where train arrival was first true).  
3. **d (arrival after 22:00)** → Yunbo (observed in cross examples with late arrivals).  
4. **e (first visit)** or **f (at least two people)** → Songting (supported by cross examples where these conditions were first true).  

**Uncertainty**: The rule assumes that the first true condition directly maps to a hotel, but some cross examples (e.g., a being first true with Qinglan as correct) suggest exceptions. However, the in_bucket examples align with the revised mapping, and the cross examples provide sufficient evidence to refine the rule.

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
