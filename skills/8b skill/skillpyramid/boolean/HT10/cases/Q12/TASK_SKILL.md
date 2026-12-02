# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects a hotel based on the company's travel policy by evaluating conditions a (meeting time), b (arrival mode), c (booking duration), and default rules in order of priority.

## Possible Strategies
1. Check if condition `a` (meeting before 09:00) is true
2. If `a` is true, apply priority rules: Yunbo Hotel > Qinglan Hotel > Songting Hotel (Hechuan excluded)
3. If `a` is false, check condition `b` (train arrival)
4. If `b` is true, apply train arrival rules
5. If `b` is false, check condition `c` (3-night booking)
6. If all conditions fail, use default selection

## Retrieved Lessons
- When condition `a` is true (meeting at 08:59), priority order is Yunbo > Qinglan > Songting (Hechuan excluded)
- Train arrival (b=true) with 3-night booking (c=true) selects Yunbo Hotel
- Hechuan Hotel is excluded when condition `a` is true
- Conditions are evaluated in order: a → b → c → d → e → f

## Execution Checklist
- Check if meeting starts strictly before 09:00 on check-in day (08:59 → true)
- Confirm lead guest arrives by intercity coach (b=false)
- Verify 3-night booking (c=true)
- Compare arrival time (21:59) to 22:00 cutoff (d=false)
- Confirm lead guest has visited before (e=false)
- Check if at least two people are traveling (f=false)

## Cautions
- Condition `a` takes priority over other conditions
- Hechuan Hotel is excluded when `a` is true
- Ensure accurate parsing of arrival time and booking duration
- Default selection applies only if all conditions are false

Current observations and environment feedback always override this skill.