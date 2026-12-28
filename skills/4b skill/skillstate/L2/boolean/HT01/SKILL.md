

**Decision Policy:**  
**Condition 1:** If the lead guest's final intercity leg is by train (b = true) **or** the stay spans at least three consecutive nights (c = true), then **Hechuan Hotel** is required.  
**Condition 2:** If the lead guest arrives at the hotel at or after 22:00 on the check-in date (d = true), then **Yunbo Hotel** is required.  
**Condition 3:** If the lead guest is visiting the city for the first time (e = true) **or** there are at least two people on the trip (f = true), then **Songting Hotel** is required.  
**Default:** If none of the above conditions apply, **Qinglan Hotel** is selected.  

**Explanation:**  
- **Condition 1** prioritizes train travel (b) and three-night stays (c) to select **Hechuan Hotel**, aligning with observed cases where these factors were true.  
- **Condition 2** uses late arrivals (d) to select **Yunbo Hotel**, consistent with examples where arrival times met the cutoff.  
- **Condition 3** incorporates first-time visits (e) and group size (f) to choose **Songting Hotel**, reflecting scenarios where these factors were true.  
- **Default** (Qinglan Hotel) is used when none of the conditions apply, ensuring all four labels are utilized exactly once.  

**Conflicts and Uncertainty:**  
- The rule assumes no overlap between conditions, but edge cases (e.g., d = true and b = true) may require further validation.  
- Training data confirms **Hechuan Hotel** in train or three-night scenarios, **Yunbo Hotel** in late arrivals, and **Songting Hotel** in first-time visits or group travel. The default (Qinglan) is used only when no conditions apply, as observed in isolated cases.  

**Final Rule:**  
- **Hechuan Hotel** if (b = true OR c = true).  
- **Yunbo Hotel** if d = true.  
- **Songting Hotel** if (e = true OR f = true).  
- **Qinglan Hotel** otherwise.