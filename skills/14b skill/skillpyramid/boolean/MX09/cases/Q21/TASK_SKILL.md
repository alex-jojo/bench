# Email Priority Assignment via Hierarchical Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in this strict sequence:
1. Executive sender (e) → P0
2. Service failure + business impact + no workaround (a AND b AND c) → P0
3. Business impact + deadline (b AND d) → P1
4. Deadline OR urgent request (d OR f) → P2
5. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Conditions must be evaluated in strict sequence with the first true condition determining priority.
- **MX-mx09-h20**: Executive sender (e) alone does not override the a/b/c condition combination, but when e is true, it triggers P0 regardless of other factors.
- **MX-mx09-h04**: Urgent request (f) alone maps to P2 unless higher-priority conditions are met.
- **MX-mx09-h05**: Service failure (a) + deadline (d) combination triggers P0 even without business impact.
- **MX-mx09-h11**: When e is true but f is false, and other critical conditions (a, b, c, d) are not all met, priority may default to P3.

## Execution Checklist
1. **Identify boolean facts**:
   - a: Service failure? (False in this case)
   - b: Customer's business affected? (True)
   - c: No workaround available? (False)
   - d: Deadline stated? (False)
   - e: Sender is executive? (True)
   - f: Urgent action requested? (False)

2. **Evaluate conditions in order**:
   - Condition 1: e (executive sender) → True → Assign P0
   - If condition 1 is false, check condition 2: a AND b AND c → False
   - If condition 2 is false, check condition 3: b AND d → False
   - If condition 3 is false, check condition 4: d OR f → False
   - If all conditions false, assign P3

3. **Assign priority**:
   - First true condition determines priority (P0 in this case)

## Cautions
- Conditions must be evaluated in strict sequence; parallel evaluation is invalid.
- Executive sender (e) alone triggers P0 regardless of other factors.
- A workaround being available (c = false) negates the a/b/c combination.
- The sender's instruction to "follow the usual schedule" explicitly negates urgency (f = false).
- Default to P3 only when all conditions are false.

Current observations and environment feedback always override this skill.