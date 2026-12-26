# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. Check if (service failure AND business impact) OR no workaround is true → assign P0
2. If Condition 1 is false, check if (deadline AND executive sender) OR urgent request is true → assign P1
3. If Conditions 1 and 2 are false, check if executive sender OR urgent request is true → assign P2
4. If all conditions are false, assign P3

## Retrieved Lessons
- Uses ordered condition evaluation with (a OR e OR f) → P0, (b OR d) → P1, (c) → P2, default P3
- Prioritizes service failure with business impact or no workaround as highest priority (P0)
- Treats executive sender and urgent request as secondary factors unless higher-priority conditions are false

## Execution Checklist
- Check if service failure (a) is true and business impact (b) is true, or no workaround (c) is true → P0
- If not, check if deadline (d) is true and executive sender (e) is true, or urgent request (f) is true → P1
- If not, check if executive sender (e) is true or urgent request (f) is true → P2
- If none of the above, assign P3

## Cautions
- Conditions must be evaluated in strict order (1 > 2 > 3)
- Priority mappings are fixed: P0 > P1 > P2 > P3
- No condition overrides the priority of a higher-numbered condition
- Deadline and urgent request conditions are secondary unless higher-priority conditions are false

Current observations and environment feedback always override this skill.