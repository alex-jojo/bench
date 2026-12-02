# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. **Check Condition 1**: Evaluate if (service failure AND business impact) OR no workaround is true. If true, assign **P0**.
2. **Check Condition 2**: If Condition 1 is false, evaluate if (deadline AND executive sender) OR urgent request is true. If true, assign **P1**.
3. **Check Condition 3**: If Conditions 1 and 2 are false, evaluate if executive sender OR urgent request is true. If true, assign **P2**.
4. **Default**: If all conditions are false, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluator**: Prioritize conditions in strict order (P0 > P1 > P2 > P3). Use the first true condition to assign priority. Default to P3 if no conditions are met.

## Execution Checklist
- **Condition 1**: Check if the email reports a service failure (a) and business impact (b), or states no workaround (c).  
  - Example: "Service failure" + "Business impact" → P0.  
  - Example: "No workaround" → P0.  
- **Condition 2**: If Condition 1 fails, check if the email states a deadline (d) and sender is an executive (e), or explicitly asks for urgent/immediate action (f).  
  - Example: "Deadline set" + "Executive sender" → P1.  
  - Example: "Urgent request" → P1.  
- **Condition 3**: If Conditions 1 and 2 fail, check if sender is an executive (e) or explicitly asks for urgent/immediate action (f).  
  - Example: "Executive sender" → P2.  
  - Example: "Urgent request" → P2.  
- **Default**: If all conditions fail, assign **P3**.  

## Cautions
- Conditions must be evaluated in strict order (1 > 2 > 3).  
- Ensure the email explicitly states deadlines, urgent requests, or executive sender roles. Ambiguous language may lead to misclassification.  
- Avoid overriding higher-priority conditions with lower ones.  
Current observations and environment feedback always override this skill.