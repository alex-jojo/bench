

```markdown
## Skill: Hotel Selection Decision Procedure

**Priority Order**: Evaluate conditions in sequence:  
1. **Condition a** (meeting before 09:00 on day after check-in)  
2. **Condition b** (train intercity leg)  
3. **Condition c** (3 consecutive nights)  
4. **Condition f** (≥2 travelers)  
5. **Default** (if all above are false)

**Condition Mapping**:  
- **a = true**:  
  - Conflicting evidence:  
    - *Qinglan Hotel* (H01, H05, H19)  
    - *Hechuan Hotel* (H09)  
    - *Songting Hotel* (H13)  
  - **Action**: Select based on first true condition, but mapping is unresolved. Avoid Qinglan if feedback rules it out (H02, H04).  
- **b = true**:  
  - Conflicting evidence:  
    - *Hechuan Hotel* (H10, H14)  
    - *Yunbo Hotel* (H07, H11)  
  - **Action**: Prioritize train arrival; mapping to Hechuan or Yunbo is unresolved.  
- **c = true**:  
  - Conflicting evidence:  
    - *Hechuan Hotel* (H03)  
    - *Qinglan Hotel* (H01, H02)  
  - **Action**: Select if a/b are false; mapping is unresolved.  
- **f = true**:  
  - Conflicting evidence:  
    - *Yunbo Hotel* (H08)  
    - *Hechuan Hotel* (H15)  
  - **Action**: Use if all prior conditions fail; mapping is unresolved.  

**Default**:  
- Unresolved: May map to *Yunbo Hotel* (H08, H15) or *Hechuan Hotel* (H15).  

**Instance-Specific Guidance**:  
- Prioritize **a** over other conditions when true.  
- If **a** is true and feedback rules out Qinglan (e.g., H02), select from remaining options (Hechuan/Songting).  
- For **b**, default to *Hechuan Hotel* if train is confirmed, but verify against feedback (e.g., H11 rules out Songting).  
- **c** and **f** are secondary; use only if higher-priority conditions are false.  
- **Unresolved Alternatives**:  
  - Condition **a** maps to multiple hotels (Qinglan/Hechuan/Songting).  
  - Condition **b** maps to Hechuan/Yunbo.  
  - Default hotel selection is ambiguous.  
``` 

**Note**: Conflicts between conditions (e.g., a/b/c) are resolved by evaluation order. Feedback from historical submissions clarifies some mappings but leaves others unresolved. Always validate against the latest feedback for specific scenarios.