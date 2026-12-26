

### Skill Induction: Hotel Selection Based on Travel Conditions

**Reusable Skill:**  
When selecting a hotel for a business trip, prioritize the following conditions in order:

1. **If the lead guest's arrival is by train (high-speed or conventional) AND the stay is for at least three consecutive nights, choose **Hechuan Hotel**.**  
   - *Supporting Trajectories:* H08, H11, H13, H16 (incorrect submission), H19.  
   - *Example:* H08 (conventional train, 3 nights) → Hechuan.  

2. **If the first meeting starts strictly before 09:00 on the morning after check-in AND it is the lead guest's first visit to the city, choose **Songting Hotel**.**  
   - *Supporting Trajectories:* H02, H14, H15 (incorrect submission).  
   - *Example:* H02 (meeting at 08:30, first visit) → Songting.  

3. **If the hotel arrival is at or after 22:00 on the check-in date AND the stay is for at least three consecutive nights, choose **Hechuan Hotel**.**  
   - *Supporting Trajectories:* H10, H11, H13.  
   - *Example:* H10 (arrival at 23:00, 3 nights) → Hechuan.  

4. **Default to **Qinglan Hotel** if none of the above conditions are met.**  
   - *Example:* H09 (first visit, arrival at 21:59, 3 nights) → Qinglan (correct).  

**Unresolved Alternatives:**  
- The rule for **Songting Hotel** may also depend on the number of travelers (e.g., H06, H14).  
- The interplay between **arrival time (d)** and **intercity transport (b)** remains ambiguous in some cases (e.g., H19).  

**Instance-Specific Guidance:**  
- Prioritize **train arrivals (b)** and **3-night stays (c)** for **Hechuan Hotel**.  
- Use **early meetings (a)** and **first visits (e)** to select **Songting Hotel**.  
- Verify **arrival time (d)** and **night count (c)** for consistency with **Hechuan Hotel**.  
- Default to **Qinglan Hotel** when no clear condition applies.