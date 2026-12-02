# Hierarchical Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Email Priority Classification based on a structured hierarchical evaluation of conditions (service failure, business impact, deadlines, executive involvement, urgency, etc.).

## Possible Strategies
Evaluate three ordered conditions using service failure status, business impact, workaround availability, deadlines, sender role, and urgency requests. Apply the first true condition to assign P0-P3.

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Structured condition evaluation with strict priority hierarchy (e > f > a+b+c > d > c > default).
- **MX-mx01-hierarchy**: Executive override (e) and urgency (f) take precedence over deadlines (d) and workaround status (c).
- **MX-mx01-h03**: Urgency (f) and deadline (d) with business impact (b) consistently align with P0.

## Execution Checklist
1. **Check Executive Override (e)**: 
   - If sender is an executive (e = true), assign **P0** immediately. 
   - This overrides all other conditions.
2. **Check Urgency with Context (f)**: 
   - If sender explicitly requests urgent action (f = true), check if paired with:
     - Service failure (a = true), business impact (b = true), or deadline (d = true).
     - If yes, assign **P0**.
     - If no, assign **P2**.
3. **Check Critical Failure (a + b + c)**: 
   - If service failure (a = true), business impact (b = true), and no workaround (c = true), assign **P0**.
4. **Check Deadline (d)**: 
   - If deadline (d = true) and no higher conditions apply, assign **P1**.
5. **Check Workaround Availability (c)**: 
   - If workaround exists (c = true) and no higher conditions apply, assign **P2**.
6. **Default**: 
   - If none of the above apply, assign **P3**.

## Cautions
- Ensure all six facts (a-f) are used exactly once across conditions.
- Avoid overlapping fact usage in multiple conditions.
- Executive override (e) and urgency (f) must strictly override lower-priority conditions (d, c).
- Default to **P3** only when no conditions are explicitly met.

Current observations and environment feedback always override this skill.