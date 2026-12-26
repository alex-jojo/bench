# Email Priority Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority by evaluating six distinct conditions in a predefined order, assigning P0-P3 based on the first true condition.

## Possible Strategies
1. **Check for Critical Issues**: Evaluate if service failure (a), customer impact (b), or no workaround (c) is present. These conditions always override deadlines (d), executives (e), or urgent requests (f).
2. **Deadline or Executive Check**: If no critical issues are found, assess if a deadline (d) or executive sender (e) applies.
3. **Urgent Request Evaluation**: If no deadlines or executives are present, check for explicit urgent requests (f).
4. **Default to P3**: If none of the above conditions apply, assign P3 as the default.

## Retrieved Lessons
- **Priority-Assignment-Conditions**: Use the standardized framework to evaluate conditions in order: (a OR b OR c) → P0, (d OR e) → P1, f → P2, default → P3.
- **MX-mx09-h16**: When customer impact (b) is true but workaround exists (c is false), assign P3 only if no other conditions apply. This scenario does not match the current email.
- **MX-mx09-h03**: Executives (e) or urgent requests (f) trigger P2 only if no critical issues (a/b/c) are present. This does not apply here.
- **MX-mx09-h14**: Service failure (a) or customer impact (b) take precedence over deadlines (d). This aligns with the current logic.
- **Priority-p0-triggers**: Confirm that no workaround (c) alone is sufficient to trigger P0, even without service failure (a) or customer impact (b).

## Execution Checklist
1. **Check Condition 1**: Is there a service failure (a), customer impact (b), or no workaround (c)?  
   - **Result**: Yes (c is true).  
   - **Action**: Assign **P0** immediately.  
2. **Verify Overrides**: Ensure no other conditions (d/e/f) override this result.  
   - **Result**: No deadline (d), non-executive sender (e), and no urgent request (f).  
   - **Action**: Maintain P0 assignment.  
3. **Default to P3**: If all conditions are false, assign P3.  
   - **Result**: Not applicable.  

## Cautions
- **Absolute Priority**: No workaround (c) alone is sufficient for P0, even without service failure (a) or customer impact (b).  
- **Non-Negotiable**: Deadline (d) or executive sender (e) cannot elevate priority beyond P0 if no workaround (c) is present.  
- **Ordered Evaluation**: Always evaluate conditions in sequence (a/b/c > d/e > f).  

Current observations and environment feedback always override this skill.