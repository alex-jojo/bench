

```markdown
## Decision Skill: Hotel Selection Based on Conditions

### **Priority Order of Conditions**  
Evaluate conditions in this order: **a → b → c → default**. The first true condition determines the hotel. If all are false, use the default.

---

### **Condition-to-Hotel Mapping**  
1. **If condition `a` (meeting before 09:00 on day after check-in) is true**:  
   - **Select: Qinglan Hotel**  
   - *Rationale*: Multiple sources (H05, H19) confirm this mapping. H04 and H07 rule out Hechuan for `a`-true cases.  

2. **If condition `b` (train arrival) is true**:  
   - **Select: Qinglan Hotel**  
   - *Rationale*: H09, H13, H18 consistently map `b` to Qinglan. H16 (Yunbo) and H17 (Songting) are exceptions but not general rules.  

3. **If condition `c` (three consecutive nights) is true**:  
   - **Select: Hechuan Hotel**  
   - *Rationale*: H20 directly links `c` to Hechuan. H15 rules out Yunbo for `c`-true cases.  

4. **If all conditions `a`, `b`, `c` are false**:  
   - **Default: Qinglan Hotel**  
   - *Rationale*: H12 and H14 suggest Qinglan as the fallback when `f` (two people) or `e` (first visit) are true, and no other conditions apply.  

---

### **Unresolved Alternatives**  
- **Condition `a`**: Conflicts exist (e.g., H04 claims Hechuan, but feedback invalidates it). Further data is needed to confirm if `a` maps to Qinglan exclusively.  
- **Condition `b`**: H16 (Yunbo) and H17 (Songting) suggest alternative mappings, but most sources (H09, H13, H18) support Qinglan.  
- **Condition `c`**: H15 rules out Yunbo, but no other hotel is definitively linked.  
- **Default**: H02 invalidates Hechuan, but no explicit default mapping exists beyond H12 and H14.  

---

### **Instance-Specific Guidance**  
- **Prioritize `a` and `b` over `c`** when both are true (e.g., H06, H16).  
- **Avoid Hechuan** when `a` is true (H04, H07).  
- **Use Qinglan as the default** unless other conditions override it.  
- **Test `e` and `f`** in future cases to refine mappings for first visits or group trips.  

```