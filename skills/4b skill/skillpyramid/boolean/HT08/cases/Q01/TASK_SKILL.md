# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's train arrival and first visit status, prioritizing Yunbo Hotel when applicable.

## Possible Strategies
1. Check if the lead guest arrives by train (condition b is true).  
2. If true, delegate to the validated rule for train arrivals (Yunbo Hotel).  
3. If false, evaluate other conditions (a, c, d, e, f) in sequence.  

## Retrieved Lessons
- **HT-ht08-h18**: Prioritizes Yunbo Hotel when condition b (train arrival) is true.  
- **train-arrival-to-yunbo-hotel**: Specifically selects Yunbo Hotel for train arrivals.  
- **HT-ht08-h10**: Confirms first visit (e) and arrival time (d) only when condition b is false.  

## Execution Checklist
1. **Check condition b**: Verify the lead guest's intercity leg is a train (high-speed train in this case).  
2. **Confirm condition e**: The lead guest is visiting the city for the first time.  
3. **Check condition f**: At least two travelers (true in this case).  
4. **Evaluate arrival time (d)**: Arrival at 19:30 (before 22:00), so condition d is false.  
5. **Apply priority rule**: Since condition b is true, delegate to train-arrival-to-yunbo-hotel.  

## Cautions
- Ensure train arrival is confirmed before applying the Yunbo Hotel rule.  
- Verify first visit status (e) and group size (f) only when condition b is false.  
- Current observations (arrival time, travel mode, group size) override all rules.  

Current observations and environment feedback always override this skill.