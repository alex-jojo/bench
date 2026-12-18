# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (3+ consecutive nights) in sequence. 
2. **Exclude Invalid Options**: When condition a is true, exclude "Songting Hotel" based on historical feedback (HT-ht04-h17). 
3. **Default Rule**: If all primary conditions (a, b, c) are false, apply the default rule using secondary conditions (d, e, f).

## Retrieved Lessons
- **HT-ht04-h10**: When e (first visit) is true and a is false, exclude "Yunbo Hotel." However, in this case, e is false, so this lesson does not apply directly.
- **HT-ht04-h17**: When a is true, "Songting Hotel" is invalid. This rules out Songting for this scenario.
- **HT-ht04-h04**: When a is true, the hotel is not "Songting Hotel." The correct hotel could be "Yunbo Hotel," "Hechuan Hotel," or "Qinglan Hotel," but further data is needed to confirm.
- **HT-ht04-h05**: When a is true, "Hechuan Hotel" was marked incorrect, narrowing the options to "Yunbo Hotel" or "Qinglan Hotel."

## Execution Checklist
1. **Verify Meeting Time (a)**: Confirm the first meeting starts strictly before 09:00 (08:59 is true). 
2. **Confirm Arrival Method (b)**: Check if the lead guest arrived by train (conventional passenger train, b = true). 
3. **Check Consecutive Nights (c)**: Ensure the booking covers at least three consecutive nights (c = true). 
4. **Exclude Invalid Options**: Remove "Songting Hotel" due to a being true (HT-ht04-h17). 
5. **Final Selection**: From remaining options ("Yunbo Hotel," "Hechuan Hotel," "Qinglan Hotel"), exclude "Hechuan Hotel" based on HT-ht04-h05 feedback. Select "Yunbo Hotel" as the final choice.

## Cautions
- **Condition Order**: Always evaluate conditions in the fixed order (a → b → c). 
- **Default Rule**: Only apply the default if all primary conditions are false. 
- **Ambiguity**: The exact mapping between conditions and hotels is not fully defined, so decisions rely on historical feedback and exclusion rules. 
- **Feedback Dependency**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.