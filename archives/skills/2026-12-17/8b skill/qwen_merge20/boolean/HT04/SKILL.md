

```markdown
## Decision Procedure

**Priority Order:**  
1. **Condition a** (meeting before 09:00 on check-in day) → **Hechuan Hotel**  
   - Confirmed by H06, H07, H19, and H19.  
   - **Feedback:** Incorrect submissions for "Songting" (H05, H15) and "Hechuan" (H05) rule out other options.  

2. **Condition b** (train arrival) → **Qinglan Hotel**  
   - Confirmed by H02, H04, and H11.  
   - **Feedback:** H01's incorrect "Qinglan" rules out direct mapping but aligns with H02's example.  

3. **Condition c** (three consecutive nights) → **Yunbo Hotel**  
   - Confirmed by H11 (indirectly) and H14.  
   - **Feedback:** H14's incorrect "Hechuan" and H11's "Hechuan" rejection support this.  

4. **Default** (a, b, c false) → **Songting Hotel**  
   - Confirmed by H20 and H13.  
   - **Feedback:** H13's "Hechuan" default is an exception, but H20's "Songting" is consistent.  

**Unresolved Conflicts:**  
- **Condition b** mappings (Qinglan vs. Hechuan) require further data.  
- **Condition a** conflicts (Hechuan vs. Songting) are resolved by H06/H07.  
- **Condition d** (arrival after 22:00) and **e** (first visit) remain untested.  

**Guidance:**  
- **Always prioritize condition a** first. If true, select **Hechuan Hotel**.  
- If **a is false**, check **b**. If true, select **Qinglan Hotel**.  
- If **b is false**, check **c**. If true, select **Yunbo Hotel**.  
- If all three are false, use the default (**Songting Hotel**).  
- **Avoid Qinglan** when **b = true** in H01, but retain it for other cases.  
- **Do not assume** **d** or **e** override earlier conditions unless explicitly tested.  
```