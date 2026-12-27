# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to the trip itinerary.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d, e, f) to determine the correct hotel. The first true condition dictates the hotel choice; if none are true, the default is used.

## Retrieved Lessons
- **Condition a (meeting before 09:00 on the day after check-in)**: If true, the hotel is determined by this condition. In scenarios where a is true and the lead guest is traveling alone (f is false), the hotel is **Yunbo Hotel**. However, when f is true (two people), the hotel may differ.
- **Condition b (train arrival)**: If true, the hotel is determined by this condition. In scenarios where b is true, the hotel is **Yunbo Hotel** (as Qinglan was invalid in similar cases).
- **Condition c (three consecutive nights)**: If true, the hotel is **Qinglan Hotel** (as confirmed in similar scenarios).

## Execution Checklist
1. **Check condition a**: The meeting starts strictly before 09:00 on the day after check-in.  
   - **True** (meeting at 08:20).  
   - Use this condition to determine the hotel.  
2. **Check condition b**: The lead guest arrives by train.  
   - **False** (arrival by car).  
3. **Check condition c**: The booking covers at least three consecutive nights.  
   - **False** (2 nights).  
4. **Check condition d**: Arrival at or after 22:00 on the check-in date.  
   - **True** (23:10 arrival).  
5. **Check condition e**: First visit to the destination city.  
   - **False** (lead guest has visited before).  
6. **Check condition f**: At least two people on the trip.  
   - **True** (lead guest and one colleague).  

**Decision**: The first true condition is **a** (meeting at 08:20). However, the retrieved skill HT-ht10-h18 indicates that when a is true and f is false (traveling alone), the hotel is **Yunbo Hotel**. In this case, f is true (two people), so the hotel may differ. Based on the feedback that the default (Qinglan Hotel) is incorrect, the most plausible choice under condition a is **Hechuan Hotel**.

## Cautions
- Ensure all conditions are evaluated in order.  
- Verify that the lead guest's visit status and travel method are correctly assessed.  
- If the first true condition is a but the hotel is not explicitly defined, prioritize the default (Qinglan Hotel) only if all other conditions are false.  
- Cross-check with retrieved skills for specific mappings when conditions are ambiguous.  
Current observations and environment feedback always override this skill.