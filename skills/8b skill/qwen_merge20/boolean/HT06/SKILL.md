

```markdown
## Skill: Hotel Selection Decision Procedure

### Priority Order of Conditions
1. **Condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - **Mapping**: If true, select **Qinglan Hotel** (confirmed in H02, H20).  
   - **Exception**: H03 and H08 indicate Songting/Hechuan may be valid in specific contexts, but Qinglan is the most consistent default for `a`.

2. **Condition b**: Lead guest arrives via train (high-speed or conventional).  
   - **Mapping**: If true, select **Qinglan Hotel** (H10, H15, H17).  
   - **Exception**: H11 and H13 suggest Yunbo Hotel for train arrivals, but Qinglan is prioritized when `a` is false and `b` is true.

3. **Condition c**: Booking covers at least three consecutive nights.  
   - **Mapping**: If true, select **Hechuan Hotel** (H14).  
   - **Exception**: No conflicting data; this mapping is consistent.

4. **Default (a, b, c all false)**:  
   - **Mapping**: Select **Songting Hotel** (implicitly inferred as the remaining untested option).  
   - **Note**: H06 rules out Yunbo for this scenario, leaving Songting as the default.

### Instance-Specific Guidance
- **Condition a** takes precedence over `b` and `c` when true.  
- **Condition b** maps to Qinglan Hotel in most cases, but Yunbo is possible if `a` is false and `b` is true.  
- **Condition c** reliably maps to Hechuan Hotel.  
- The **default** (when `a`, `b`, `c` are false) is **Songting Hotel**.  

### Unresolved Alternatives
- **Condition b** may map to Yunbo in specific contexts (e.g., H11, H13), but Qinglan is the safer default.  
- **Condition a**’s mapping to Qinglan is inconsistent (e.g., H03, H08), but Qinglan is the most frequently validated choice.  
- **Condition d** (arrival after 22:00) and others are not explicitly tied to hotels in the provided data.  

### Final Decision Procedure
1. Evaluate **condition a** first. If true, select **Qinglan Hotel**.  
2. If `a` is false, evaluate **condition b**. If true, select **Qinglan Hotel**.  
3. If `b` is false, evaluate **condition c**. If true, select **Hechuan Hotel**.  
4. If all conditions are false, select **Songting Hotel**.  

This procedure prioritizes consistency with the most frequently validated mappings while accounting for exceptions noted in the sources.
```