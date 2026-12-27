

**Skill:**  
When the lead guest is visiting the city for the first time (e is true) and either the meeting starts before 09:00 (a is true) or the hotel arrival is at or after 22:00 (d is true), the **Hechuan Hotel** is chosen. If the lead guest is visiting for the first time, the arrival is after 22:00, and the intercity transport is a train (b is true), then **Yunbo Hotel** is selected.  

**Instance-Specific Guidance:**  
- For first-time visits with a meeting before 09:00 or arrival after 22:00, prioritize **Hechuan Hotel**.  
- If the first-time visit includes a train arrival after 22:00, **Yunbo Hotel** is preferred.  
- Unresolved cases involve complex interactions between e, d, and b, requiring further data.  

**Markdown Skill:**  
```markdown  
If (e is true and (a is true or d is true)) then "Hechuan Hotel".  
If (e is true and b is true and d is true) then "Yunbo Hotel".  
```