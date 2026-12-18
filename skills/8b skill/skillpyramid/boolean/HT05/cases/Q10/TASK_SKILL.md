# Hotel Selection Based on Travel Policy Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a-f in sequence, prioritizing the first true condition's mapped hotel. If all conditions are false, use the default option.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), c (three nights), d (arrival after 22:00), e (first visit), and f (group size ≥2) sequentially.
2. **Prioritize Train Arrival (b)**: If the lead guest arrives via train (b = true) and no higher-priority condition (a) is met, select **Yunbo Hotel**.
3. **Handle Default**: If all conditions are false, default to **Qinglan Hotel**.

## Retrieved Lessons
- **Train Arrival (b)**: When the lead guest's intercity leg is a train (b = true), **Yunbo Hotel** is selected (HT-ht05-h16, ht-ht05-h12). 
- **Arrival Time (d)**: If arrival is at or after 22:00 (d = true), **Yunbo Hotel** is selected (ht-ht05-h07). 
- **Condition Order**: Conditions are evaluated strictly in sequence (a → b → c → d → e → f), with the first true condition determining the outcome (condition-evaluation-process).

## Execution Checklist
1. **Parse Trip Details**: 
   - Arrival time: 20:40 (d = false, since it's before 22:00).
   - Intercity leg: High-speed train (b = true).
   - Group size: 3 travelers (f = true).
   - First visit: Yes (e = true).
   - Meeting time: 14:00 (a = false, as it's after 09:00).
2. **Evaluate Conditions**:
   - **a**: False (meeting at 14:00).
   - **b**: True (train arrival).
   - **c**: False (only one night).
   - **d**: False (arrival at 20:40).
   - **e**: True (first visit), but **b** is already true and evaluated first.
   - **f**: True (group size ≥2), but **b** is prioritized.
3. **Select Hotel**:
   - Since **b** is the first true condition, select **Yunbo Hotel**.

## Cautions
- **Condition Order**: Always prioritize conditions in the sequence a → b → c → d → e → f. Even if **e** or **f** are true, they are ignored if a higher-priority condition (e.g., **b**) is met first.
- **Train Arrival**: Confirm the lead guest's intercity leg is a train (b = true) and ignore local transfers (e.g., metro).
- **Default Hotel**: Only use **Qinglan Hotel** if all conditions are false.

Current observations and environment feedback always override this skill.