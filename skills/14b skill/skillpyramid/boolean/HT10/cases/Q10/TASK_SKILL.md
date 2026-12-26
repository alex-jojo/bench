# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on six predefined conditions (a-f) and company policy rules.

## Possible Strategies
Evaluate conditions in the following order: 
1. Condition **a** (early morning meeting) → Hechuan Hotel
2. Condition **d** (late arrival ≥22:00) → Yunbo Hotel
3. Combined condition **e AND f** (first visit + ≥2 travelers) → Songting Hotel
4. Default to Qinglan Hotel if all conditions fail

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps condition **d** (arrival ≥22:00) to **Yunbo Hotel**
- **HT-HT10-H01**: Maps condition **a** (early meeting) to **Hechuan Hotel**
- **HT-ht10-h17**: Maps **e AND f** (first visit + ≥2 travelers) to **Songting Hotel**

## Execution Checklist
1. [Check condition **a**] 
   - Meeting starts strictly before 09:00 on the morning after check-in date
   - If true → Select **Hechuan Hotel**
   - If false → Proceed

2. [Check condition **d**]
   - Arrival date/time ≥22:00 on check-in date
   - If true → Select **Yunbo Hotel**
   - If false → Proceed

3. [Check combined condition **e AND f**]
   - **e** = First visit to destination city
   - **f** = ≥2 travelers (including lead guest)
   - If both true → Select **Songting Hotel**
   - If false → Proceed

4. [Default selection]
   - If all above conditions are false → Select **Qinglan Hotel**

## Cautions
- Ensure arrival time is compared to 22:00 on the check-in date (not the next day)
- Verify intercity transport type (flights/buses/cars = false for condition **b**)
- Confirm first visit status (e = false if lead guest has visited before)
- Default to Qinglan Hotel only when all conditions **a**, **d**, and **e+f** are false

Current observations and environment feedback always override this skill.