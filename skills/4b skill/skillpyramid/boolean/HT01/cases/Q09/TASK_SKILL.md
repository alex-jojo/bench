# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's travel method (train arrival), meeting start time, and stay duration.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a). If true, use the corresponding hotel.
2. If condition a is false, check if the arrival is by train (condition b). If true, select Yunbo Hotel.
3. If condition b is false, check if the stay covers at least three nights (condition c). If true, select the hotel based on this.
4. If all previous conditions are false, use the default hotel selection.

## Retrieved Lessons
- **hotel-selection-train-arrival**: Prioritizes train arrivals (condition b) for hotel selection.
- **select-yunbo-on-train**: Explicitly selects Yunbo Hotel when the lead guest's final intercity leg is a train (condition b is true).
- **HT-ht01-h13**: Aligns with train arrival logic for hotel selection.
- **HT-ht01-h16**: Reinforces train arrival as a key factor in hotel choice.

## Execution Checklist
1. **Check meeting start time (condition a)**:  
   - If the meeting starts before 09:00 (e.g., 08:20), condition a is true.  
   - Use the hotel associated with condition a (not specified in this case, so default applies).

2. **Check travel method (condition b)**:  
   - The lead guest arrives by train (not coach, flight, or car).  
   - Condition b is true → **Select Yunbo Hotel**.

3. **Check stay duration (condition c)**:  
   - The trip is for 2 consecutive nights → condition c is false.  
   - This condition is overridden if condition b is true.

4. **Check arrival time (condition d)**:  
   - The lead guest arrives at 23:10 on the check-in date → after 22:00.  
   - Condition d is true, but this is only relevant if condition b is false.

## Cautions
- **Condition order matters**: Always evaluate conditions in sequence (a → b → c → d).  
- **Train arrivals override other conditions**: If condition b is true, Yunbo Hotel is selected regardless of other factors.  
- **Meeting time priority**: If condition a is true, it takes precedence over condition b.  
- **Stay duration and arrival time**: These are only relevant if earlier conditions (a, b) are false.  
- **Default use**: If all conditions are false, the default hotel is selected (not specified in this case).  

Current observations and environment feedback always override this skill.