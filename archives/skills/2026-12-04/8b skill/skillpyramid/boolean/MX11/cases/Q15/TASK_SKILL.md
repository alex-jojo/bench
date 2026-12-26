# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. **Check for highest priority conditions first**: 
   - If the email contains **no workaround** (c) or both **service failure** (a) and **business impact** (b), assign **P0**.
   - If the email contains a **deadline** (d) and **executive sender** (e), or an **urgent request** (f), assign **P1**.
   - If the email has an **executive sender** (e) or **urgent request** (f), assign **P2**.
   - If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluator**: Uses six distinct conditions (a-f) across three ordered checks with P3 as default. Conditions are evaluated in strict order (1 > 2 > 3), and priority mappings are fixed: P0 > P1 > P2 > P3.

## Execution Checklist
- **Check Condition 1**: Is (service failure AND business impact) OR no workaround available? 
  - If **true**, assign **P0**.
- **Check Condition 2**: If Condition 1 is false, is (deadline AND executive sender) OR urgent request present? 
  - If **true**, assign **P1**.
- **Check Condition 3**: If Conditions 1 and 2 are false, is executive sender OR urgent request present? 
  - If **true**, assign **P2**.
- **Default**: If all conditions are false, assign **P3**.

## Cautions
- Assumes email contains all six facts exactly once; requires complete email text for accurate evaluation.
- Conditions must be evaluated in strict order (1 > 2 > 3). No condition overrides a higher-priority condition.
- Deadline and urgent request conditions are secondary unless higher-priority conditions are false.

Current observations and environment feedback always override this skill.