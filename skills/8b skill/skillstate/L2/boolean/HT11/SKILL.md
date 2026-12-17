

**Revised Skill:**  
The target label is **Yunbo Hotel** when the meeting starts strictly before 09:00 (a = true) and the arrival occurs at or after 22:00 on the check-in date (d = true). If the lead guest arrives by train (b = true) and it's their first visit (e = true), **Hechuan Hotel** is selected. If the stay covers at least three consecutive nights (c = true) and there are at least two people (f = true), **Qinglan Hotel** is chosen. Otherwise, the default is **Songting Hotel**.  

**Condition:**  
1. **If a = true (meeting < 09:00) AND d = true (arrival ≥ 22:00)** → **Yunbo Hotel**  
2. **If b = true (train arrival) AND e = true (first visit)** → **Hechuan Hotel**  
3. **If c = true (three nights) AND f = true (multiple travelers)** → **Qinglan Hotel**  
4. **Default** → **Songting Hotel**  

**Predicted Correctness:**  
- **Yunbo Hotel** is correct when a and d are true (e.g., early meeting and late arrival).  
- **Hechuan Hotel** is correct when b and e are true (e.g., train arrival for first-time visitors).  
- **Qinglan Hotel** is correct when c and f are true (e.g., extended stay with multiple travelers).  
- **Songting Hotel** is the default for all other cases.  

**Uncertainty:**  
The role of intercity transport (b) and unobserved factors like stay duration or meeting timing remains unresolved, leaving some scenarios unaddressed. However, this structure aligns with the majority of correct submissions in the training data.  

**Label Assignment:**  
- **Yunbo Hotel** (a and d)  
- **Hechuan Hotel** (b and e)  
- **Qinglan Hotel** (c and f)  
- **Songting Hotel** (default)  

This policy uses each public fact (a, b, c, d, e, f) exactly once across the three conditions and ensures all four labels are assigned uniquely.