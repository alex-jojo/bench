# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct priority (P0-P3) to an email based on service failure, business impact, deadlines, sender role, and urgent requests.

## Possible Strategies
1. **Check for service failure (a)**: If the email reports a service failure, assign **P0**.
2. **Check for business impact with no workaround (b AND c)**: If the customer's business is affected and no workaround exists, assign **P0**.
3. **Check for deadline, executive sender, or urgent request (d OR e OR f)**: If any of these conditions are met, assign **P2**.
4. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **MX-mx05-h04**: A deadline (d) and executive sender (e) typically trigger **P1**, but feedback may override this.
- **MX-mx05-h06**: A deadline (d) alone without urgent request (f) or service failure (a) defaults to **P3**.
- **email-priority-determination-framework**: Prioritize service failure (a) or business impact (b) over deadlines (d) or executives (e).
- **priority-determination-framework**: Urgent requests (f) override all conditions if present.

## Execution Checklist
- **Check condition a**: Is there a service failure?  
  - If **true**, label as **P0** and stop.  
  - If **false**, proceed to next condition.  

- **Check condition b AND c**: Is the customer's business affected and is there no workaround?  
  - If **true**, label as **P0** and stop.  
  - If **false**, proceed to next condition.  

- **Check condition d OR e OR f**: Is there a deadline, executive sender, or urgent request?  
  - If **true**, label as **P2** and stop.  
  - If **false**, proceed to default.  

- **Default**: If all conditions are false, label as **P3**.

## Cautions
- **Executive sender (e)** and **deadline (d)** may interact non-linearly; prioritize based on the first true condition.  
- **Workaround availability (c)** directly affects business impact (b) evaluation.  
- **Feedback** may override default mappings (e.g., P0 may be incorrect).  
- **Urgent requests (f)** override all conditions if present.  

Current observations and environment feedback always override this skill.