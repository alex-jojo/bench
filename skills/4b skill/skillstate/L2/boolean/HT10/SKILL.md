

**Decision Policy:**

**Condition 1:** If **a (meeting starts before 09:00)** is true and **e (first visit)** is true, then the hotel is **Hechuan Hotel**.  
**Condition 2:** If **d (arrival at or after 22:00)** is true and **f (at least two travelers)** is true, then the hotel is **Songting Hotel**.  
**Condition 3:** If **b (train travel)** is true and **c (three consecutive nights)** is true, then the hotel is **Yunbo Hotel**.  
**Default:** If none of the above, select **Qinglan Hotel**.  

---

**Explanation:**  
- **Condition 1** prioritizes early meetings (a) and first-time visits (e), aligning with the example where Hechuan was chosen when a and e were true.  
- **Condition 2** uses arrival timing (d) and group size (f), reflecting the rule that Songting is selected when arrival is late (d) and the group is large (f).  
- **Condition 3** ties train travel (b) and stay duration (c) to Yunbo, as seen in the example where a train arrival and three-night stay triggered Yunbo.  
- **Default (Qinglan)** covers all remaining cases, ensuring all six facts (a, b, c, d, e, f) are used exactly once across conditions.  

**Uncertainty:**  
- In cases where **d is true but f is false** (e.g., HT10-006), the policy defaults to Qinglan, conflicting with the correct label Songting. This suggests potential gaps in the rule, but the training data does not provide sufficient evidence to refine it further.  
- The interplay between **a, e, and d** in overlapping scenarios (e.g., first visits with late arrivals) requires further validation.  

**Final Label Assignment:**  
- Hechuan Hotel (Condition 1)  
- Songting Hotel (Condition 2)  
- Yunbo Hotel (Condition 3)  
- Qinglan Hotel (Default)