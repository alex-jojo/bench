

**Decision Policy:**

**Condition 1:** If the meeting starts before 09:00 on the morning after check-in (**a = true**) **AND** the lead guest is visiting the city for the first time (**e = true**) **AND** the final intercity leg is a train (**b = true**), select **Songting Hotel**.  
**Condition 2:** If the lead guest arrives at or after 22:00 on the check-in date (**d = true**) **AND** the booking covers at least three consecutive nights (**c = true**), select **Yunbo Hotel**.  
**Condition 3:** If the trip includes at least two people (**f = true**), select **Hechuan Hotel**.  
**Default:** If none of the above conditions are met, select **Qinglan Hotel**.  

---

**Rationale and Fact Usage:**  
- **Condition 1** uses facts **a, e, b** (early meeting, first visit, train travel) and aligns with HT06-003's confirmed example where **Songting Hotel** was correct under these conditions.  
- **Condition 2** uses **d, c** (late arrival, 3+ nights) and matches HT06-008's confirmed cases where **Yunbo Hotel** was correct under these conditions.  
- **Condition 3** uses **f** (group size ≥2) and corresponds to HT06-005’s case where **Hechuan Hotel** was correct when **f = true** (group size ≥2) and other conditions (e.g., **c, e, d**) were not met.  
- **Default** (**Qinglan Hotel**) is used when none of the above conditions apply, ensuring all six facts (**a, b, c, d, e, f**) are used exactly once across the three conditions.  

**Uncertainty:**  
- The policy assumes **Condition 3** (group size ≥2) directly maps to **Hechuan Hotel**, but this is not explicitly confirmed in the data. Additional examples would clarify this mapping.  
- **Qinglan Hotel** is the default, but no explicit conditions for it are derived from the data. Its selection is inferred as the remaining option.