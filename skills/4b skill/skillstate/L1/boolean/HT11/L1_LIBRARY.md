# L1 Skill Library

## HT11-001



The reusable skill is: **If the first true condition among a, b, c, or d is condition a (meeting starts before 09:00) or condition d (arrival at or after 22:00), then the correct hotel is not "Hechuan Hotel."**  

This rule is derived from the two examples:  
- In the first example, condition **d** (arrival at 23:10) is true, and the correct hotel is not Hechuan.  
- In the second example, condition **a** (meeting at 08:30) is true, and the correct hotel is not Hechuan.  

The rule rejects "Hechuan Hotel" when either **a** or **d** is the first true condition, as both cases show the submitted label ("Hechuan Hotel") is incorrect. This aligns with the observed outcomes and avoids conflicts with the conditions. The rule remains testable by checking the first true condition and its relationship to the hotel selection.

## HT11-002



The skill is to evaluate the conditions in order and select the first true condition, or the default if none apply. However, in the provided examples, the correct hotel is **not** "Qinglan Hotel" when the first true condition is **a** (meeting starts before 09:00) or when the default is used (all conditions false). This suggests that **"Qinglan Hotel" is excluded when the first true condition is a or the default is applied**. 

**Testable Condition**:  
If the first true condition is **a** (meeting starts before 09:00) or the default is used (all conditions false), then the correct hotel is **not** "Qinglan Hotel". This aligns with the observed outcomes in the examples, where "Qinglan Hotel" was incorrect in both cases. The rule rejects "Qinglan Hotel" in these scenarios, implying it is reserved for other conditions (e.g., when **b** is true or **d** is true).

## HT11-003



The skill is: **If the lead guest arrives by train (b is true) and arrives at or after 22:00 (d is true), the correct hotel is not Songting Hotel**.  

**Testable Condition**:  
If (b is true) AND (d is true), then the correct hotel is not "Songting Hotel".  

**Rationale**:  
- Both examples have **b = true** (train arrival) and **d = true** (arrival after 22:00).  
- In both cases, the correct hotel is not "Songting Hotel", suggesting this condition excludes it in such scenarios.  
- This rule aligns with the observed outcomes and avoids the incorrect label in the provided cases.  
- Other factors (e.g., first visit, group size) do not override this rule in these examples.

## HT11-004



The reusable skill is to evaluate the conditions in order (a, b, c, d, e, f) and select the hotel based on the first true condition. If none are true, use the default. The correct hotel is determined by the first applicable condition, as the submitted label must align with the first true condition's criteria. 

**Testable Condition:**  
If the lead guest arrives by train (b is true) or the meeting starts before 09:00 (a is true), the hotel is selected based on the first true condition. For example, if a is true, the hotel is "Songting Hotel"; if b is true, it is "Hechuan Hotel." If none apply, the default (e.g., "Qinglan Hotel") is used. This rule ensures the correct hotel is chosen based on the first valid condition. 

**Key Insight:**  
The first true condition (a, b, c, d, e, or f) determines the hotel, overriding subsequent conditions. This aligns with the problem's structure where each of the six facts is uniquely tied to one of the four options.

## HT11-005



The reusable skill is: **If any of the conditions a (meeting before 09:00), b (final intercity leg is a train), or c (booking covers at least three nights) is true, then the correct hotel is Hechuan.** 

This is supported by all examples where the correct label is Hechuan, regardless of which condition (a, b, or c) is met. When none of these conditions apply, the default (another hotel) would be selected, but the provided data only includes cases where Hechuan is correct. The rule holds because the first true condition (a, b, or c) consistently maps to Hechuan in the given trajectories. 

**Testable Condition:**  
If (a is true) OR (b is true) OR (c is true), then the label is "Hechuan". Otherwise, the label is determined by the default (not Hechuan).

## HT11-006



**Skill:** If the hotel arrival is at or after 22:00 on the scheduled check-in date (condition **d** is true), then the correct hotel is **Yunbo Hotel**.  

**Rationale:**  
Across all three examples, the correct hotel is **Yunbo Hotel** when the arrival time is **22:30** (which satisfies **d** = true). This aligns with the rule that **d** (arrival at or after 22:00) is the first true condition in these cases, overriding other potential conditions (e.g., **a** or **b**). The consistent application of **d** as the determining factor in all three examples suggests that **d** is the key condition for selecting Yunbo Hotel.  

**Testable Condition:**  
If **d** is true (hotel arrival at or after 22:00 on the check-in date), then the label is **Yunbo Hotel**. This rule excludes other hotels when **d** is true, as observed in the examples.
