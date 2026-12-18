# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on organizational policy conditions.

## Possible Strategies
1. Check for service failure (a)
2. If no service failure, check customer impact (b) or no workaround (c)
3. If neither, check for deadline (d), executive sender (e), or urgent request (f)
4. Default to P3 if all conditions are false

## Retrieved Lessons
- When customer business is blocked (b) or no workaround exists (c), prioritize P2
- Urgent requests (f) are evaluated only if earlier conditions are false
- Service failures (a) override all other conditions
- Deadlines (d) and executive status (e) are secondary to service failure and customer impact

## Execution Checklist
- Check if service failure (a) is reported. If true, assign **P0**.
- If no service failure, check if customer business is affected (b). If true, assign **P1**.
- If no customer impact, check if no workaround exists (c). If true, assign **P2**.
- If no workaround, check if a deadline (d) is stated. If true, assign **P1**.
- If no deadline, check if sender is executive (e). If true, assign **P2**.
- If no executive, check if urgent action is requested (f). If true, assign **P2**.
- If all conditions are false, default to **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once

Current observations and environment feedback always override this skill.