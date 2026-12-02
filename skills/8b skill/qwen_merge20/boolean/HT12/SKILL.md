

```markdown
## Consolidated Decision Procedure

**Priority Order:** Evaluate conditions in the order **a → b → c → d → e → f**. The first true condition determines the hotel. If all are false, use the default (**Qinglan Hotel**).

### Condition Mapping
1. **Condition a (meeting before 09:00)**:  
   - **Songting Hotel** (confirmed in H01, H06, H11, H20).  
   - **Exception**: If **a** and **d** (arrival after 22:00) are both true, **Songting Hotel** is invalid (H07, H17).  
   - **Unresolved**: Conflicting feedback in H02 (a true, label incorrect) and H18 (a true, label invalid) suggests potential exceptions, but **Songting Hotel** remains the default for **a** unless overridden by other conditions.

2. **Condition b (train intercity leg)**:  
   - **Yunbo Hotel** (H13) or **Songting Hotel** (H03, H15).  
   - **Priority**: If **a** is false, **b** maps to **Yunbo Hotel** (H13).  
   - **Unresolved**: Conflicts between H03/H15 (Songting) and H13 (Yunbo) require further validation.

3. **Condition c (three consecutive nights)**:  
   - **Songting Hotel** (H19).  
   - **Unresolved**: No direct mapping for **c** in other sources, but **Songting Hotel** is a consistent default when **c** is true.

4. **Condition d (arrival after 22:00)**:  
   - **Hechuan Hotel** (H05, H14).  
   - **Exception**: If **a** is true, **Hechuan Hotel** is invalid (H07, H17).  
   - **Unresolved**: Conflicts with **a** and **e** (first visit) in H14.

5. **Condition e (first visit)**:  
   - **Yunbo Hotel** (H06).  
   - **Unresolved**: No additional evidence to confirm this mapping.

6. **Condition f (≥2 people)**:  
   - No direct mapping. If all prior conditions fail, **Qinglan Hotel** (default) is selected.  
   - **Unresolved**: H05 and H18 suggest **Qinglan Hotel** as the default when **f** is false.

### Default: Qinglan Hotel  
Used when **a, b, c, d, e, f** are all false (H05, H18).

### Resolved Conflicts
- **a → Songting Hotel** is the primary rule, with exceptions for **a + d** (H07, H17).  
- **b → Yunbo Hotel** (H13) overrides **Songting Hotel** in cases where **a** is false.  
- **c → Songting Hotel** (H19) provides an alternative path.  
- **d → Hechuan Hotel** (H05, H14) is valid unless **a** is true.  
- **e → Yunbo Hotel** (H06) is a secondary rule.  

### Unresolved Alternatives
- **b** may map to **Songting Hotel** (H03, H15) in some scenarios, but **Yunbo Hotel** is preferred based on H13.  
- **a** may not always map to **Songting Hotel** (H02, H18), but this is unconfirmed.  
- **d** could map to **Qinglan Hotel** (H14) if **e** is true, but this requires further validation.  

### Instance-Specific Guidance
- Prioritize **a** first. If **a** is true, select **Songting Hotel** unless **d** is also true.  
- If **a** is false, evaluate **b** (map to **Yunbo Hotel**) before **c** (map to **Songting Hotel**).  
- If **a, b, c** are false, check **d** (map to **Hechuan Hotel**) or **e** (map to **Yunbo Hotel**).  
- Default to **Qinglan Hotel** if all conditions fail.  
```