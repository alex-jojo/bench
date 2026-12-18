

```markdown
## Consolidated Skill for Hotel Selection

### **Priority Order of Conditions**
1. **Condition a** (meeting starts strictly before 09:00 on the day after check-in)  
   - **Mapped Hotel**: *Qinglan Hotel* (supported by H02, H20).  
   - **Conflict**: H05 and H08 suggest *Yunbo* or *Songting* for `a`, but H02/H20 are more explicit.  
   - **Exception**: H08 and H12 rule out *Songting* for `a`.  

2. **Condition b** (train arrival)  
   - **Mapped Hotel**: *Yunbo Hotel* (H11, H13).  
   - **Conflict**: H10, H17, and H18 suggest *Qinglan* or *unknown*.  
   - **Exception**: H18 rules out *Yunbo* for `b`.  

3. **Condition c** (three consecutive nights)  
   - **Mapped Hotel**: *Hechuan Hotel* (H07, H14).  
   - **Conflict**: No direct mapping in other sources.  

4. **Default** (conditions a, b, c false)  
   - **Mapped Hotel**: *Songting Hotel* (H06, H19).  
   - **Conflict**: H06’s incorrect submission suggests ambiguity.  

### **Instance-Specific Guidance**
- **Condition a** takes precedence. If true, select *Qinglan Hotel* unless conflicting feedback (e.g., H08) invalidates it.  
- **Condition b** maps to *Yunbo Hotel* when train arrival is true and other conditions are false (H11, H13), but verify against H18’s exclusion.  
- **Condition c** maps to *Hechuan Hotel* when three nights are confirmed (H07, H14).  
- **Default** (arrival after 22:00) defaults to *Songting Hotel*, but H06’s feedback may require re-evaluation.  

### **Unresolved Alternatives**
- **Condition a**: Conflicting mappings between *Qinglan*, *Yunbo*, and *Songting*.  
- **Condition b**: Unclear if *Yunbo* or *Qinglan* is correct.  
- **Default**: No explicit hotel mapping; *Songting* is tentative.  
- **Condition c**: Confirmed for *Hechuan* but untested for other hotels.  

### **Final Decision Logic**
1. Evaluate conditions in order: **a → b → c**.  
2. If **a** is true, select *Qinglan Hotel* (H02, H20).  
3. If **b** is true, select *Yunbo Hotel* (H11, H13) unless H18 applies.  
4. If **c** is true, select *Hechuan Hotel* (H07, H14).  
5. If all false, use *Songting Hotel* (default) unless feedback contradicts (e.g., H06).  
6. **Note**: Conflicts in mappings (e.g., `a` vs. `b`) require further data to resolve.
```