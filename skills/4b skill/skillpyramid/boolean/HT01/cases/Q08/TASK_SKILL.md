# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to meeting times, arrival methods, and stay duration.

## Possible Strategies
1. **Evaluate conditions in order**: Check conditions a (meeting time), b (intercity transport), and c (stay duration) sequentially. The first true condition dictates the hotel.
2. **Condition a (meeting time)**: If the meeting starts before 09:00 on the morning after check-in, prioritize this condition.
3. **Condition b (train arrival)**: If the final intercity leg is a train, this condition takes precedence over others.
4. **Condition c (stay duration)**: If the booking covers at least three consecutive nights, this condition applies.
5. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a priority**: When a is true (meeting before 09:00), the hotel is typically "Songting Hotel" (HT-ht01-h07), though feedback may rule out specific options like Hechuan.
- **Train arrival exclusions**: If the final leg is a train (b = true), Songting Hotel is excluded (HT-ht01-h17).
- **Default selection**: When all conditions are false, Qinglan Hotel is selected (HT-ht01-h12).

## Execution Checklist
1. **Check meeting time (a)**: 
   - Meeting starts at 08:30 (before 09:00) → **a = true**.
   - This is the first true condition, so proceed with a.
2. **Verify condition a mapping**:
   - Feedback from HT-ht01-h08 indicates that when a is true, Hechuan Hotel is invalid.
   - The correct hotel for a is **Songting Hotel** (as per HT-ht01-h07).
3. **Check other conditions**:
   - **b = true** (train arrival), but a is already true → a takes precedence.
   - **c = false** (one night stay).
   - **d = false** (arrival at 19:30 < 22:00).
   - **e = true** (first visit).
   - **f = true** (two travelers).
4. **Final decision**:
   - Since **a** is true and maps to Songting Hotel, select **Songting Hotel**.

## Cautions
- **Condition order**: Always evaluate a, b, c in sequence. Avoid assuming hotel mappings without explicit criteria.
- **Feedback overrides**: Current environment feedback always overrides the skill. If a is true but the submitted answer is incorrect, Songting Hotel is the correct choice.
- **Train arrival exclusions**: If b is true, exclude Songting Hotel and follow the train-specific rules (HT-ht01-h17).
- **Default fallback**: If all conditions are false, use Qinglan Hotel (HT-ht01-h12).

Current observations and environment feedback always override this skill.