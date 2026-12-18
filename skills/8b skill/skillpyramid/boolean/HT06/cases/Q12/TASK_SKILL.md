# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions in the order: a (meeting time), b (intercity transport), and c (stay duration). If none are true, use the default.

## Possible Strategies
1. **Check Condition a**: If the meeting starts strictly before 09:00 on the day after check-in, prioritize this condition. 
   - **Observation**: The meeting starts at 08:30, so **a is true**.
   - **Lesson**: When **a** is true, avoid "Songting Hotel" (as per HT-ht06-h08). However, the exact hotel for **a** remains unresolved without further data.
2. **Check Condition b**: If the lead guest's intercity leg is a train (high-speed or conventional), select **Qinglan Hotel** (as per HT-ht06-h10 and HT-ht06-h15). 
   - **Observation**: The planned route is a high-speed train, so **b is true**.
   - **Lesson**: **Qinglan Hotel** is explicitly tied to **b = true**.
3. **Check Condition c**: If the stay covers at least three consecutive nights, evaluate this condition. 
   - **Observation**: The stay is for 3 nights, so **c is true**.
4. **Default**: If all conditions a, b, c are false, use the default (not applicable here).

## Retrieved Lessons
- **HT-ht06-h10** and **HT-ht06-h15**: When **b = true** (train arrival), the correct hotel is **Qinglan Hotel**.
- **HT-ht06-h01** and **HT-ht06-h08**: When **a = true**, **Qinglan Hotel** is invalid. Avoid it in such cases.
- **HT-ht06-h06**: Conditions are evaluated in order (a → b → c). **a takes precedence over b** if both are true.

## Execution Checklist
1. **Evaluate Condition a**:
   - Is the meeting strictly before 09:00 on the day after check-in? (Yes, 08:30 → **a = true**).
   - If **a = true**, avoid "Songting Hotel" but the exact hotel for **a** is unresolved.
2. **Evaluate Condition b**:
   - Is the lead guest's final intercity leg a train? (Yes, high-speed train → **b = true**).
   - If **b = true**, select **Qinglan Hotel** (per HT-ht06-h10).
3. **Evaluate Condition c**:
   - Does the booking cover at least three consecutive nights? (Yes → **c = true**).
4. **Default**:
   - Only applicable if **a, b, c** are all false (not the case here).

## Cautions
- **Conflict Resolution**: If both **a** and **b** are true, **a** takes precedence. However, **a**'s hotel mapping is unresolved.
- **Default Usage**: The default is only used when **a, b, c** are all false.
- **Ambiguity**: Without explicit mapping for **a**, rely on **b**'s confirmed rule (Qinglan Hotel) when **a** is also true.

Current observations and environment feedback always override this skill.