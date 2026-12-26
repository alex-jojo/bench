---
name: hotel-selection-condition-framework
description: |
  A hierarchical framework for evaluating conditions to select contract hotels based on ordered priority.
---

# Hotel Selection Condition Framework

## Purpose  
Define a standardized process for evaluating six predefined conditions in a fixed priority order to determine the appropriate contract hotel, with fallback to a default option if no conditions are met.

## When to Use  
When implementing instance-specific hotel selection logic that adheres to a shared procedural schema for business trip itineraries.

## Inputs / Expected Context  
- A business trip itinerary with details about check-in dates, arrival times, meeting schedules, travel modes, and group size.  
- Predefined conditions (a, c, d, e, b, f) with boolean evaluations based on the itinerary.  
- A list of four available hotels: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel.  

## Workflow  
1. **Ordered Condition Evaluation**:  
   Evaluate conditions in this strict sequence:  
   - **a**: First meeting starts strictly before 09:00 on the morning after check-in.  
   - **c**: Booking covers at least three consecutive nights.  
   - **d**: Arrival at or after 22:00 on the check-in date.  
   - **e**: Lead guest's first visit to the destination.  
   - **b**: Final intercity leg is a train (high-speed or conventional).  
   - **f**: At least two people on the trip.  

2. **Hotel Selection**:  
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
- A standardized procedural schema for hotel selection that decomposes into instance-specific skills implementing condition-to-hotel mappings.
