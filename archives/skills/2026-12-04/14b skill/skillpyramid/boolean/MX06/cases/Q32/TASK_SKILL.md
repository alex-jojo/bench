# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating six factual conditions in strict hierarchical order.

## Possible Strategies
Evaluate conditions in sequence: 
1. **P0**: Service failure (a) AND business impact (b) 
2. **P1**: Deadline (d) AND urgent request (f) 
3. **P2**: Executive sender (e) OR (business impact (b) AND no workaround (c)) OR (deadline (d) AND urgent request (f)) 
4. **P3**: Default if no conditions match

## Retrieved Lessons
- **email-priority-hierarchical-evaluation-abstract**: Conditions must be evaluated in strict sequence, with earlier matches overriding later ones.
- **email-priority-hierarchical-evaluation**: P1 takes precedence over P2 when deadline (d) and urgent request (f) are both true.
- **MX-mx06-h04**: When d and f are true but a is false, P1 may be correct unless executive status (e) or workaround (c) alters the evaluation.

## Execution Checklist
1. **Check P0**: Is service failure (a) true AND business impact (b) true?  
   - If yes → Assign P0  
   - If no → Proceed to P1

2. **Check P1**: Is deadline (d) true AND urgent request (f) true?  
   - If yes → Assign P1  
   - If no → Proceed to P2

3. **Check P2**: Is executive sender (e) true OR (business impact (b) AND no workaround (c)) OR (deadline (d) AND urgent request (f))?  
   - If yes → Assign P2  
   - If no → Assign P3

4. **Default to P3**: If none of the above conditions are met.

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across conditions.
- Executive status (e) and urgent request (f) combinations may influence P2 but do not override P0/P1.
- Workaround availability (c) affects business impact (b) evaluation for P2.
- If P1 is triggered, it overrides P2 even if e is true.

Current observations and environment feedback always override this skill.