# Email Priority Assignment via Hierarchical Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in the following strict order:
1. Executive sender (e) → P0
2. Service failure + business impact + no workaround (a AND b AND c) → P0
3. Business impact + deadline (b AND d) → P1
4. Deadline OR urgent request (d OR f) → P2
5. Default to P3 if all conditions are false

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Confirms the strict sequential evaluation of conditions (e → a+b+c → b+d → d/f) with P0 being highest priority.
- **MX-mx09-h20**: Clarifies that when a, b, and c are all true, P0 is assigned regardless of deadlines or sender role.
- **MX-mx09-h04**: Demonstrates that an explicit urgent request (f) triggers P2 unless higher-priority conditions are met.

## Execution Checklist
1. **Parse email content** to identify boolean facts:
   - a: Service failure? (Yes)
   - b: Business affected? (No)
   - c: No workaround? (Yes)
   - d: Deadline stated? (Yes)
   - e: Executive sender? (Yes)
   - f: Urgent request? (No)
2. **Evaluate conditions in strict order**:
   - **Condition 1**: e (executive sender) is true → Assign P0
   - If condition 1 is false, check condition 2: a AND b AND c → Not applicable (b is false)
   - If condition 2 is false, check condition 3: b AND d → Not applicable (b is false)
   - If condition 3 is false, check condition 4: d OR f → Not applicable (f is false, but d is true)
   - If all conditions are false, assign P3
3. **Final Priority**: P0 (due to condition 1 being true)

## Cautions
- Conditions must be evaluated in exact order (e → a+b+c → b+d → d/f)
- Default to P3 only when all conditions are false
- Priority levels are strictly determined by the first true condition in the evaluation sequence
- The presence of a deadline (d) or urgent request (f) alone does not override higher-priority conditions

Current observations and environment feedback always override this skill.