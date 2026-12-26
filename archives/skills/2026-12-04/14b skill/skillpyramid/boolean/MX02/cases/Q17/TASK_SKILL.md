# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority levels (P0-P3) based on organizational rules that prioritize service failures, executive involvement, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in a strict sequence: 
1. Check if service failure (a) and business impact (b) → P0
2. Check if deadline (d) and executive sender (e) → P1
3. Check if urgent request (f) → P2
Default to P3 if all conditions are false.

## Retrieved Lessons
- **email-priority-condition-evaluation**: Structured evaluation of six conditions (a-f) for priority determination. Conditions must be evaluated in strict sequence, with P3 as the fallback when no conditions apply.
- **email-priority-evaluation-framework**: Hierarchical evaluation framework that emphasizes condition order and subskill composition for specific rule combinations.
- **MX-mx02-h10**: Deadline (d) and executive sender (e) combination triggers P1, even without service failure or urgency request.

## Execution Checklist
1. **Check service failure (a) and business impact (b):** 
   - If both are true, assign P0.
   - If either is false, proceed.
2. **Check deadline (d) and executive sender (e):**
   - If both are true, assign P1.
   - If either is false, proceed.
3. **Check urgent request (f):**
   - If true, assign P2.
   - If false, proceed.
4. **Default to P3** if none of the above conditions are met.

## Cautions
- Conditions must be evaluated in strict sequence; higher-priority conditions override lower ones.
- Urgent request (f) must be explicitly stated (e.g., "urgent action required") to trigger P2.
- Executive sender (e) alone does not justify P1 without a stated deadline (d).
- Workaround availability (c) only affects P0/P1 when combined with service failure (a) and business impact (b).

Current observations and environment feedback always override this skill.