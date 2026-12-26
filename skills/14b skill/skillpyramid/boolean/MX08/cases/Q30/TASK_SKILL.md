# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured hierarchy of conditions: service failure, business impact, workaround availability, deadlines, executive sender, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If P0 not met, check if urgent request (f) + deadline (d) or business impact (b) + deadline (d) → assign P1
3. If P1 not met, check if executive sender (e) or deadline (d) → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- **hierarchical-email-priority-evaluation-pattern**: Confirms evaluation must follow strict condition order (P0 > P1 > P2 > P3) with explicit urgency (f) and deadlines (d) only elevating priority when paired with other conditions.
- **MX-mx08-h06**: Demonstrates that urgent deadlines (d) + customer impact (b) + explicit request (f) override workaround availability (c) for higher priority.
- **MX-mx08-h18**: Highlights that blocked customer work (b) + no workaround (c) triggers P0 regardless of other factors.

## Execution Checklist
1. **Check for P0**:
   - Confirm service failure (a) is reported
   - Verify customer business impact (b) is confirmed
   - Ensure no workaround is available (c)
   - If all true → assign **P0**

2. **Check for P1** (only if P0 not met):
   - Confirm explicit urgent request (f) **and** deadline (d) stated
   - **OR** confirm business impact (b) **and** deadline (d) stated
   - If either condition true → assign **P1**

3. **Check for P2** (only if P0/P1 not met):
   - Confirm sender is executive (e) **or** deadline (d) stated
   - If true → assign **P2**

4. **Default to P3** if none of the above conditions are met

## Cautions
- Always evaluate conditions in strict order (P0 > P1 > P2 > P3)
- Deadlines (d) and executive status (e) alone do not trigger higher priorities unless paired with other conditions (e.g., f+d for P1, b+d for P1)
- Explicit urgency (f) must be explicitly stated to trigger P1 or P2
- Service failure (a) + business impact (b) + no workaround (c) always triggers P0 regardless of other factors

Current observations and environment feedback always override this skill.