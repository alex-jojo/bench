# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender urgency.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) combination or no workaround (c) for P0
2. Identify explicit deadlines (d) for P1
3. Detect executive sender (e) or urgent requests (f) for P2
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **Condition 1 priority**: Service failure (a) with customer impact (b) or no workaround (c) triggers P0
- **Condition 2 priority**: Explicit deadlines (d) trigger P1 regardless of other factors
- **Condition 3 priority**: Executive sender (e) or urgent requests (f) trigger P2
- **Default behavior**: P3 is assigned when all conditions (a, b, c, d, e, f) are false

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**
2. **Check customer impact (b)**: "customer's work is proceeding normally" → **False**
3. **Check no workaround (c)**: "workaround is available" → **False**
4. **Check deadline (d)**: "no delivery date or completion deadline" → **False**
5. **Check executive sender (e)**: "Project Specialist" → **False**
6. **Check urgent request (f)**: "follow the usual schedule" → **False**
7. **Assign priority**: 
   - Condition 1: (a AND b) OR c → (True AND False) OR False → **False**
   - Condition 2: d → **False**
   - Condition 3: e OR f → **False**
   - **Default to P3**

## Cautions
- Avoid assuming customer impact (b) unless explicitly stated
- Deadline (d) overrides service failure (a) if both apply
- Executive sender (e) or urgent request (f) take precedence over other conditions
- Always verify all six facts (a-f) before defaulting to P3

Current observations and environment feedback always override this skill.