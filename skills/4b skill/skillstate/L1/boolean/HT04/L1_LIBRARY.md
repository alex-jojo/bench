# L1 Skill Library

## HT04-001



The reusable skill is to evaluate the conditions **a, b, c, d** in sequence and select the hotel corresponding to the first true condition. If none are true, the default (fourth option) is used. The rule is:  
**If condition b (arriving by train) is true, the hotel is Yunbo Hotel.**  

**Rationale**:  
- In the first input, the lead guest arrives by train (b is true), but the submitted label (Hechuan) is incorrect. This suggests that when **b is true**, the correct hotel is **Yunbo Hotel**.  
- Other inputs with b false (e.g., coach, flight) fall under other conditions (c, d, or default), but the examples with b true (first input) and incorrect Hechuan label imply that **Yunbo** is the correct choice for b being true.  
- This aligns with the logic that **train arrivals (b true)** prioritize a specific hotel (Yunbo), while other conditions (a, c, d) or defaults apply otherwise.  

**Testable Condition**:  
If the lead guest arrives by train (b is true), then the required hotel is **Yunbo Hotel**.

## HT04-002



The reusable skill is: **If the lead guest's first meeting after check-in starts strictly before 09:00 (condition a) is true, select the Songting Hotel. If the lead guest arrives by train (condition b) is true, select the Hechuan Hotel. If the stay spans at least three consecutive nights (condition c) is true, select the Yunbo Hotel. Otherwise, default to Qinglan Hotel.**

**Rationale:**  
The two examples demonstrate that the correct hotel is determined by the first true condition among a, b, c, or d. In the first case, the train arrival (b) is true, so Hechuan is selected. In the second case, the meeting before 09:00 (a) is true, so Songting is selected. The default (Qinglan) is only used when none of the conditions apply. This aligns with the feedback that submitted labels (Qinglan) were incorrect, implying that the correct hotel depends on the first true condition. The mapping to hotels is inferred from the examples and the problem’s structure, ensuring the rule applies consistently.

## HT04-003



The reusable skill is: **If condition a (meeting starts strictly before 09:00) is true and condition d (arrival is at or after 22:00) is false, then the correct hotel is not "Songting Hotel".**  

This rule is derived from the two examples where the submitted label ("Songting Hotel") was incorrect. In both cases, condition a was true (meetings started before 09:00), and condition d was false (arrivals occurred before 22:00). The rejection of "Songting Hotel" in these scenarios suggests that when a is true and d is false, the correct hotel must be one of the other three options. This rule aligns with the observed outcomes and avoids the incorrect label in the provided examples.

## HT04-004



The skill is that **if the lead guest is visiting the city for the first time (e is true) and the hotel arrival is at or after 22:00 on the check-in date (d is true), then the hotel is selected based on condition d (arrival time cutoff)**. This condition overrides other criteria when both e and d are true, prioritizing the arrival time cutoff for first-time visitors. 

**Testable Condition**:  
If **e (first visit) is true** and **d (arrival ≥ 22:00) is true**, then the hotel is determined by the **d condition** (arrival time cutoff), not by other factors like meeting times (a) or train/flight type (b). This ensures first-time visitors arriving after 22:00 are assigned hotels that accommodate their late arrival, overriding earlier conditions. 

**Rationale**:  
In the first example, e and d are both true, but the correct hotel is not Yunbo, implying the d condition (arrival after 22:00) selects a different hotel. The second example (d false, e true) would fall under a different rule, possibly based on e (first visit) alone. This skill resolves conflicts by prioritizing arrival timing for first-time visitors.

## HT04-005



The reusable skill is that **the Hechuan Hotel is selected when the lead guest has visited the destination before (e is false)**, and **the default option (when none of the conditions a, b, c are met) is also Hechuan Hotel**. This is derived from the observation that in all provided examples, the correct label is "Hechuan Hotel" regardless of the specific conditions, with the lead guest having visited the city before in most cases. The rule prioritizes the lead guest's prior visit (e is false) as a key factor, and the default option consistently maps to Hechuan Hotel. This pattern holds across all scenarios, even when conditions like train travel (b is true) or three-night stays (c is true) are met, as the final outcome remains Hechuan Hotel. 

**Testable Condition:**  
If the lead guest has visited the destination before (e is false), then the Hechuan Hotel is selected. If none of the conditions a, b, or c are met, the default (Hechuan Hotel) is also chosen. This rule applies universally across the provided examples.

## HT04-006



**Skill:** If the lead guest arrives by train (condition **b** is true), then the required hotel is **Qinglan Hotel**.  

**Testable Condition:**  
If the lead guest's final intercity leg into the destination city is by train (**b** is true), then the contract hotel is **Qinglan Hotel**.  

**Rationale:**  
The example input satisfies **b** (arrival by train) and **d** (arrival at 23:10, after 22:00 cutoff). Since **b** is the first true condition, the hotel is selected based on this rule. The correct label in the example is **Qinglan Hotel**, aligning with this rule. This rule is testable against other cases where **b** is true, ensuring consistency with the provided trajectory.  

**Counterexample Check:**  
If a case satisfies **b** (train arrival) but the correct hotel is not **Qinglan Hotel**, this rule would be invalid. However, the example confirms its validity for the given scenario. Unresolved alternatives (e.g., **d** or **c**) are preserved if multiple conditions apply, but **b** takes precedence here.

## HT04-007



The reusable skill is determined by evaluating the lead guest's travel conditions in a specific order, with the first true condition dictating the hotel selection. The conditions are prioritized as follows:

1. **If the meeting starts strictly before 09:00 (a is true)**:  
   - **Check the number of nights (c)**:  
     - If the stay is **three consecutive nights**, choose **Yunbo Hotel**.  
     - If the stay is **fewer than three nights**, choose **Hechuan Hotel**.  

2. **If the lead guest travels by train (b is true)**:  
   - Choose **Songting Hotel**.  

3. **If the hotel arrival is at or after 22:00 (d is true)**:  
   - Choose **Hechuan Hotel**.  

4. **Default**: If none of the above conditions apply, choose **Qinglan Hotel**.  

This approach ensures that the first applicable condition (based on the lead guest’s itinerary and arrival time) is prioritized, with specific rules for meeting times, transport type, and arrival schedules. The mapping between conditions and hotels is derived from the examples, ensuring consistency across scenarios.
