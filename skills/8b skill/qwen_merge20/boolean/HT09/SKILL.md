

```markdown
## Skill:  
1. **If condition b (train intercity leg) is true**, select **Qinglan Hotel**. This is the most consistently supported mapping (H01, H09).  
2. **Else if condition a (meeting before 09:00 on the day after check-in) is true**, select **Yunbo Hotel** (H07, H17).  
3. **Else if condition c (three consecutive nights) is true**, select **Hechuan Hotel** (H18).  
4. **Else if condition d (arrival after 22:00) is true**, select **Hechuan Hotel** (H04, H20).  
5. **Else if condition e (first visit) is true**, select **Yunbo Hotel** (H12, H15).  
6. **Else if condition f (group size ≥2) is true**, select **Songting Hotel** (H05).  
7. **Default**: If all conditions are false, select **Hechuan Hotel** (H04, H20).  

## Unresolved Alternatives:  
- **Condition a** mappings conflict: Some sources suggest **Songting Hotel** (H02, H11), while others rule it out (H03, H13, H14, H15, H16).  
- **Condition d** and **f** interaction: H05 indicates **Songting Hotel** when both are true, conflicting with the priority of d over f.  
- **Condition c** ambiguity: H19 suggests **Yunbo Hotel**, but H18 supports **Hechuan Hotel**.  

## Instance Guidance:  
- **Prioritize condition b** for train arrivals (Qinglan).  
- **Use condition a** for early meetings (Yunbo), but verify against feedback.  
- **Condition c** (three nights) maps to Hechuan, but confirm with feedback if conflicting.  
- **Avoid Songting Hotel** when **a** is true (H03, H13, H14, H15, H16).  
- **Default to Hechuan Hotel** if all conditions fail, as it aligns with multiple sources (H04, H20).  
```