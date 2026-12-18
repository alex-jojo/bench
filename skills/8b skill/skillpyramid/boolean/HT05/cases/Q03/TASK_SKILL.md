# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a-f in sequence, prioritizing the first true condition. If all are false, use the default hotel.

## Possible Strategies
1. **Check Condition a**: If the meeting starts before 09:00 (true in this case), apply its mapped hotel.
2. **Check Condition b**: If the lead guest arrives via train (true) and condition a is false, select Yunbo Hotel.
3. **Check Condition c**: If the booking covers three consecutive nights (true), apply its mapped hotel.
4. **Check Condition d**: If arrival is at or after 22:00 (false here), apply its mapped hotel.
5. **Check Condition e**: If it's the lead guest's first visit (false), apply its mapped hotel.
6. **Check Condition f**: If at least two people are on the trip (true), apply its mapped hotel.
7. **Default**: If all conditions are false, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht05-h16**: Prioritize train arrival (b) for Yunbo Hotel.
- **HT-ht05-h12**: Train arrival (b) selects Yunbo Hotel if no higher-priority conditions are true.
- **condition-evaluation-process**: Sequentially evaluate conditions a-f, with the first true condition determining the selection.

## Execution Checklist
- **Condition a**: Meeting at 08:59 → **True** (first true condition). Apply mapped hotel.
- **Condition b**: Train arrival → **True** (but a is already true, so this is ignored).
- **Condition c**: 3 consecutive nights → **True** (but a is already true).
- **Condition d**: Arrival at 21:59 → **False**.
- **Condition e**: Not first visit → **False**.
- **Condition f**: 2 travelers → **True** (but a is already true).
- **Default**: Only if all conditions are false.

## Cautions
- **Condition a** takes precedence over **b** and **f** if true.
- Ensure correct interpretation of arrival times and intercity transport types.
- If feedback confirms invalidity of the default hotel, override based on condition a's truth.

Current observations and environment feedback always override this skill.