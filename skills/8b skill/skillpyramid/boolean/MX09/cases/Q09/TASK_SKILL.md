# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating six conditions in a predefined order based on organizational policy.

## Possible Strategies
1. Check for service failure (a), customer impact (b), or no workaround (c) first as these always trigger P0
2. If none of a/b/c apply, check for deadline (d) or executive sender (e) for P1
3. If no conditions apply, check for explicit urgent request (f) for P2
4. Default to P3 if no conditions are met

## Retrieved Lessons
- **priority-assignment-conditions**: Use structured condition evaluation with strict priority order (a/b/c > d/e > f)
- **mx-mx09-h03**: Executives (e) get P2 only when a/b/c/d are absent
- **mx-mx09-h16**: Customer impact (b) with workaround (c=false) defaults to P3 unless overridden by a/b/c

## Execution Checklist
1. **Check Condition 1**: 
   - Is service failure (a) reported? 
   - Is customer business affected (b)? 
   - Is no workaround available (c)? 
   → If any true → Assign **P0**
2. **Check Condition 2**: 
   - Is there a stated deadline (d)? 
   - Is sender an executive (e)? 
   → If true but Condition 1 failed → Assign **P1**
3. **Check Condition 3**: 
   - Is urgent action requested (f)? 
   → If true but Conditions 1-2 failed → Assign **P2**
4. **Default**: 
   → Assign **P3** if no conditions met

## Cautions
- Assume deadline dates are valid unless explicitly disputed
- The phrase "follow usual schedule" negates urgent request (f)
- Workaround availability (c) only matters if a/b are false
- Executive sender (e) gets P2 only when no higher conditions apply

Current observations and environment feedback always override this skill.