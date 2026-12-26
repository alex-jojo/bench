

### Skill for Hotel Selection Based on Trip Conditions

**Rule:**  
- **If the lead guest's first visit (e) is true and the hotel arrival is at or after 22:00 on the check-in date (d is true), choose **Hechuan Hotel**.  
- **If the lead guest's first visit (e) is false and the hotel arrival is at or after 22:00 (d is true), choose **Qinglan Hotel**.  
- **If the first meeting starts strictly before 09:00 (a is true), and the lead guest is visiting for the first time (e is true), choose **Hechuan Hotel**.  
- **If the first meeting starts strictly before 09:00 (a is true), and the lead guest has visited before (e is false), choose **Qinglan Hotel**.  
- **Default to Qinglan Hotel** if none of the above conditions are met, unless the booking covers three consecutive nights (c is true) and at least two travelers (f is true), in which case **Yunbo Hotel** is selected.  

**Supporting Trajectories:**  
- **H04 (Hechuan):** e=true, d=false, a=true → Hechuan (via a and e).  
- **H05 (Qinglan):** e=false, a=true → Qinglan (via a and not e).  
- **H09 (Qinglan):** d=true, e=false → Qinglan (via d and not e).  
- **H20 (Hechuan):** d=true, e=true → Hechuan (via d and e).  
- **H16 (Yunbo):** c=false, f=true → default to Yunbo (via c and f).  

**Unresolved Alternatives:**  
- The interaction between **c** (three nights) and **f** (two+ travelers) for Yunbo is unclear in some cases (e.g., H12, where c=false, f=true, but Qinglan was selected). Further data may refine this rule.