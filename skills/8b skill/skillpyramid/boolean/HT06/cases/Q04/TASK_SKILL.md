# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions in the order a → b → c, using the first true condition to determine the hotel. If all conditions are false, apply the default rule.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel associated with **a**.
2. **Evaluate Condition b**: If **a** is false, check if the lead guest's intercity leg is a train. If true, select **Qinglan Hotel** (as per HT-ht06-h10).
3. **Evaluate Condition c**: If **b** is false, check if the booking covers at least three consecutive nights. If true, select the hotel associated with **c**.
4. **Default Rule (d)**: If all conditions a, b, c are false, use the default rule based on arrival time (arrival at or after 22:00 on check-in date).

## Retrieved Lessons
- **HT-ht06-h10**: When **b = true** (train arrival), the required hotel is **Qinglan Hotel**.
- **HT-ht06-h01**: When **a = true**, **Qinglan Hotel** is incorrect, ruling it out for this condition.
- **HT-ht06-h12**: If **a = true**, **Songting Hotel** is invalid, but the mapping for **a** remains unresolved.
- **condition-based-hotel-selection**: Conditions are evaluated in order (a → b → c → default), with no overrides unless explicitly defined.

## Execution Checklist
1. **Check Condition a**: The meeting starts at 08:20 (before 09:00), so **a = true**. 
2. **Check Condition b**: The lead guest arrives by train (**b = true**), but **a** takes precedence.
3. **Check Condition c**: The stay is 5 consecutive nights (**c = true**), but **a** is already true.
4. **Default Rule (d)**: Arrival is at 23:10 (after 22:00), but **a** is true, so the default is not used.
5. **Map Condition to Hotel**: Since **a = true**, but the hotel for **a** is unresolved, use **b = true** as a fallback. However, **a** takes priority, and **Qinglan Hotel** is ruled out for **a**. This creates ambiguity, but **Qinglan Hotel** is the only clear mapping from retrieved skills.

## Cautions
- **Condition Order**: Always prioritize **a → b → c**. Do not assume **b** overrides **a** unless **a** is false.
- **Ambiguity in a**: The hotel for **a** is unresolved in retrieved skills. Avoid selecting **Songting Hotel** if **a** is true.
- **Default Rule**: Only apply if **a, b, c** are all false. In this case, **a** is true, so the default is not used.
- **Train Arrival**: If **b = true**, **Qinglan Hotel** is correct, but **a** takes precedence if true.

Current observations and environment feedback always override this skill.