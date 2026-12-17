

```markdown
## Skill: Hotel Selection Based on Arrival Time and First Visit Status

**Guidance:**  
When the lead guest's first visit to the city (e) is true **and** the meeting starts strictly before 09:00 (a) **and** the arrival is before 22:00 (d is false), choose **Songting Hotel**.  
When the arrival is at or after 22:00 (d is true) **and** the meeting starts strictly before 09:00 (a) is true, choose **Hechuan Hotel**.  
When the trip includes at least two people (f is true) **and** the arrival is at or after 22:00 (d is true), choose **Hechuan Hotel**.  

**Unresolved Alternatives:**  
- Cases where arrival is after 22:00 (d true) but meeting starts at or after 09:00 (a false) may require further differentiation between Hechuan and Qinglan.  
- The role of train arrival (b) in selecting Hechuan Hotel remains ambiguous in some cases (e.g., H08).  
```