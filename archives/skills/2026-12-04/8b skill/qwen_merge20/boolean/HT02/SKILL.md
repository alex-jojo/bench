

```markdown
## Consolidated Skill for Hotel Selection

**Decision Procedure:**
1. **Condition a (meeting before 09:00)**: 
   - If **true**, select **Qinglan Hotel** (confirmed in H05, H16). 
   - **Exception**: If **condition d (arrival ≥22:00)** is also true, select **Songting Hotel** (H13). 
   - **Feedback Note**: H02 and H09 suggest conflicting mappings, but Qinglan is prioritized unless overridden by other conditions.

2. **Condition b (train arrival)**: 
   - If **true**, select **Hechuan Hotel** (confirmed in H10, H14). 
   - **Exception**: If **condition a** is also true, **a** takes precedence (H02). 

3. **Condition c (three consecutive nights)**: 
   - If **true**, select **Yunbo Hotel** (confirmed in H03). 
   - **Exception**: If **condition f (≥2 travelers)** is true, prioritize **f** (unresolved, H03). 

4. **Default (all a, b, c false)**: 
   - Select **Qinglan Hotel** (H08). 
   - **Exception**: If **condition f** is true, prioritize **f** (unresolved, H08). 

**Instance-Specific Guidance:**
- **Priority Order**: a → b → c → Default. 
- **Conflicts**: 
  - a → Qinglan (H05, H16) vs. Hechuan (H02, H09). 
  - b → Hechuan (H10, H14) vs. Songting (H06). 
  - c → Yunbo (H03) vs. Hechuan (H18). 
- **Unresolved Alternatives**: 
  - Mapping for **d** (arrival ≥22:00) and **f** (group size) requires further data. 
  - Default behavior for **f** is ambiguous (H08). 

**Final Note**: This skill prioritizes a → Qinglan, b → Hechuan, c → Yunbo, and default → Qinglan. Conflicts are noted but not resolved, as evidence is inconsistent across sources.
```