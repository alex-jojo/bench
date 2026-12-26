# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in this strict sequence:
1. Check if sender is an executive (e) → P0
2. Check if service failure (a) AND business impact (b) AND no workaround (c) → P0
3. Check if business impact (b) AND deadline (d) → P1
4. Check if deadline (d) OR urgent request (f) → P2
5. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Provides the core condition evaluation framework with strict sequential logic
- **MX-mx09-h04**: Confirms urgent request (f) alone maps to P2 when higher conditions fail
- **MX-mx09-h20**: Emphasizes a+b+c combination triggers P0 regardless of other factors

## Execution Checklist
1. **Extract Facts**: Identify which of the six boolean facts (a-f) are true from the email
   - a: Service failure (confirmed in email)
   - b: Business affected (explicitly stated as "unaffected")
   - c: No workaround (explicitly confirmed)
   - d: Deadline stated (10/10 09:00)
   - e: Executive sender (Project Specialist ≠ Executive)
   - f: Urgent request (explicit "This is urgent. Please act immediately")

2. **Condition Evaluation**:
   - Condition 1: e = false → skip
   - Condition 2: a=true, b=false, c=true → false (requires all three)
   - Condition 3: b=false, d=true → false (requires both)
   - Condition 4: d=true OR f=true → true → assign P2

3. **Final Decision**: 
   - First true condition is d/f → assign P2
   - No higher-priority conditions were met

## Cautions
- Must evaluate conditions in strict sequence
- Deadline (d) must be explicitly stated (not implied)
- Urgent request (f) requires explicit language like "urgent" or "immediately"
- Executive sender (e) must be verified through role/position, not just name
- Default to P3 only when all conditions are false

Current observations and environment feedback always override this skill.