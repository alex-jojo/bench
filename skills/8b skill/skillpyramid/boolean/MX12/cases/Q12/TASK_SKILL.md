# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workarounds, deadlines, and sender urgency under organizational policy.

## Possible Strategies
1. Check for P0 conditions first: (service failure + customer impact) OR no workaround
2. If P0 not triggered, evaluate urgency based on deadline, executive sender, or explicit request
3. Default to P3 if no conditions apply

## Retrieved Lessons
- Use evaluate-condition-1 for P0 checks: (a AND b) OR c
- Prioritize P0 over deadlines/urgency (from mx-mx12-h20)
- Handle executive urgency as P2 trigger if P0 conditions fail (from mx-mx12-h19)

## Execution Checklist
1. **Check P0 conditions**: 
   - Is there a service failure (a)? ✅ Yes
   - Is customer business affected (b)? ❌ No
   - Is there no workaround (c)? ✅ Yes
   - **P0 trigger**: (a AND b) is false, but c is true → P0 applies

2. **Verify overrides**: 
   - Deadline (d) exists (November 10, 09:00) → ❌ Does not override P0
   - Sender is executive (e) → ✅ Yes, but P0 already triggered
   - Explicit urgent request (f) → ✅ Yes, but P0 already triggered

3. **Final Decision**: 
   - P0 is assigned due to no workaround (c) being true
   - No higher-priority conditions override this

## Cautions
- Always evaluate P0 conditions first in priority hierarchy
- Deadline/urgency only override if higher-priority conditions are false
- Executive sender (e) and urgent request (f) are secondary factors

Current observations and environment feedback always override this skill.