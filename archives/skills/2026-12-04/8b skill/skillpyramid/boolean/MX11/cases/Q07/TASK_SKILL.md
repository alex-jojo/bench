# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
Evaluate the email against the three ordered conditions: 
1. **Condition 1**: Check if (service failure AND business impact) OR no workaround is true. If true, assign **P0**.
2. **Condition 2**: If Condition 1 is false, check if (deadline AND executive sender) OR urgent request is true. If true, assign **P1**.
3. **Condition 3**: If Conditions 1 and 2 are false, check if executive sender OR urgent request is true. If true, assign **P2**.
4. **Default**: If all conditions are false, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluator**: Use ordered conditions (service failure, business impact, workaround availability) to determine priority. Default to P3 if no conditions apply.
- **Condition 1**: Prioritize emails with service failure, business impact, or no workaround. 
- **Condition 2**: Address deadlines from executives or urgent requests. 
- **Condition 3**: Handle executive senders or urgent requests when higher-priority conditions are false.

## Execution Checklist
- **Check Condition 1**: Does the email report a service failure (a) AND business impact (b)? OR is there no workaround (c)? 
  - If true, label as **P0**.
- **Check Condition 2**: If Condition 1 is false, does the email state a deadline (d) AND sender is an executive (e)? OR is there an urgent request (f)? 
  - If true, label as **P1**.
- **Check Condition 3**: If Conditions 1 and 2 are false, is the sender an executive (e) OR is there an urgent request (f)? 
  - If true, label as **P2**.
- **Default**: If all conditions are false, label as **P3**.

## Cautions
- Conditions must be evaluated in strict order (1 > 2 > 3). 
- Deadline and urgent request conditions are secondary unless higher-priority conditions are false. 
- Ensure the email explicitly mentions deadlines, executives, or urgent requests for accurate evaluation. 
- The email must contain all six facts (a-f) exactly once. If any fact is missing or ambiguous, default to P3.

Current observations and environment feedback always override this skill.