# Email Priority Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and urgency signals using a structured condition hierarchy.

## Possible Strategies
Evaluate conditions in order of priority: 
1. Check for explicit urgency (f) or deadline (d) 
2. Assess service failure (a) and customer impact (b) 
3. Consider executive sender (e) and workaround availability (c)

## Retrieved Lessons
- **Priority hierarchy**: Urgency (f) > Deadline (d) > No workaround (c) > Executive (e) > Customer impact (b) > Service failure (a)
- **Condition order**: (a AND NOT d) → P0; (e OR f) → P1; (b AND c) → P2; default P3
- **Urgency override**: Explicit urgent requests (f) always trigger P0, even with deadlines or service failures

## Execution Checklist
1. **Check for urgent request (f)**: 
   - Look for phrases like "urgent", "immediate action", or "act now"
   - If found → **P0**
2. **Check for deadline (d)**: 
   - Identify explicit timeframes or delivery requirements
   - If found → **P0**
3. **Check for service failure (a) and customer impact (b)**: 
   - Confirm system outages and business disruption
   - If both true → **P0**
4. **Check for executive sender (e)**: 
   - Verify sender role as executive
   - If true → **P1**
5. **Check for no workaround (c)**: 
   - Confirm lack of alternative solutions
   - If true → **P0**
6. **Default to P3**: 
   - If none of the above conditions apply

## Cautions
- **Urgency (f)** always overrides all other conditions
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent
- **Executive status (e)** only applies when higher-priority conditions are false
- **Customer impact (b)** and **service failures (a)** are tertiary considerations
- **P3** is the default only when no conditions are met

Current observations and environment feedback always override this skill.