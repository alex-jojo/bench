# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on the lead guest's travel itinerary and company policy conditions.

## Possible Strategies
Evaluate conditions in order: 
1. Check if the first meeting after check-in starts before 09:00 (condition a)
2. Check if arrival is after 22:00 (condition d) and by train (condition b)
3. Check if this is the first visit (condition e) or if group size ≥2 (condition f)

## Retrieved Lessons
- **HT-ht08-h01**: If lead guest arrives by train (condition b) **and** arrives after 22:00 (condition d), select **Yunbo Hotel**.
- **HT-ht08-h15**: If first meeting after check-in starts before 09:00 (condition a), select **Songting Hotel**.
- **check-meeting-early**: Use atomic condition check to verify if meeting starts before 09:00 (condition a).

## Execution Checklist
1. [Check meeting time] Use atomic condition check for **condition a** (meeting starts before 09:00):
   - Input: check-in date (2023-10-05) and meeting time (08:20)
   - If true, select **Songting Hotel** (HT-ht08-h15 rule)

2. [Check arrival time and transport mode] If condition a is false:
   - Use atomic condition check for **condition d** (arrival ≥22:00):
     - Input: arrival time (23:10) and check-in date (2023-10-05)
     - If true, use atomic condition check for **condition b** (train arrival):
       - Input: intercity travel mode (train)
       - If both **d and b** are true, select **Yunbo Hotel** (HT-ht08-h01 rule)

3. [Check fallback conditions] If conditions a, d, and b are false:
   - Use atomic condition check for **condition e** (first visit):
     - Input: first-time visit status (true)
     - If true, select **Hechuan Hotel**
   - If condition e is false, use atomic condition check for **condition f** (group size ≥2):
     - Input: group size (1 person)
     - If true, select **Hechuan Hotel**
   - If all conditions are false, select **Qinglan Hotel** (default)

## Cautions
- Conditions are evaluated in strict order: **a → (d AND b) → e → f → default**
- The lead guest is traveling alone (condition f is false)
- Arrival by train (condition b is true) and after 22:00 (condition d is true)
- Meeting starts before 09:00 (condition a is true) takes precedence over other conditions

Current observations and environment feedback always override this skill.