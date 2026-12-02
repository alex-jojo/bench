

```markdown
## Decision Procedure for Hotel Selection

**Priority Order of Conditions:**  
1. **Condition c** (three consecutive nights)  
2. **Condition b** (train arrival)  
3. **Condition a** (meeting before 09:00)  
4. **Default** (if all conditions are false)  

**Mapping Rules:**  
- **If condition c is true**: Select **Hechuan Hotel** (confirmed in H01, H10, H12, H18, H20).  
- **Else if condition b is true**: Select **Hechuan Hotel** (confirmed in H06, H20, H18).  
- **Else if condition a is true**: Select **Yunbo Hotel** (confirmed in H09, H12, H19).  
- **Else (default)**: Select **Yunbo Hotel** (confirmed in H07, H13).  

**Unresolved Alternatives:**  
- **Condition d (arrival after 22:00)** and **condition e (first visit)** are not directly mapped to hotels in this framework, as their influence is unclear (e.g., H02, H11).  
- **Condition f (multiple travelers)** is not explicitly tied to a hotel in any source.  

**Instance-Specific Guidance:**  
- Prioritize **condition c** (three consecutive nights) as the primary determinant, as it consistently maps to **Hechuan Hotel**.  
- **Condition b** (train arrival) also maps to **Hechuan Hotel**, but only when **condition c** is false.  
- **Condition a** (meeting before 09:00) maps to **Yunbo Hotel** in some cases, but this is less consistent (e.g., H05).  
- The **default** (e.g., H07) is **Yunbo Hotel**, but further testing is needed to confirm its reliability.  

**Conflicts and Exceptions:**  
- **Condition a** sometimes conflicts with other conditions (e.g., H05, H12), but the priority order ensures **condition c** or **b** overrides it.  
- **Condition d** (arrival after 22:00) may influence the default in some cases (e.g., H02), but its mapping remains unresolved.  
- **Condition e** (first visit) and **condition f** (multiple travelers) are not explicitly tied to hotels in the current framework.  

**Final Skill:**  
If the booking covers at least three consecutive nights (condition c), select **Hechuan Hotel**. If not, check if the lead guest arrived via train (condition b) and select **Hechuan Hotel**. If neither, check if a meeting starts before 09:00 (condition a) and select **Yunbo Hotel**. If all conditions are false, default to **Yunbo Hotel**.
```