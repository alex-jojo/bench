# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating six conditions in a predefined order based on the organization's policy.

## Possible Strategies
1. **Check for Service Failure or No Workaround**: If the email reports a service failure (a) or states no workaround is available (c), assign **P0** immediately.
2. **Evaluate Deadline or Executive Request**: If no P0 conditions are met, check for a stated deadline (d) or executive sender (e) to assign **P1**.
3. **Check for Urgent Request**: If no higher priority conditions apply, verify if the sender explicitly requests urgent action (f) to assign **P2**.
4. **Default to P3**: If none of the above conditions are met, assign **P3** as the default priority.

## Retrieved Lessons
- **Priority-Assignment-Conditions**: Conditions are evaluated in strict order (a/b/c > d/e > f). Service failure (a) and no workaround (c) always trigger P0.
- **Priority-P0-Triggers**: Confirms that service failure (a) and no workaround (c) are sufficient for P0, overriding deadlines (d) and urgent requests (f).
- **MX-Mx09-H16**: Highlights that customer impact (b) without a workaround (c) would require special handling, but this case has service failure (a) and no workaround (c), which are stronger triggers.
- **MX-Mx09-H03**: Reinforces that urgent requests (f) only elevate priority if no P0 conditions are met, which is not the case here.

## Execution Checklist
- **Check Condition 1**: Does the email report a service failure (a) or state no workaround (c)?  
  - If **yes**, assign **P0**.  
  - If **no**, proceed to Condition 2.  
- **Check Condition 2**: Is there a stated deadline (d) or executive sender (e)?  
  - If **yes**, assign **P1**.  
  - If **no**, proceed to Condition 3.  
- **Check Condition 3**: Does the sender explicitly request urgent action (f)?  
  - If **yes**, assign **P2**.  
  - If **no**, assign **P3** as default.  

## Cautions
- **Absolute Priority**: Service failure (a) or no workaround (c) always override deadlines (d) and urgent requests (f).  
- **Deadline Format**: Ensure the deadline is explicitly stated (e.g., "must be completed by [date/time]").  
- **Urgent Request Clarity**: Verify the sender explicitly asks for "urgent" or "immediate" action; vague requests (e.g., "please act quickly") do not trigger P2.  
- **Executive Override**: Executives (e) can only elevate priority if no P0 conditions are met.  

Current observations and environment feedback always override this skill.