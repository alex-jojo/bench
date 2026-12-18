# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel details by evaluating conditions in the order: a (meeting time), b (intercity transport), c (stay duration), and default (arrival time/first visit/group size).

## Possible Strategies
1. **Check condition a**: Determine if the first meeting after check-in starts strictly before 09:00. If true, prioritize this condition.
2. **Evaluate condition b**: Confirm if the lead guest arrived via train (intercity leg). If true, select Qinglan Hotel (as per HT-ht06-h10 and HT-ht06-h15).
3. **Verify condition c**: Ensure the booking covers at least three consecutive nights. If true, this may override earlier conditions, but only if b is false.
4. **Default rule**: If all conditions a-c are false, use arrival time (d), first visit (e), or group size (f) to determine the hotel.

## Retrieved Lessons
- **Train arrival (b=true)** directly maps to **Qinglan Hotel** (HT-ht06-h10, HT-ht06-h15). This is the highest priority condition.
- **Condition a** (meeting before 09:00) excludes Songting Hotel (HT-ht06-h01, HT-ht06-h12), but this scenario has a meeting at 09:10 (a=false).
- **Condition c** (three+ nights) is true here (5 nights), but it only applies if b is false. Since b is true, this condition is irrelevant.
- **Default rule** (d/e/f) is not triggered because b is true.

## Execution Checklist
- **Check intercity transport**: The lead guest arrived by train → **b = true**.
- **Select hotel for b = true**: Use **Qinglan Hotel** (confirmed in HT-ht06-h10 and HT-ht06-h15).
- **Verify meeting time**: 09:10 (a=false) and 5 nights (c=true) do not override b.
- **Confirm arrival time**: 21:15 (d=false) is irrelevant since b is true.

## Cautions
- **Prioritize condition b** over other conditions. Train arrival directly dictates Qinglan Hotel.
- **Avoid Songting Hotel** if a is true (meeting before 09:00), but this case has a=false.
- **Default rule** (d/e/f) is only used if a-c are all false. Here, b is true, so the default is not applicable.
- **Group size (f)** is irrelevant here since the lead guest is alone (f=false).

Current observations and environment feedback always override this skill.