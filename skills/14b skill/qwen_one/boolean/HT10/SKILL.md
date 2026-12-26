

### Skill: Hotel Selection Based on Travel Conditions

**Rule:**  
- **Yunbo Hotel** is selected if the lead guest arrives by **train (high-speed or conventional)** and there are **at least two travelers (including the lead guest)**.  
- **Songting Hotel** is selected if the **first meeting is before 09:00** on the morning after check-in **and** it is the **lead guest's first visit**.  
- **Hechuan Hotel** is selected if the stay includes **at least three consecutive nights** and the **hotel arrival is at or after 22:00** on the check-in date.  
- **Qinglan Hotel** is the **default** when none of the above conditions apply.

**Supporting Trajectories:**  
- **Yunbo Hotel**: H09 (train + 2 travelers), H12 (train + 2 travelers), H18 (train + 2 travelers).  
- **Songting Hotel**: H02 (meeting before 09:00 + first visit), H20 (meeting before 09:00 + first visit).  
- **Hechuan Hotel**: H01 (3+ nights + arrival ≥ 22:00), H09 (train + 2 travelers, but incorrect submission).  
- **Qinglan Hotel**: H04 (default), H07 (default), H08 (default).  

**Unresolved Alternatives:**  
- In **H03** (train + first visit, but only 1 traveler), the correct answer should be **Yunbo Hotel** (if 2 travelers were present), but the submission was **Hechuan Hotel** (incorrect).  
- In **H01**, the selection of **Hechuan Hotel** may override **Songting Hotel** if **c and d** conditions are prioritized over **a and e**. This requires further validation.