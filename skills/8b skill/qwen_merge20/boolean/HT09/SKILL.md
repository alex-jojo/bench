

```markdown
## Decision Procedure

1. **Check Condition `a` (Meeting starts strictly before 09:00 on the day after check-in):**
   - If **true**, select **Yunbo Hotel** (confirmed in H17 where `a` was true and the correct label was "Yunbo Hotel").  
   - *Note:* Conflicting feedback in H02 and H06 suggests ambiguity, but H17's validation prioritizes "Yunbo Hotel" for `a`.

2. **If `a` is false, check Condition `b` (Train intercity leg):**
   - If **true**, select **Qinglan Hotel** (confirmed in H01 where `b` was true and the correct label was "Qinglan Hotel").  
   - *Note:* H09 rules out "Yunbo Hotel" for `b`, but "Qinglan Hotel" remains valid based on H01.

3. **If `b` is false, check Condition `c` (Three consecutive nights):**
   - If **true**, select **Hechuan Hotel** (confirmed in H18 where `c` was true and the correct label was "Hechuan Hotel").  
   - *Note:* H19's conflicting mapping to "Yunbo Hotel" is unresolved, but H18's validation prioritizes "Hechuan Hotel".

4. **If all three conditions (`a`, `b`, `c`) are false, evaluate the default:**
   - **Check Condition `d` (Arrival after 22:00 on check-in date):**
     - If **true**, select **Hechuan Hotel** (confirmed in H20 where `d` was true and the correct label was "Hechuan Hotel").  
   - **If `d` is false, check Condition `e` (First visit):**
     - If **true**, select **Yunbo Hotel** (confirmed in H12 where `e` was true and the correct label was "Yunbo Hotel").  
   - **If `e` is false, check Condition `f` (Group size ≥2):**
     - If **true**, select **Songting Hotel** (confirmed in H05 where `d` and `f` were true and the correct label was "Songting Hotel").  
   - **If none of the above apply**, default to **Qinglan Hotel** (as the only unassigned hotel in conflicting scenarios).

## Instance-Specific Guidance
- **Prioritize `a` > `b` > `c`** in condition evaluation order.  
- **Avoid "Songting Hotel"** for `a` (per H06, H10, H13, H14, H15, H16).  
- **Avoid "Yunbo Hotel"** for `b` (per H09) and for `a` in conflicting cases.  
- **Use "Hechuan Hotel"** for `c` and `d` (confirmed in H18 and H20).  
- **Use "Qinglan Hotel"** for `b` (confirmed in H01).  
- **Unresolved Alternatives:**  
  - If `d` and `e` are both true, prioritize `d` (per H04).  
  - If `c` and `f` are true, "Hechuan Hotel" (from `c`) overrides "Songting Hotel" (from `f`).  
  - Further data is needed to resolve conflicts between `c` (H18 vs. H19) and `e` (H12 vs. H15).  
```