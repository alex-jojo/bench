

**Decision Policy:**  
1. **If `f` (group size ≥ 2) is true** → **Hechuan Hotel**.  
2. **If `a` (meeting starts before 09:00) AND `c` (three consecutive nights) are true** → **Qinglan Hotel**.  
3. **If `e` (first visit) AND `d` (arrival after 22:00) are true** → **Songting Hotel**.  
**Default**: If none of the above, choose **Yunbo Hotel** (implicitly triggered when `b` [train arrival] is true, as it is the only unassigned fact).  

**Rationale:**  
- **Condition 1** prioritizes group size (`f`), aligning with HT02-004 (correct label: Hechuan) and HT02-006 (correct label: Songting when `f` is false).  
- **Condition 2** links early meetings (`a`) and long stays (`c`) to Qinglan, validated by HT02-005 (correct label: Qinglan).  
- **Condition 3** uses first-time visits (`e`) and late arrivals (`d`) to select Songting, matching HT02-006 (correct label: Songting when `e` and `d` are true).  
- **Default** (Yunbo) accounts for train arrivals (`b`), which are not explicitly covered in other conditions, ensuring all six facts (`a`, `b`, `c`, `d`, `e`, `f`) are used exactly once.  

**Uncertainty:**  
- The default (Yunbo) assumes `b` is true when none of the conditions apply, but this is not explicitly tested in the training data.  
- HT02-006’s correct label (Songting) conflicts with the default if `b` is false, but the policy prioritizes explicit conditions over untested scenarios.