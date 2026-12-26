# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to meeting times, transportation mode, and stay duration.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d) to determine the applicable hotel selection rule. The first true condition dictates the choice, with the default used if none apply.

## Retrieved Lessons
- **HT-ht04-h06**: When the first meeting starts before 09:00 on the day after check-in (condition a is true), the required hotel is **Hechuan Hotel**.
- **HT-ht04-h04**: When the lead guest arrives by train (condition b is true), the hotel is **Yunbo Hotel**.
- **HT-ht04-h15**: Condition order matters, with the first true condition taking precedence.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.  
   - **True** (meeting at 08:20).  
   - **Action**: Use condition a to select the hotel.  

2. **Check Condition b**: Arrived by train (true).  
   - **True** (train arrival).  
   - **Note**: Condition a takes precedence, so this is not used.  

3. **Check Condition c**: Booking covers at least three nights.  
   - **True** (5 nights).  
   - **Note**: Condition a is already true, so this is not used.  

4. **Check Condition d**: Arrival at or after 22:00.  
   - **True** (23:10 arrival).  
   - **Note**: Condition a is already true, so this is not used.  

5. **Check Condition e**: First visit to the city.  
   - **False** (visited before).  

6. **Check Condition f**: At least two people on the trip.  
   - **False** (traveling alone).  

## Cautions
- Ensure the first true condition is prioritized; avoid conflicts between conditions.  
- Verify all facts match the scenario.  
- If condition a is true, **Hechuan Hotel** is the correct choice based on the meeting timing.  
- If condition b is true but a is also true, condition a takes precedence.  
- The default (fourth option) is used only if all three conditions (a, b, c) are false.  

Current observations and environment feedback always override this skill.