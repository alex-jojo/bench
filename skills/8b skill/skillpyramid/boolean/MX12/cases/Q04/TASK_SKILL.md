# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, urgent requests, and sender role using the organization's policy hierarchy.

## Possible Strategies
1. Check if (service failure **and** customer impact) **or** no workaround exists (P0 condition)
2. If not, check for deadline **or** urgent request (P1 condition)
3. If not, check for executive sender (P2 condition)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **evaluate-condition-1**: Confirms P0 when (a AND b) OR c is true
- **mx-mx12-h20**: Overrides deadlines/urgency with P0 conditions
- **mx-mx12-h07**: Assigns P2 for executives/urgent requests when P0 conditions fail

## Execution Checklist
1. **Check P0 conditions**: 
   - Is service failure reported (a)? ✅ Yes
   - Is customer business affected (b)? ✅ Yes
   - Is workaround available (c)? ❌ No
   - **Result**: (a AND b) OR c → **P0 trigger**

2. **Verify P0 priority**: 
   - Service failure (a) and customer impact (b) are both true
   - No workaround (c) is false but not required for P0
   - **Assign P0** (highest priority)

3. **Check P1 conditions** (only if P0 not triggered): 
   - Deadline (d)? ❌ No
   - Urgent request (f)? ✅ Yes
   - **Would assign P1**, but P0 takes precedence

4. **Check P2 conditions** (only if P0/P1 not triggered): 
   - Executive sender (e)? ✅ Yes
   - **Would assign P2**, but P0 takes precedence

5. **Default to P3** if all conditions fail

## Cautions
- Prioritize conditions in exact order: P0 > P1 > P2 > P3
- Deadlines (d) and urgent requests (f) only override if P0 conditions fail
- Executive sender (e) only triggers P2 when no higher conditions apply
- Workaround availability (c) is only relevant for P0 conditions

Current observations and environment feedback always override this skill.