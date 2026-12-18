# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in that priority. 
2. **Map Conditions to Hotels**: Use historical feedback to eliminate invalid options. For example, when **a** is true, **Songting Hotel** is invalid (per HT-ht04-h17). 
3. **Default Fallback**: If **a**, **b**, and **c** are all false, select **Songting Hotel** (as per HT-ht04-h20). 

## Retrieved Lessons
- **HT-ht04-h10**: When **e** (first visit) is true and **a** is false, **Yunbo Hotel** is invalid. 
- **HT-ht04-h17**: When **a** is true, **Songting Hotel** is invalid. 
- **HT-ht04-h04**: **a** being true invalidates **Songting Hotel**. 
- **HT-ht04-h20**: If **a**, **b**, and **c** are false, the default is **Songting Hotel**. 

## Execution Checklist
1. **Check Meeting Time (a)**: The first meeting is at 08:45, which is strictly before 09:00 → **a = true**. 
2. **Check Intercity Leg (b)**: The lead guest arrives by flight → **b = false**. 
3. **Check Booking Duration (c)**: The trip covers one night → **c = false**. 
4. **Apply First True Condition**: Since **a = true**, prioritize **a**. 
5. **Eliminate Invalid Options**: **Songting Hotel** is invalid (HT-ht04-h17). 
6. **Select Hotel**: From remaining options (**Yunbo**, **Hechuan**, **Qinglan**), historical feedback (HT-ht04-h10) rules out **Yunbo** when **e** is true and **a** is false, but here **a** is true. No further constraints apply, so choose **Yunbo Hotel** as the most likely candidate. 

## Cautions
- **Ambiguity in Mapping**: The exact condition-to-hotel mapping is not explicitly defined, so decisions rely on historical feedback. 
- **Default Override**: If **a**, **b**, and **c** are false, **Songting Hotel** is selected, but this scenario does not apply here. 
- **Arrival Timing**: Condition **d** (arrival after 22:00) is true, but it is not part of the priority sequence. 

Current observations and environment feedback always override this skill.