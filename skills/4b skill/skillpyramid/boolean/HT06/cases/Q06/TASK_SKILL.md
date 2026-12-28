# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, meeting schedules, and group size.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and apply the first true condition. If none are true, use the default. Conditions assess meeting time, intercity transport type, and booking duration.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: If true, the hotel is determined by this condition. In scenarios where a is true, the hotel is **Hechuan Hotel** (as per HT-ht06-h08 and HT-ht06-h16).
- **Condition d (arrival after 22:00)**: If true, this condition takes precedence over a if a is also true. In this case, the hotel is **Hechuan Hotel**.
- **Condition f (group size)**: If a, b, c are false, the default is used. In this scenario, f is true (two people), but a is true, so f is not considered.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - **True** (08:20 is before 09:00).  
   - Apply condition a.  
2. **Check condition d**: Arrival at 23:10 (after 22:00 cutoff).  
   - **True**.  
   - Since a is true, condition a takes precedence.  
3. **Check condition f**: At least two people.  
   - **True**, but not applicable as a is true.  

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify arrival time against 22:00 cutoff for condition d.  
- Confirm group size for condition f if a, b, c are false.  

Current observations and environment feedback always override this skill.