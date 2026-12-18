

```markdown
## Decision Procedure for Hotel Selection

**Priority Order:**  
1. **Condition a** (meeting starts strictly before 09:00 on the day after check-in)  
2. **Condition b** (train arrival)  
3. **Condition c** (3 consecutive nights)  
4. **Default** (when a, b, c are false)  

**Mapping Rules:**  
- **Condition a = true**: Select **Hechuan Hotel** (confirmed in H06, H07, H19).  
- **Condition b = true**:  
  - Conflicts exist (H03: Songting, H18: Hechuan, H14: Yunbo).  
  - **Unresolved**: No consistent mapping for b; prioritize based on additional context (e.g., stay duration, arrival time).  
- **Condition c = true**:  
  - Conflicts exist (H11: Hechuan was incorrect, H20: default resolves to Songting).  
  - **Unresolved**: No direct mapping; evaluate alongside other conditions.  
- **Default**:  
  - Select **Songting Hotel** (confirmed in H20) if a, b, c are false.  

**Instance-Specific Guidance:**  
- **Condition a** takes precedence over b and c.  
- **Condition b** may map to Songting, Hechuan, or Yunbo, but no definitive rule exists.  
- **Condition c** requires further data to resolve its mapping.  
- **Default** (Songting) applies when a, b, c are false.  

**Unresolved Conflicts:**  
- **Condition b** maps to multiple hotels (Songting, Hechuan, Yunbo).  
- **Condition c** and **default** require additional observations to clarify their associations.  
- **Condition a** is reliably mapped to Hechuan, but other sources suggest Songting (invalidated by feedback).  

**Actionable Steps:**  
1. Evaluate **condition a** first. If true, select **Hechuan Hotel**.  
2. If a is false, check **condition b**. If true, use **Songting Hotel** (preferred based on H03) unless other factors (e.g., stay duration) suggest alternatives.  
3. If b is false, evaluate **condition c**. If true, use **Qinglan Hotel** (tentative based on H11) or default to **Songting Hotel** if c is false.  
4. If all three conditions are false, select **Songting Hotel** by default.  
``` 

**Note:** Conflicts in condition b and c require further data to resolve. Prioritize **condition a** and the default (Songting) for consistency.