# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence.

## Possible Strategies
Evaluate conditions in strict hierarchy:
1. **P0**: If (a AND b) is true (service failure AND business impact)
2. **P1**: If (c AND d) is true (no workaround AND deadline)
3. **P2**: If (d OR f) is true (deadline OR urgent request)
4. **Default P3**: If none apply

## Retrieved Lessons
- **hierarchical-priority-evaluation-framework**: Confirms P0 is highest when both service failure (a) and business impact (b) are true.
- **MX-mx06-h15**: Demonstrates that (b AND c) → P1, but this case has c = false (workaround available).
- **MX-mx06-h03**: Shows urgency (f) triggers P2 when lower conditions fail, but P0 takes precedence here.

## Execution Checklist
1. **Check for P0**: 
   - Confirm service failure (a) and business impact (b) are both true.
   - In this case: a = true (service failure), b = true (work blocked) → Assign **P0**.
2. **If P0 not met**, check for P1:
   - Confirm no workaround (c) and deadline (d) are both true.
   - Here: c = false (workaround exists) → Skip.
3. **If P1 not met**, check for P2:
   - Confirm deadline (d) OR urgent request (f) is true.
   - Here: d = true (Nov 10 deadline), f = true (urgent request) → Would trigger P2 **if** P0 failed.
4. **Default to P3** if all conditions fail.

## Cautions
- **Strict Condition Order**: P0 must be evaluated first; even if d/f are true, P0 takes precedence if applicable.
- **Workaround Availability**: c = false (workaround exists) rules out P1.
- **Executive Sender (e)**: Not applicable here (sender is Project Specialist, not executive), so e does not modify conditions.

Current observations and environment feedback always override this skill.