

```markdown
## Skill:  
Evaluate conditions in order: **a** → **b** → **c**. The first true condition determines the hotel. If none are true, use the default **Qinglan Hotel**.  

### Condition Mapping:  
- **Condition a (meeting before 09:00 on day after check-in)**:  
  - **Songting Hotel** is selected in H01, H12, H16, H20.  
  - **Qinglan Hotel** is selected in H04, H11.  
  - **Hechuan Hotel** is selected in H09.  
  - **Unresolved**: Conflicting mappings exist; Songting is most frequently associated with **a** but not universally confirmed.  

- **Condition b (train arrival)**:  
  - **Songting Hotel** is selected in H03, H13, H15.  
  - **Qinglan Hotel** is ruled out in H13.  
  - **Unresolved**: Songting is the most consistent mapping for **b**, but exceptions exist.  

- **Condition c (three consecutive nights)**:  
  - **Songting Hotel** is selected in H19.  
  - **Hechuan Hotel** is selected in H14.  
  - **Unresolved**: Conflicting mappings; Songting is prioritized unless overridden.  

### Default (all conditions false):  
- **Qinglan Hotel** (H05, H15).  

### Instance-Specific Guidance:  
1. **Prioritize condition a** when applicable, as it is most frequently linked to **Songting Hotel**.  
2. If **a** is false, check **b** (train arrival) and select **Songting Hotel** if true.  
3. If **b** is false, check **c** (three nights). If true, select **Songting Hotel** (H19) unless H14’s **Hechuan Hotel** applies.  
4. **Avoid Qinglan Hotel** unless all conditions are false.  

### Unresolved Alternatives:  
- **Condition a** may map to **Qinglan** or **Hechuan** in specific cases (H04, H09).  
- **Condition c** could map to **Hechuan** (H14) or **Songting** (H19).  
- **Condition b** might override **a** in some scenarios (H13).  
- **Default (Qinglan)** is confirmed in H05 but not explicitly tested for all condition combinations.  
```