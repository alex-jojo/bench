# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) based on service failure, customer impact, and urgency signals according to organizational policy.

## Possible Strategies
1. Evaluate conditions in strict order: service failure (a) → customer impact (b) → workaround availability (c)
2. If none of these conditions are met, default to P3
3. Explicit urgency requests (f) and deadlines (d) override other factors when applicable

## Retrieved Lessons
- **MX-mx10-h06**: Service failures (a) directly trigger P0 regardless of other factors
- **MX-mx10-h09**: Workaround availability (c) and deadline (d) influence priority when conditions are met
- **MX-mx10-h20**: Urgency signals (f) override other factors when present
- **MX-mx10-h03**: Executive senders (e) and customer impact (b) are secondary factors

## Execution Checklist
1. **Check service failure (a)**: 
   - Does the email report a service failure? 
   - If yes → **P0**
2. **Check customer impact (b)**: 
   - Is the customer's business affected? 
   - If yes → **P0**
3. **Check workaround availability (c)**: 
   - Is a workaround available? 
   - If no workaround (c) and deadline (d) exist → **P1**
4. **Default**: 
   - If all three conditions (a, b, c) are false → **P3**

## Cautions
- Conditions must be evaluated in strict order (a → b → c)
- Default (P3) only applies when all three conditions are false
- Executive status (e) and deadlines (d) are secondary factors
- Explicit urgency requests (f) override other factors when present

Current observations and environment feedback always override this skill.