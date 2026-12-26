# Evaluate Hotel Selection Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the lead guest's travel itinerary and company policy conditions.

## Possible Strategies
Evaluate conditions in the order [a, e AND d, b, c, default] using the shared evaluation logic. Map the first true condition to the corresponding hotel using the rule set: a → Hechuan Hotel, e AND d → Qinglan Hotel, b → Yunbo Hotel, c → Qinglan Hotel, default → Songting Hotel.

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel-selection**: Provides the framework for evaluating conditions in sequence.
- **HT-ht09-h09**: Triggers Hechuan Hotel for train arrival (condition b).
- **HT-ht09-h20**: Triggers Hechuan Hotel for late arrival (condition d).

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?
   - Yes → Select **Hechuan Hotel**.
   - No → Proceed to next condition.
2. **Check condition e AND d**: Is this the lead guest's first visit (e) AND arrival after 22:00 (d)?
   - Yes → Select **Qinglan Hotel**.
   - No → Proceed to next condition.
3. **Check condition b**: Is the arrival by train (intercity train)?
   - Yes → Select **Yunbo Hotel**.
   - No → Proceed to next condition.
4. **Check condition c**: Are there ≥3 consecutive nights?
   - Yes → Select **Qinglan Hotel**.
   - No → Use default.
5. **Default**: If all conditions are false, select **Songting Hotel**.

## Cautions
- Ensure condition evaluation order is strictly followed: a → e AND d → b → c → default.
- Verify that the mapping from conditions to hotels aligns with the rule set provided in retrieved skills.
- The lead guest's solo travel status (f) and prior visit (e) are critical for condition evaluation but not directly mapped to hotels.
- If conditions conflict or are ambiguous, rely on the default (Songting Hotel).

Current observations and environment feedback always override this skill.