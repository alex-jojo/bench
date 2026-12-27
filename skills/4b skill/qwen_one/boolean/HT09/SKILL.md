

**Skill:**  
If the meeting starts before 09:00 (a is true), choose **Yunbo Hotel**. If the lead guest arrives by train (b is true), choose **Qinglan Hotel**. If the hotel arrival is at or after 22:00 (d is true), choose **Songlan Hotel**. Otherwise, choose **Hechuan Hotel**.  

**Instance-Specific Guidance:**  
- **Train arrival (b true)**: Prioritize **Qinglan Hotel** unless overridden by other conditions.  
- **Early meeting (a true)**: Always select **Yunbo Hotel**.  
- **Late arrival (d true)**: Select **Songlan Hotel**.  
- **Default (no conditions met)**: Use **Hechuan Hotel**.  

**Unresolved Alternatives:**  
- Cases where both **b** and **d** are true (e.g., train arrival + late arrival) may require re-evaluation of condition priority.  
- Conflicts in H12 (train arrival → Qinglan vs. Yunbo submission) suggest possible exceptions or additional rules not fully captured in the current logic.  

**Example:**  
In H01 (train arrival, late arrival), **Qinglan Hotel** is correct. In H07 (early meeting), **Yunbo Hotel** is correct. In H02 (late arrival), **Songlan Hotel** is correct.