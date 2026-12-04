# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions to select the correct contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on company policy.

## Possible Strategies
Evaluate conditions in strict order (a → b → c → d → e → f), using the first true condition to select the hotel. If all conditions are false, apply the default.

## Retrieved Lessons
- hotel-selection-condition-evaluation-schema: Provides the procedural schema for evaluating conditions in sequence.
- hotel-selection-ordered-condition-evaluation: Defines the abstract pattern for sequential condition evaluation.
- hotel-selection-condition-order: Emphasizes the importance of evaluating conditions in strict order.
- HT-ht03-h02: If b (train) and d (arrival after 22:00) are true, select Yunbo Hotel.
- HT-ht03-h06: When a (early meeting) is true, prioritize the hotel associated with a.
- HT-ht03-h03: When e (first visit) and d (arrival after 22:00) are true, prioritize the hotel associated with these conditions.

## Execution Checklist
1. **Evaluate Condition a**: Check if the first meeting after check-in starts strictly before 09:00.  
   - In this case, the meeting starts at 08:45 (true). Select the hotel associated with condition a.  
   - If a is false, proceed to condition b.

2. **Evaluate Condition b**: Check if the lead guest’s final intercity leg is a train (high-speed or conventional).  
   - The lead guest traveled by flight (false). Proceed to condition c.

3. **Evaluate Condition c**: Check if the booking includes at least three consecutive nights.  
   - The stay is one night (false). Proceed to condition d.

4. **Evaluate Condition d**: Check if arrival is at or after 22:00 on the check-in date.  
   - Arrival is at 00:20 the next day (true). If d were the first true condition, select the associated hotel.  
   - Since a was true earlier, d is not evaluated.

5. **Evaluate Condition e**: Check if this is the lead guest’s first visit to the city.  
   - The lead guest has visited before (false). Proceed to condition f.

6. **Evaluate Condition f**: Check if at least two people are on the trip.  
   - Only the lead guest is traveling (false). Apply the default hotel.

7. **Default Hotel**: If all conditions are false, select the default hotel (Qinglan Hotel in this case).

## Cautions
- Ensure conditions are evaluated in the strict order a → b → c → d → e → f.
- Verify that each of the six facts (a-f) is used exactly once across the three conditions.
- Confirm that the mapping between conditions and hotels aligns with company policy (e.g., HT-ht03-h02 links b AND d to Yunbo Hotel).

Current observations and environment feedback always override this skill.