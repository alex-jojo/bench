

**Skill:**  
When the lead guest is visiting the city for the first time (e) and arrives by train (b), and the hotel arrival is at or after 22:00 (d), choose **Qinglan Hotel**. If the lead guest is visiting for the first time and arrives by flight (b is false), choose **Hechuan Hotel**. If the lead guest is visiting for the first time and arrives by train but before 22:00, choose **Songting Hotel**.  

**Instance-Specific Guidance:**  
- For train arrivals at or after 22:00 with first-time visits, **Qinglan Hotel** is correct.  
- For flight arrivals with first-time visits, **Hechuan Hotel** is correct.  
- For train arrivals before 22:00 with first-time visits, **Songting Hotel** is correct.  

**Unresolved Alternatives:**  
- Cases where the lead guest is not visiting for the first time (e is false) or the arrival mode is unclear (e.g., coach vs. train) may require further analysis.  
- If the stay is for fewer than three nights (c is false), the default hotel selection (Yunbo) might apply, but this is not explicitly confirmed in the examples.