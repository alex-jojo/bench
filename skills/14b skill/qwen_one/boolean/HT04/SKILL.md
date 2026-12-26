

### Skill Induction

**Rule:**  
If the lead guest is visiting the city for the first time **and** arrives at or after **22:00** on the check-in date (i.e., **e AND d**), choose **Qinglan Hotel**.  
Otherwise, if the lead guest is traveling with at least one other person **and** the first meeting starts strictly before **09:00** (i.e., **f AND a**), choose **Hechuan Hotel**.  
Otherwise, if the stay is for **at least three consecutive nights** (i.e., **c**), choose **Songting Hotel**.  
Otherwise, choose **Yunbo Hotel**.

---

### Supporting Trajectory IDs  
- **Qinglan Hotel** (e AND d): H02  
- **Hechuan Hotel** (f AND a): H06, H07, H19  
- **Songting Hotel** (c): H03, H08, H20  
- **Yunbo Hotel** (default): H10, H11, H12, H14, H15, H17  

---

### Unresolved Alternatives  
- **H08 and H20** suggest that **e AND NOT d** might also trigger **Songting Hotel**, but this rule does not explicitly prioritize it over **c**.  
- **H13** (f true, a false, d false, c false) and **H18** (f true, d true, c false) both result in **Hechuan Hotel**, implying **f** alone might be a fallback condition.  

This rule captures the most consistent patterns in the data.