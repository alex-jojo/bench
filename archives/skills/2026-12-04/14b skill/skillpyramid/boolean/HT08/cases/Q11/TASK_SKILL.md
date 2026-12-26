# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on business trip conditions and company policy.

## Possible Strategies
Evaluate conditions in priority order: 1) train arrival after 22:00 (b AND d), 2) early meeting (a), 3) multi-night stay with group size (c AND f). Use first matching condition; default to Qinglan Hotel if all are false.

## Retrieved Lessons
- HT-ht08-h01: If lead guest arrives by train (b=true) and arrives at or after 22:00 (d=true), select Yunbo Hotel
- HT-ht08-h15: If first meeting after check-in starts before 09:00 (a=true), select Songting Hotel
- atomic-condition-check: Shared logic for evaluating conditions a-f with specific inputs

## Execution Checklist
1. Check if lead guest arrived by train (intercity train) and arrival time ≥22:00 on check-in date
   - Use atomic-condition-check for conditions b and d
   - If both true, select Yunbo Hotel
2. If first condition false, check if meeting starts before 09:00 on morning after check-in
   - Use atomic-condition-check for condition a
   - If true, select Songting Hotel
3. If first two conditions false, check if booking covers ≥3 nights AND group size ≥2
   - Use atomic-condition-check for conditions c and f
   - If both true, select Yunbo Hotel
4. If all conditions false, default to Qinglan Hotel

## Cautions
- Ensure arrival time is in local destination time
- Verify intercity transport type (train vs. other modes)
- Confirm meeting time is on day after check-in
- Do not combine conditions unless explicitly stated in rules

Current observations and environment feedback always override this skill.