

```markdown
**Skill:**  
Evaluate the conditions in order (a → b → c). Use the first true condition to select the hotel. If all three are false, use the default.  

1. **If condition a (meeting before 09:00)** is true → **Songting Hotel**.  
   - Confirmed by H05, H07, H09, and H15. Feedback rules out alternatives like Qinglan and Yunbo for a.  
2. **Else if condition b (train arrival)** is true → **Yunbo Hotel**.  
   - Supported by H02, H04, H09, H13, H19, and H20. Feedback confirms Yunbo for train arrivals.  
3. **Else if condition c (three consecutive nights)** is true → **Hechuan Hotel**.  
   - Validated in H12 and H17.  
4. **Else (default)** → **Yunbo Hotel**.  
   - Default triggered in H03 and H18, where all three conditions (a, b, c) were false.  

**Instance-Specific Guidance:**  
- **Priority order**: a > b > c > default.  
- **Condition a** (meeting before 09:00) maps to **Songting Hotel** (confirmed by H05).  
- **Condition b** (train arrival) maps to **Yunbo Hotel** (confirmed by H02 and H04).  
- **Condition c** (three consecutive nights) maps to **Hechuan Hotel** (confirmed by H12).  
- **Default** (when a, b, c are false) maps to **Yunbo Hotel** (confirmed by H03).  

**Unresolved Alternatives:**  
- **Condition a** could map to **Qinglan Hotel** (H07), but feedback from H05 rules this out.  
- **Condition c** might map to **Yunbo Hotel** in some cases (e.g., H04), but H12 explicitly ties it to **Hechuan Hotel**.  
- **Default** could map to **Qinglan Hotel** (H18), but H03 and H18 suggest **Yunbo Hotel** is more consistent.  
```