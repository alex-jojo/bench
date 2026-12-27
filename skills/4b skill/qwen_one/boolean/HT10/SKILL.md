

**Skill:**  
If the lead guest arrives by train (b true), choose **Yunbo Hotel**. If the arrival is by flight (b false) and the hotel arrival is before 22:00 (d false), choose **Qinglan Hotel**. If the arrival is by flight (b false) and the hotel arrival is after 22:00 (d true), choose **Hechuan Hotel**.  

**Instance-Specific Guidance:**  
- **Train arrivals (b true)** consistently map to **Yunbo Hotel** (e.g., H09, H12, H18).  
- **Flight arrivals before 22:00 (d false)** map to **Qinglan Hotel** (e.g., H04, H07, H08, H11).  
- **Flight arrivals after 22:00 (d true)** map to **Hechuan Hotel** (e.g., H01, H20).  

**Unresolved Alternatives:**  
- For flight arrivals after 22:00, **Songting Hotel** is occasionally chosen (e.g., H20), suggesting exceptions may exist when combined with other factors (e.g., trip duration). However, the rule above prioritizes the most consistent patterns.