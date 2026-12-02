# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and urgency signals.

## Possible Strategies
1. Evaluate conditions in order of severity: service failure (a) > business impact (b) > workaround availability (c)
2. Check for deadlines (d) or executive sender (e)
3. Verify explicit urgent requests (f)

## Retrieved Lessons
- **Condition 1**: `(a AND b) OR c` → P1 (service failure, customer impact, or no workaround)
- **Condition 2**: `d OR e` → P0 (deadline or executive sender)
- **Condition 3**: `f` → P2 (urgent request)
- **Default**: P3 (no conditions met)

## Execution Checklist
1. **Identify service failure (a)**: Check if the email reports service issues.  
   - *Current email*: "internal processing service is running normally" → **a = false**

2. **Assess business impact (b)**: Determine if customer work is blocked.  
   - *Current email*: "customer has confirmed that their work is blocked" → **b = true**

3. **Check workaround availability (c)**: Verify if a workaround exists.  
   - *Current email*: "workaround is available" → **c = false**

4. **Check for deadlines (d)**: Look for stated completion dates.  
   - *Current email*: "delivery must be completed by 09:00 on November 10" → **d = true**

5. **Verify executive sender (e)**: Confirm if sender is an executive.  
   - *Current email*: "Project Specialist" → **e = false**

6. **Check for urgent requests (f)**: Identify explicit urgent language.  
   - *Current email*: "Please follow up on the usual schedule" → **f = false**

7. **Apply priority mapping**:  
   - **Condition 1**: `(false AND true) OR false` → false  
   - **Condition 2**: `true OR false` → true → **P0**  
   - **Condition 3**: `false` → false  
   - **Default**: P3 (not applicable here)  

## Cautions
- Ensure deadlines (d) override other conditions when true  
- Verify sender role (e) even if not part of primary conditions  
- Account for implicit urgency in communication style  
- Prioritize Condition 2 (d) over Condition 1 (a/b/c) when both are true  

Current observations and environment feedback always override this skill.