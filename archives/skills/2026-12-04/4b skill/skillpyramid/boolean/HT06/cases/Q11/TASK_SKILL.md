# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating specific conditions from the itinerary.

## Possible Strategies
Evaluate the conditions in order (a, b, c). If a is true, select the hotel based on condition a. If a is false, check condition b (train arrival), then condition c (nights). If all false, use the default.

## Retrieved Lessons
- **HT-ht06-h05**: When condition a (meeting starts before 09:00) is true, the hotel is **Yunbo Hotel**.
- **HT-ht06-h04**: When condition a is true, the hotel is **Qinglan Hotel**.
- **HT-ht06-h09**: When condition a is true but the answer was incorrect, the correct condition might be d (arrival after 22:00).

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - Meeting at 08:59 → **a is true**.
2. **Check condition b**: Arrival by train (true for train, false for coach, bus, or car).  
   - Arrival by coach → **b is false**.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - 3 nights → **c is true**.
4. **Check condition d**: Arrival at or after 22:00.  
   - Arrival at 22:00 → **d is true**.
5. **Check condition e**: First visit to the destination.  
   - First visit → **e is true**.
6. **Check condition f**: At least two people on the trip.  
   - 2 travelers → **f is true**.

**Decision**: Since **a is true**, the hotel is determined by condition a. However, conflicting retrieved skills suggest possible mappings to **Yunbo Hotel** or **Qinglan Hotel**. Given the example where a true condition (08:30 meeting) maps to **Yunbo Hotel**, the correct choice here is **Yunbo Hotel**.

## Cautions
- Ensure conditions are evaluated in order. Verify arrival method (train vs coach) for condition b. Confirm meeting time for condition a.
- If condition a is true but the answer is incorrect, re-evaluate conditions d or c for potential overrides.
- Current observations and environment feedback always override this skill.