# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's travel conditions and company policy criteria.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, select the corresponding hotel. If none are true, use the default. Conditions are prioritized as follows: a (meeting time), b (transport type), c (stay duration).

## Retrieved Lessons
- **Condition a (meeting time):** If the lead guest's first meeting starts before 09:00 on the morning after check-in, select Qinglan Hotel (HT-ht12-h04).
- **Condition b (transport type):** If the lead guest arrives by train, select Songting Hotel (HT-ht12-h15).
- **Condition c (stay duration):** If the booking covers at least three consecutive nights, select Hechuan Hotel (HT-ht12-h19).
- **Default:** If no conditions are met, select the default hotel (Qinglan Hotel).

## Execution Checklist
1. **Check condition a:**  
   - If the lead guest's first meeting starts before 09:00 on the morning after check-in (e.g., 08:30), select **Qinglan Hotel**.  
   - Example: Meeting at 08:30 → condition a is true → select Qinglan Hotel.  

2. **Check condition b:**  
   - If the lead guest arrives by train (e.g., high-speed train), select **Songting Hotel**.  
   - Example: Arrival by train → condition b is true → select Songting Hotel.  

3. **Check condition c:**  
   - If the booking covers at least three consecutive nights, select **Hechuan Hotel**.  
   - Example: One-night stay → condition c is false → skip to default.  

4. **Default:**  
   - If none of the conditions are true, select the default hotel (**Qinglan Hotel**).  

## Cautions
- **Condition order matters:** Always evaluate conditions in the order a → b → c.  
- **First true condition takes priority:** The first true condition determines the hotel.  
- **Early arrival (before 22:00):** If the lead guest arrives before 22:00, condition d is false.  
- **Group size (f):** At least two people are on the trip (true in this case).  
- **First visit (e):** The lead guest is visiting the city for the first time (true in this case).  

Current observations and environment feedback always override this skill.