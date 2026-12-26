# Hotel Selection with Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the first true condition from a predefined order of criteria related to travel policies.

## Possible Strategies
Evaluate conditions a-f in sequence and select the hotel based on the first true condition or default policy when all conditions are false. The conditions are checked in the order: a (meeting before 09:00), b (train arrival), c (three consecutive nights), d (arrival after 22:00), e (first visit), and f (multiple travelers).

## Retrieved Lessons
- **HT-ht06-h14**: If condition `c` (three consecutive nights) is the first true condition, select **Hechuan Hotel**.
- **HT-ht06-h20**: If condition `a` (meeting before 09:00) or `d` (arrival after 22:00) is the first true condition, select **Qinglan Hotel**.
- **condition-evaluation**: Conditions must be evaluated in strict order (a → b → c → d → e → f). The first true condition overrides all subsequent conditions.
- **hotel-selection-train-arrival**: If condition `b` (train arrival) is true and first, select a hotel not associated with "Yunbo Hotel".
- **HT-ht06-h11**: If condition `b` is the first true condition, select **Yunbo Hotel**.

## Execution Checklist
1. **Check condition `a`**: Is the meeting strictly before 09:00 on the day after check-in?  
   - **False** (meeting starts at 09:00).
2. **Check condition `b`**: Is the lead guest's intercity leg a train?  
   - **False** (arrived by intercity coach).
3. **Check condition `c`**: Does the booking cover at least three consecutive nights?  
   - **True** (booking is for 3 consecutive nights).  
   - **Select Hechuan Hotel** (per HT-ht06-h14).
4. **Check condition `d`**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - **True** (arrival is at 22:00), but condition `c` was already true and evaluated first.
5. **Check condition `e`**: Is this the lead guest's first visit to the city?  
   - **True** (first visit), but condition `c` was already true.
6. **Check condition `f`**: Are there at least two people on the trip?  
   - **True** (2 travelers), but condition `c` was already true.

## Cautions
- **Condition evaluation order is critical**: Conditions must be checked in the sequence a → b → c → d → e → f.  
- **Arrival time cutoff is strict**: Condition `d` is only true for arrivals at or after 22:00.  
- **Group size and first visit status affect eligibility**: Condition `f` (multiple travelers) and `e` (first visit) are secondary to earlier conditions.  
- **Intercity transport type changes condition `b` status**: Arrival by coach (not train) makes condition `b` false.  

Current observations and environment feedback always override this skill.