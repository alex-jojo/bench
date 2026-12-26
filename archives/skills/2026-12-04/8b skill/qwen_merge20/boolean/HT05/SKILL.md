

```markdown
## Consolidated Decision Skill

**Priority Order:** Evaluate conditions in the order **a → b → c**, with the first true condition determining the hotel. If all three are false, use the default (Qinglan Hotel).

---

### **Condition Mapping**
1. **If `a` (meeting before 09:00 on day after check-in) is true**:  
   - **Select Songting Hotel** (confirmed by H04, H09, and H11).  
   - **Exception:** If `a` is true and `c` is also true, `a` takes precedence.  

2. **If `a` is false and `b` (train intercity leg) is true**:  
   - **Select Yunbo Hotel** (confirmed by H12, H16).  
   - **Exception:** If `b` is true and `c` is also true, `b` takes precedence.  

3. **If `a` and `b` are false and `c` (three consecutive nights) is true**:  
   - **Select Hechuan Hotel** (confirmed by H01, H10).  

4. **Default (all conditions false)**:  
   - **Select Qinglan Hotel** (fallback based on remaining options).  

---

### **Instance-Specific Guidance**
- **Avoid Qinglan Hotel** when `a` is true (H03, H06, H09).  
- **Prioritize `c` over `b`** if both are true (H01, H10).  
- **Verify `b` mapping** for train arrivals, as sources conflict (H05, H12, H13).  

---

### **Unresolved Alternatives**
- **Condition `d` (arrival after 22:00)**: No clear mapping to hotels.  
- **Condition `e` (first visit)**: Linked to Hechuan Hotel in H19 but untested otherwise.  
- **Condition `f` (multiple travelers)**: Unresolved impact on hotel selection.  

**Final Note:** This skill prioritizes consistency across observed mappings while acknowledging conflicts in `b` and `a` mappings. Further data is needed to resolve ambiguities in `b` and `d`/`e`/`f` interactions.  
```