

### Skill: Hotel Selection Based on Travel Conditions

**Rule:**  
If the lead guest's **first meeting starts before 09:00** on the day after check-in (condition `a` is **true**), **Songting Hotel** is selected.  
Otherwise, if the **lead guest arrives by train** (condition `b` is **true**) and **arrives at or after 22:00** on the check-in date (condition `d` is **true**), **Qinglan Hotel** is selected.  
Otherwise, if the **stay is at least three consecutive nights** (condition `c` is **true**), **Hechuan Hotel** is selected.  
If none of the above apply, **Yunbo Hotel** is the default.

**Supporting Trajectory IDs:**  
- **H02, H04, H08, H20** confirm `a` → **Songting Hotel**.  
- **H02, H03, H18** support `b AND d` → **Qinglan Hotel** (though H03's correct answer conflicts).  
- **H01, H06, H13, H18** suggest `c` → **Hechuan Hotel** (with some ambiguity in H03).  

**Unresolved Alternatives:**  
- Cases like **H03** and **H06** show inconsistencies in the rule application, possibly due to overlapping conditions or missing interactions between `e` (first visit) and other factors. Further data is needed to refine the exact priority of conditions.