# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's travel method, arrival time, and first visit status.

## Possible Strategies
Evaluate conditions in order: a (meeting before 09:00), b (train arrival), c (three consecutive nights), and default. Prioritize the first true condition. If the lead guest arrives by train (b = true), use condition b. If arrival time is before 22:00 (d = false), prioritize condition d. If first visit (e = true), use condition e. Otherwise, default to the hotel that meets all constraints.

## Retrieved Lessons
- HT-ht06-h13: Train arrival (b = true) triggers condition b, and the correct hotel is Yunbo Hotel.
- HT-ht06-h08: Arrival time before 22:00 (d = false) affects condition d, but condition b takes precedence.
- HT-ht06-h04: First visit (e = true) is a valid condition but is overridden by condition b in this scenario.

## Execution Checklist
1. **Check if the lead guest arrives by train (b = true):**  
   - The lead guest arrives by intercity train (b = true).  
   - This triggers condition **b**, which requires selecting the hotel based on the train's arrival.  

2. **Verify arrival time against 22:00 (d = false):**  
   - The lead guest arrives at 21:15 on the check-in date (before 22:00).  
   - Condition **d** is false, but since **b** is already true, this is not the first true condition.  

3. **Confirm if it's the first visit (e = true):**  
   - The lead guest is visiting the city for the first time (e = true).  
   - This is a valid condition but is overridden by condition **b**.  

4. **Use default if all conditions fail:**  
   - All conditions are evaluated, but **b** is the first true condition.  

## Cautions
- Ensure conditions are evaluated in order. If multiple conditions are true, prioritize the first one.  
- Always verify arrival time and first visit status for accuracy.  
- If the lead guest arrives by train (b = true), the hotel is **Yunbo Hotel** as per the retrieved skill.  
- Current observations and environment feedback always override this skill.