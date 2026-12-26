# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails based on service failure, business impact, deadlines, executives, and urgent requests.

## Possible Strategies
Evaluate conditions in order: 
1. **Service failure (a), business impact (b), or no workaround (c)** → P0
2. **Deadline (d) or executive sender (e)** → P1
3. **Explicit urgent request (f)** → P2
Default to P3 if none apply.

## Retrieved Lessons
- **MX-mx05-h04**: Deadline (d) and executive sender (e) elevate priority to P1 even with service failure (a) or business impact (b). 
- **email-priority-determination-framework**: Conditions are evaluated in order, with P0 > P1 > P2 > P3. 
- **MX-mx05-h06**: Deadline (d) alone does not trigger P0 unless combined with a or b. 

## Execution Checklist
1. **Check for P0**: 
   - Is there a service failure (a)? ✅ Yes
   - Is the customer's business affected (b)? ✅ Yes
   - Is there no workaround (c)? ❌ No (workaround available)
   - **Result**: P0 condition (a OR b OR c) is true → **P0** is the first true condition.
2. **Check for P1**: 
   - Is there a deadline (d)? ✅ Yes
   - Is the sender an executive (e)? ✅ Yes
   - **Result**: P1 condition (d OR e) is true, but P0 already applies.
3. **Check for P2**: 
   - Is there an explicit urgent request (f)? ❌ No
   - **Result**: P2 condition is false.

## Cautions
- **P0 overrides P1**: Service failure (a) or business impact (b) takes precedence over deadlines (d) or executives (e). 
- **Deadline alone is insufficient**: P1 requires either d or e, but not both, and only if P0 conditions are false. 
- **Workaround availability (c)** negates P0 only if a or b is false. 

Current observations and environment feedback always override this skill.