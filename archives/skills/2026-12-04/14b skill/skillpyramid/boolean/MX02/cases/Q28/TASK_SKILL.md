# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined email conditions in a specific order to assign a priority level (P0-P3) based on organizational rules.

## Possible Strategies
1. Evaluate conditions in the following order:
   a. Check if service failure (a) and business impact (b) with no workaround (c) → P0
   b. Check if deadline (d) and executive sender (e) → P0
   c. Check if deadline (d) and urgent request (f) → P0
   d. Check if executive sender (e) and urgent request (f) → P0
   e. Check if service failure (a) and deadline (d) → P0
   f. Check if service failure (a) and business impact (b) → P1
   g. Check if urgent request (f) or no workaround (c) → P2
   h. Check if deadline (d) or executive sender (e) → P1
   i. Check if service failure (a) → P1
   j. Check if business impact (b) → P1
   k. Default to P3 if all conditions fail

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Strategy for evaluating six conditions in priority hierarchy
- From `MX-mx02-h15`: Service failure (a) and deadline (d) trigger P0 even if business is unaffected
- From `MX-mx02-h20`: Urgent request (f) or no workaround (c) should trigger P2 unless higher conditions are met

## Execution Checklist
1. Extract facts from email content:
   - a = service failure
   - b = business impact
   - c = no workaround
   - d = deadline stated
   - e = sender is executive
   - f = urgent request

2. Evaluate conditions in strict sequence:
   - If a AND b AND c → P0
   - If d AND e → P0
   - If d AND f → P0
   - If e AND f → P0
   - If a AND d → P0
   - If a AND b → P1
   - If f OR c → P2
   - If d OR e → P1
   - If a → P1
   - If b → P1
   - Default to P3

## Cautions
- Conditions must be evaluated in strict sequence
- No condition can override a previously evaluated true condition
- Default priority (P3) only applies when all conditions are false
- Sender role (e) must be explicitly "executive" to trigger higher priority
- Urgent request (f) requires explicit wording like "urgent" or "immediate action"

Current observations and environment feedback always override this skill.