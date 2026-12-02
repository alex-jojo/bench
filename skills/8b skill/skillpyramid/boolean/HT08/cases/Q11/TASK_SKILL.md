# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the hotel based on the first true condition from the prioritized list (a → b → c). If all conditions are false, use the default hotel.

## Possible Strategies
1. **Check Condition a (Meeting before 09:00):**  
   - The first meeting starts at 08:20, which is strictly before 09:00.  
   - **Condition a is true**.  
   - Hotels aligned with early morning meetings are prioritized.  

2. **Verify Condition b (Train Arrival):**  
   - The lead guest arrives via intercity train from a neighboring city.  
   - **Condition b is true** (train arrival).  
   - However, since condition a is already true, it takes precedence.  

3. **Confirm Condition c (Three Consecutive Nights):**  
   - The trip spans 5 consecutive nights.  
   - **Condition c is true**.  
   - This would override condition a if a were false, but a is already true.  

## Retrieved Lessons
- **Condition a prioritization:** When condition a is true, hotels aligned with early morning meetings are selected.  
- **Exclusion of Hechuan Hotel:** Historical feedback indicates Hechuan Hotel is incorrect for condition a.  
- **Train arrival (condition b):** If condition a were false, train arrival would influence the selection.  

## Execution Checklist
1. **Check if condition a is true (meeting before 09:00):**  
   - Confirm the meeting time (08:20) is strictly before 09:00.  
   - **Action:** Validate the meeting time against the check-in date.  

2. **If condition a is true, select the hotel associated with condition a:**  
   - Exclude Hechuan Hotel (as per historical feedback).  
   - Choose from remaining options: **Songting Hotel**, **Yunbo Hotel**, or **Qinglan Hotel**.  

3. **If condition a is false, evaluate condition b (train arrival):**  
   - Confirm the lead guest's arrival method (train).  
   - Select a hotel based on train arrival logic (e.g., proximity to train station).  

4. **If conditions a and b are false, check condition c (three consecutive nights):**  
   - Confirm the stay duration (5 nights).  
   - Select a hotel based on consecutive night requirements.  

5. **If all conditions are false, use the default hotel (Hechuan Hotel):**  
   - Apply only if no other conditions are met.  

## Cautions
- **Condition order matters:** Always evaluate conditions in sequence (a → b → c).  
- **Avoid default assumptions:** Only use Hechuan Hotel if all conditions are false.  
- **Exclude Hechuan Hotel for condition a:** Historical feedback rules out Hechuan for early morning meetings.  
- **Train arrival (condition b):** If condition a is false, train arrival may influence the selection but does not override condition a.  

Current observations and environment feedback always override this skill.