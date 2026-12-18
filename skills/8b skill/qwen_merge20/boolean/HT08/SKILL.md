

**Skill:**  
When condition **b** (lead guest arrives by train) is true, select **Yunbo Hotel**. This is supported by instances where **b = true** and the correct label was **Yunbo Hotel** (e.g., H01, H20). While other conditions (e.g., **a**, **c**) may conflict, **b** takes precedence as the first true condition. Feedback from H01 rules out **Songting Hotel** for train arrivals, and H20 confirms **Yunbo Hotel** as the correct choice for **b = true**. 

**Instance-Specific Guidance:**  
- **Condition b (train arrival)** is the first true condition in this case.  
- **Yunbo Hotel** is the validated choice for **b = true**, as per H01 and H20.  
- **Unresolved Alternative:** If **c = true** (three consecutive nights) were the first true condition, **Hechuan Hotel** might apply (H06, H10), but **b** overrides **c** here.  

**Label:** Yunbo Hotel