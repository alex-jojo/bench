---
name: hotel-selection-condition-evaluator
description: |
  A hierarchical framework for selecting contract hotels based on ordered condition evaluation.
---

# Hotel Selection Condition Evaluator  

## Purpose  
Evaluate six predefined conditions (a, c, d, e, b, f) in a fixed priority order to determine the appropriate contract hotel, with fallback to a default option if no conditions are met.  

## When to Use  
When selecting a contract hotel for a business trip itinerary, ensuring compliance with company policies and traveler-specific constraints.  

## Inputs / Expected Context  
- A business trip itinerary with details about check-in dates, arrival times, meeting schedules, travel modes, and group size.  
- Predefined conditions (a, c, d, e, b, f) with boolean evaluations based on the itinerary.  
- A list of four available hotels: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel.  

## Workflow  
1. **Evaluate Conditions in Order**:  
   - **a**: Check if the first meeting starts strictly before 09:00 on the morning after check-in.  
   - **c**: Check if the booking covers at least three consecutive nights.  
   - **d**: Check if the arrival time is at or after 22:00 on the check-in date.  
   - **e**: Check if this is the lead guest’s first visit to the destination.  
   - **b**: Check if the lead guest’s final intercity leg is a train.  
   - **f**: Check if at least two people are on the trip.  

2. **Select Hotel Based on First True Condition**:  
   - Use the condition-to-hotel mapping defined in the specific instance skill.  
   - If no conditions are met, apply the default hotel selection rule.  

3. **Output the Selected Hotel**:  
   - Return the hotel associated with the first true condition or the default.  

## Verification  
- Confirm that conditions are evaluated in the exact order: a > c > d > e > b > f.  
- Validate that the first true condition triggers the correct hotel as per the instance-specific mapping.  
- Ensure the default hotel is selected only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the specified order.  
- Hotel mappings are instance-specific and must not be conflated across different skills.  
- The default hotel is used only when no conditions are triggered.  

## Output  
- The selected contract hotel (Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel) based on the first true condition or the default rule.
