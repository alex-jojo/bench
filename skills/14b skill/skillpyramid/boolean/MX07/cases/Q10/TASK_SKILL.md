# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating conditions for service failures, deadlines, executive involvement, business impact, and workarounds according to a predefined hierarchy.

## Possible Strategies
1. Evaluate conditions in strict sequence (P0 > P1 > P2 > P3)
2. Check for explicit urgency (f) and executive sender (e) first
3. Confirm business impact (b) and workaround availability (c) for lower priority tiers

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Sequential condition checks with precedence rules (P0 > P1 > P2 > P3)
- **priority-evaluation-framework**: Hierarchical condition checks for priority determination (e.g., P0 requires a+b+c+d, P1 requires e/d/f, etc.)
- **MX-mx07-h12**: Urgency markers (immediate action requests) and sender role evaluation (executive involvement may override lower conditions)

## Execution Checklist
1. **Check for P0**: 
   - Confirm all of a (service failure), b (business impact), c (no workaround), and d (deadline) are true
   - If true, assign P0

2. **Check for P1**:
   - Confirm any of e (executive sender), d (deadline), or f (urgent request) are true
   - If true, assign P1

3. **Check for P1 (Secondary)**:
   - Confirm both b (business impact) and c (no workaround) are true
   - If true, assign P1

4. **Check for P0 (Urgency Override)**:
   - Confirm f (urgent request) is true
   - If true, assign P0

5. **Check for P1 (Deadline/Workaround)**:
   - Confirm both c (no workaround) and d (deadline) are true
   - If true, assign P1

6. **Check for P1 (Business Impact)**:
   - Confirm b (business impact) is true
   - If true, assign P1

7. **Default to P3** if none of the above conditions are met

## Cautions
- Requires accurate parsing of email content for all six facts (a-f)
- Executive sender (e) may override lower-priority conditions
- Explicit urgency (f) takes precedence over implicit deadlines
- Workaround availability (c) and deadline presence (d) may influence lower priority tiers but are secondary to urgency and business impact
- MX-mx07-h12 suggests urgency (f) with business impact (b) may warrant P2, but this conflicts with framework's P1 assignment when e is true

Current observations and environment feedback always override this skill.