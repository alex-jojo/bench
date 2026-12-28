# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions, including meeting times, transportation type, stay duration, arrival time, first visit status, and group size.

## Possible Strategies
Evaluate the three conditions in order: a (meeting time), b (transportation type), and c (stay duration). If none are met, use the default hotel selection. The conditions are checked in sequence, and the first true condition determines the hotel. If all are false, the default is used.

## Retrieved Lessons
- HT-ht03-h17: Evaluates conditions and delegates to train-arrival-songting-selection when applicable.
- HT-ht03-h07: Uses train arrival or meeting time for selection.
- HT-ht03-h09: Prioritizes condition b (train arrival) when true.

## Execution Checklist
1. **Check Condition a (Meeting Time):**  
   - Meeting starts before 09:00 on the morning after check-in.  
   - In this case, the meeting starts at 09:30, so **condition a is false**.

2. **Check Condition b (Transportation Type):**  
   - Final intercity leg is a train.  
   - The trip is by flight, so **condition b is false**.

3. **Check Condition c (Stay Duration):**  
   - Booking covers at least three consecutive nights.  
   - The stay is one night, so **condition c is false**.

4. **Check Condition d (Arrival Time):**  
   - Arrival at or after 22:00 on the check-in date.  
   - Arrival is at 19:30, so **condition d is false**.

5. **Check Condition e (First Visit):**  
   - True (lead guest is visiting for the first time).

6. **Check Condition f (Group Size):**  
   - At least two people on the trip.  
   - Only the lead guest is traveling, so **condition f is false**.

Since none of the three conditions (a, b, c) are true, the **default hotel** is selected.

## Cautions
- Ensure all conditions are evaluated in order. If no conditions are met, the default is the fourth option.
- The default is determined by factors not covered in the three conditions, such as first visit status (e) and group size (f).
- The default hotel is selected when none of the three conditions are true, based on the company's policy.

Current observations and environment feedback always override this skill.