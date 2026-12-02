# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to arrival time, transportation, meeting times, and group size.

## Possible Strategies
Evaluate the conditions in order: a (meeting time), b (transportation type), and c (stay duration). Use the first true condition to select the hotel. If none are true, use the default rule based on first visit status and group size.

## Retrieved Lessons
- **HT-ht06-h04**: Train arrival (condition b) triggers Yunbo Hotel.
- **HT-ht06-h05**: Meeting time (condition a) triggers Yunbo Hotel.
- **HT-ht06-h09**: Conflict between a and b conditions may require re-evaluation of priority rules.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - Meeting at 08:20 → **a is true**.
2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - Arrived by train → **b is true**.
3. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival at 23:10 → **d is true**.
4. **Evaluate conditions in order**:  
   - **a is true** (meeting at 08:20), but feedback indicates the answer was incorrect.  
   - **b is true** (train arrival), which maps to Yunbo Hotel per HT-ht06-h04.  
   - **d is true** (arrival after 22:00), which may override a if there's a conflict.

## Cautions
- Conditions must be evaluated in strict order.  
- Conflicting condition results require re-evaluation of priority rules.  
- Feedback overrides the skill; adjust based on environmental responses.  

Current observations and environment feedback always override this skill.