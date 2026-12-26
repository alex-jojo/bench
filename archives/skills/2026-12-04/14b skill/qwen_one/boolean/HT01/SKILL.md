

### Skill for Future Cases

**Rule:**  
If the lead guest arrives by **train** (high-speed or conventional) **and** arrives at the hotel **at or after 22:00** on the check-in date, choose **Qinglan Hotel**.  
Otherwise, if the booking covers **at least three consecutive nights**, choose **Hechuan Hotel**.  
Otherwise, if the lead guest is visiting the city for the **first time**, choose **Yunbo Hotel**.  
Default to **Songting Hotel** if none of the above apply.

**Supporting Trajectory IDs:**  
- **H09, H13, H18:** Train arrival + post-22:00 arrival → Qinglan Hotel  
- **H04, H20:** 3+ consecutive nights → Hechuan Hotel  
- **H15, H19:** First visit → Yunbo Hotel (though feedback is inconsistent, this aligns with some patterns)  

**Unresolved Alternatives:**  
- Cases where **a** (early meeting) or **f** (party size) might influence the choice are not fully clarified by the data.  
- Conflicts exist (e.g., H05: 3 nights + train + first visit, but answer was Qinglan, not Hechuan). Further data may refine the rule.