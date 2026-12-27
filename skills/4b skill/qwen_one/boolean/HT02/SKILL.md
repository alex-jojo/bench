

### Skill: Hotel Selection Based on Meeting Time, First Visit, and Arrival Time

**Rule 1 (Meeting Before 09:00 & Not First Visit):**  
If the lead guest's first meeting starts **strictly before 09:00** on the day after check-in **and** the lead guest has **visited the city before**, choose **Qinglan Hotel**.

**Rule 2 (First Visit & Arrival After 22:00):**  
If the lead guest is visiting the city for the **first time** and arrives **at or after 22:00** on the check-in date, choose **Songting Hotel**.

**Rule 3 (First Visit & Meeting Before 09:00):**  
If the lead guest is visiting the city for the **first time** and the meeting starts **before 09:00**, choose **Hechuan Hotel**.

**Default (Other Cases):**  
If none of the above conditions apply, choose **Yunbo Hotel**.

---

### Example Application:

- **H01**: Meeting at 08:59 (before 09:00), not first visit → **Qinglan**.  
- **H09**: First visit, meeting at 08:30 → **Hechuan**.  
- **H13**: First visit, meeting at 08:30, arrival at 22:30 → **Songting**.  
- **H15**: First visit, meeting at 14:00 (after 09:00), arrival at 20:40 (before 22:00) → **Yunbo**.  
- **H20**: First visit, meeting at 08:30, two-night stay, arrival at 22:30 → **Songting**.  

This skill resolves ambiguities by prioritizing the first valid condition and aligns with the feedback patterns from the examples. Unresolved cases (e.g., mixed conditions) are handled by the default.