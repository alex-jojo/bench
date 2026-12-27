

### Skill: Hotel Selection Based on First True Condition

**Procedure:**  
Evaluate the conditions in the order **a, b, c, d, e, f**. The first true condition determines the hotel as follows:  

- **a (meeting before 09:00 on the morning after check-in)** → **Songting Hotel**  
- **b (train arrival)** → **Songting Hotel**  
- **c (three consecutive nights)** → **Yunbo Hotel**  
- **d (arrival at or after 22:00 on check-in date)** → **Hechuan Hotel**  
- **e (first visit to destination city)** → **Yunbo Hotel**  
- **f (multiple travelers)** → **Qinglan Hotel** (default if all conditions are false)  

**Key Notes:**  
- **Condition a** and **b** both map to **Songting Hotel** when true.  
- **Condition c** and **e** both map to **Yunbo Hotel** when true, but **c** takes precedence if both are true.  
- **Condition d** maps to **Hechuan Hotel** when true.  
- If no conditions are true, the default is **Qinglan Hotel**.  

**Unresolved Conflicts:**  
- **Condition a** and **b** both map to **Songting Hotel**, but **H09** and **H17** suggest **Hechuan Hotel** in overlapping cases. This ambiguity requires further clarification.  
- **Condition c** and **e** both map to **Yunbo Hotel**, but **H20** indicates **Hechuan Hotel** when both are true. This may depend on the priority of conditions (e.g., **c** is evaluated before **e**).  

**Instance-Specific Guidance:**  
- Always prioritize the first true condition in the order **a → b → c → d → e → f**.  
- For **a** and **b**, **Songting Hotel** is the primary choice, but **Hechuan Hotel** may apply if **d** or **e** are also true.  
- For **c** and **e**, **Yunbo Hotel** is the default, but **Hechuan Hotel** may override if **d** is true.  
- **Qinglan Hotel** is the default only when all conditions are false.  

**Final Answer:**  
The correct hotel is determined by the first true condition in the order **a, b, c, d, e, f**, with the following mappings:  
- **a/b** → **Songting Hotel**  
- **c/e** → **Yunbo Hotel**  
- **d** → **Hechuan Hotel**  
- Default → **Qinglan Hotel**.