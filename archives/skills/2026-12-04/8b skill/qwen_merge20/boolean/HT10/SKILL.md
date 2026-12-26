

## Skill: Hotel Selection Based on Conditions

**Decision Procedure:**  
Evaluate the following conditions in order **a → b → c**, and use the first true condition. If all three are false, use the default.  

1. **Condition a (Meeting before 09:00 on day after check-in):**  
   - **Select Songting Hotel** if true (supported by H02, H04, H14, H16).  
   - **Exclude Hechuan Hotel** (H05, H10, H14).  

2. **Condition b (Train arrival):**  
   - **Select Yunbo Hotel** if true (supported by H12, H17, H20).  
   - **Exclude Hechuan Hotel** (H03).  

3. **Condition c (Three consecutive nights):**  
   - **Select Qinglan Hotel** if true (supported by H11, H17).  
   - **Exclude Hechuan Hotel** (H15).  

**Default (if a, b, c are false):**  
- **Select Qinglan Hotel** (default in H07, H19).  
- **Exclude Hechuan Hotel** (H13).  

**Unresolved Alternatives:**  
- **Condition d (arrival after 22:00)** and **e/f (first visit/multi-travelers)** may influence selection in edge cases, but their mappings remain untested.  
- Conflicts exist for **condition a** (e.g., H01, H09, H18), but **Songting Hotel** is prioritized due to higher consistency.  

**Instance-Specific Guidance:**  
- Prioritize **a** (early meetings) over **b** (train arrival) or **c** (stay length).  
- Avoid **Hechuan Hotel** in scenarios where **a** or **b** is true.  
- Use **Qinglan Hotel** as the default when no explicit conditions apply.  

**Conflicts & Resolutions:**  
- **Condition a** maps to **Songting Hotel** (majority of sources), overriding earlier conflicts (H01, H09).  
- **Condition b** maps to **Yunbo Hotel** (consistent across H12, H17, H20).  
- **Condition c** maps to **Qinglan Hotel** (H11, H17), excluding **Hechuan Hotel**.  
- **Default** is **Qinglan Hotel** (H07, H19), avoiding **Hechuan Hotel**.  

**Final Skill:**  
```markdown
When evaluating a business trip itinerary:
1. If **a** (meeting before 09:00 on day after check-in) is true, select **Songting Hotel**.
2. Else if **b** (train arrival) is true, select **Yunbo Hotel**.
3. Else if **c** (three consecutive nights) is true, select **Qinglan Hotel**.
4. Else, default to **Qinglan Hotel**.
```