# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on the company's travel policy, which evaluates arrival time, travel method, and stay duration.

## Possible Strategies
Evaluate three ordered conditions derived from the trip details. The first true condition determines the hotel selection. If all conditions are false, use the default Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h10: Late arrival (d=true) and train travel (b=true) may trigger specific hotel selection.
- HT-ht07-h08: Early meetings (a=true) trigger Songting Hotel.
- HT-ht07-h17: Late arrival (d=true) and first visit (e=true) trigger Hechuan Hotel.
- default-hotel-selection: Qinglan Hotel is the fallback when all conditions fail.

## Execution Checklist
1. **Parse trip details**: Check arrival time, travel method (train, bus, flight, car), stay duration, first visit status, and group size.
2. **Evaluate condition a**: Is the first meeting on the day after check-in before 09:00? If true, select **Songting Hotel**.
3. **Evaluate condition b**: Is the lead guest's final intercity leg a train? If true, and arrival is after 22:00 (d=true), consider **Hechuan Hotel** or **Yunbo Hotel**.
4. **Evaluate condition c**: Does the booking cover at least three consecutive nights? If true, select **Yunbo Hotel**.
5. **Default selection**: If all conditions a, b, and c are false, select **Qinglan Hotel**.

## Cautions
- Must verify arrival time against 22:00 cutoff for condition d.
- Train travel (b=true) has different implications than car/bus.
- Default selection only applies when all three conditions are false.
- Ensure no higher-priority conditions (d, e, f) override the selection.

Current observations and environment feedback always override this skill.