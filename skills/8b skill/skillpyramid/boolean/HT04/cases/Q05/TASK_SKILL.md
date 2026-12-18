# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. Evaluate conditions in strict order: **a (meeting before 09:00)** → **b (train arrival)** → **c (consecutive nights)**.
2. Use the first true condition to determine the hotel.
3. If all primary conditions are false, evaluate **d (arrival after 22:00)**, **e (first visit)**, and **f (group size)** to determine the default.

## Retrieved Lessons
- **Condition a (meeting before 09:00)** is true (meeting starts at 08:20). 
- **Condition b (train arrival)** is true (intercity train), but **a takes precedence** over **b**.
- **Condition c (consecutive nights)** is true (5 nights), but **a is already true**.
- **Condition e (first visit)** is false (lead guest has visited before).
- **Condition f (group size)** is false (lead guest is alone).
- **Condition d (arrival after 22:00)** is true (arrival at 23:10), but **a is prioritized**.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 → **True** (08:20).
2. **Check condition b**: Arrival by train → **True**, but **a is already true**.
3. **Check condition c**: Booking covers at least three consecutive nights → **True**, but **a is already true**.
4. **Select hotel for condition a**: 
   - **Exclude Songting Hotel** (HT-ht04-h17).
   - **Exclude Hechuan Hotel** (HT-ht04-h05).
   - Remaining options: **Yunbo Hotel** or **Qinglan Hotel**.
5. **Default evaluation**: If all primary conditions fail, check **d**, **e**, **f**. Here, **a is true**, so default is not used.

## Cautions
- **Condition a takes precedence** over **b** and **c**.
- **Avoid Songting Hotel** when **a is true**.
- **No explicit mapping** between **a** and specific hotels, but **Yunbo Hotel** is a likely candidate based on elimination.
- **Qinglan Hotel** is excluded when **b is true** (HT-ht04-h01), but **a is prioritized** here.

Current observations and environment feedback always override this skill.