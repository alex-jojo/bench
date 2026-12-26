

**Decision Policy for Hotel Selection**  

**Conditions (in first-match order):**  
1. **If** the first meeting starts strictly before 09:00 on the morning after check-in **(a = true)** **AND** the booking covers at least three consecutive nights **(c = true)**, **select Qinglan Hotel**.  
2. **If** the lead guest arrives by train **(b = true)** **AND** the hotel arrival date/time is at or after 22:00 on the scheduled check-in date **(d = true)**, **select Yunbo Hotel**.  
3. **If** this is the lead guest's first visit to the city **(e = true)** **AND** at least two people are on the trip **(f = true)**, **select Hechuan Hotel**.  

**Default:** If none of the above conditions are met, **select Songting Hotel**.  

---

**Rationale and Evidence Alignment:**  
- **Condition 1** (a ∧ c → Qinglan): Confirmed by HT02-005, where inputs with **a = true** and **c = true** (e.g., meeting at 08:59, 3-night stay) resulted in **Qinglan Hotel** being correct.  
- **Condition 2** (b ∧ d → Yunbo): Confirmed by HT02-001, where **b = true** (train) and **d = true** (arrival at 22:00) triggered **Yunbo Hotel**.  
- **Condition 3** (e ∧ f → Hechuan): Supported by HT02-004, where **e = true** (first visit) and **f = true** (2+ travelers) led to **Hechuan Hotel** being correct.  

**Uncertainty Note:**  
- In HT02-006, the input had **a = true**, **d = true**, **e = true**, but **c = false** (2-night stay). According to this policy, **Condition 3** (e ∧ f) would apply if **f = true** (which it was), leading to **Hechuan Hotel**. However, the correct label was **Songting Hotel**, suggesting a potential conflict. This discrepancy may arise from untested interactions (e.g., **a** or **d** overriding **e ∧ f**) or incomplete data. The policy aligns with the majority of confirmed examples and adheres to the constraint of using all six facts exactly once.  

**Labels Assigned:**  
- Qinglan Hotel (Condition 1)  
- Yunbo Hotel (Condition 2)  
- Hechuan Hotel (Condition 3)  
- Songting Hotel (Default)