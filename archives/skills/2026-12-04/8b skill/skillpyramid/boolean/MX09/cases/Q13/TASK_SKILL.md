# Priority Assignment from Email Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority (P0-P3) by evaluating service failure, deadline, executive sender, and other conditions in strict order per organizational policy.

## Possible Strategies
1. Check for service failure (a), customer impact (b), or no workaround (c) first
2. If any of a/b/c are true → Assign **P0**
3. If not, check for deadline (d) or executive sender (e) → Assign **P1**
4. If not, check for explicit urgent request (f) → Assign **P2**
5. If none apply → Assign **P3** by default

## Retrieved Lessons
- **priority-assignment-conditions**: Use structured condition evaluation with strict ordering (a/b/c > d/e > f)
- **mx-mx09-h03**: Executives (e) or urgent requests (f) only elevate priority if a/b/c are absent
- **priority-p0-triggers**: Service failure (a) and no workaround (c) always trigger P0 regardless of other factors

## Execution Checklist
1. **Check Service Failure/Impact/Workaround**: 
   - Does the email report a service failure (a)? ✅ Yes
   - Is the customer's business affected (b)? ❌ No
   - Is there no workaround available (c)? ✅ Yes
   - **Result**: P0 triggered by a/c

2. **Check Deadline/Executive**: 
   - Is there a stated deadline (d)? ✅ November 10 by 09:00
   - Is the sender an executive (e)? ✅ Chief Operating Officer
   - **Result**: Conditions 1-2 already triggered P0

3. **Check Urgent Request**: 
   - Does the sender explicitly ask for urgent action (f)? ❌ "Follow usual schedule" negates urgent request

4. **Default**: 
   - All conditions evaluated → P0 selected as highest priority

## Cautions
- **Absolute Priority**: a/b/c always override d/e/f
- **Deadline Context**: Even with deadline (d), P0 remains if a/c apply
- **Executive Status**: Executive sender (e) does not elevate priority beyond P0 if a/c are present
- **Urgent Request**: "Follow usual schedule" explicitly negates f

Current observations and environment feedback always override this skill.