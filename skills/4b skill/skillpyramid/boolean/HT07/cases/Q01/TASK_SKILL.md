# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the company's travel policy conditions to select the appropriate hotel for a business trip.

## Possible Strategies
1. **Condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. If true, select Songting Hotel.  
2. **Condition b**: If the lead guest arrives by train (not flight, bus, or car), and arrival is at or after 22:00, select Hechuan Hotel.  
3. **Condition c**: If the trip covers at least three consecutive nights, select Hechuan Hotel.  
4. **Default**: If none of the above conditions apply, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a (meeting timing)**: If true, the hotel is Songting Hotel (HT-ht07-h13, HT-ht07-h08).  
- **Condition b (train arrival + late arrival)**: If both are true, the hotel is Hechuan Hotel (HT-ht07-h14).  
- **Condition c (three nights)**: If true, the hotel is Hechuan Hotel (HT-ht07-h14).  
- **Default**: If all conditions are false, the hotel is Qinglan Hotel (HT-ht07-h02).

## Execution Checklist
1. **Check condition a**:  
   - Meeting starts before 09:00 on the day after check-in?  
     - **Yes**: Select **Songting Hotel**.  
     - **No**: Proceed to condition b.  

2. **Check condition b**:  
   - Final intercity leg is a train?  
     - **Yes**: Check arrival time.  
       - Arrival at or after 22:00?  
         - **Yes**: Select **Hechuan Hotel**.  
         - **No**: Proceed to condition c.  
     - **No**: Proceed to condition c.  

3. **Check condition c**:  
   - Trip covers at least three consecutive nights?  
     - **Yes**: Select **Hechuan Hotel**.  
     - **No**: Proceed to default.  

4. **Default**:  
   - Select **Qinglan Hotel**.  

## Cautions
- **Condition order**: Always evaluate conditions in sequence (a → b → c).  
- **Conflicting conditions**: If multiple conditions are true, prioritize the first one.  
- **Arrival time**: Ensure the arrival time meets the 22:00 cutoff for condition d.  
- **First visit**: If the lead guest has visited the city before (e = true), condition e is false.  
- **Multiple guests**: If at least two people are traveling (f = true), condition f is true but does not override other conditions.  

Current observations and environment feedback always override this skill.