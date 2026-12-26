# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency using a structured hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign the correct priority (P0-P3).

## Possible Strategies
Evaluate the email against the six conditions in strict sequence, with the first true condition dictating the priority. If all conditions fail, apply the default priority (P3).

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Structured evaluation of six factual conditions (a-f) in order, with P0 > P1 > P2 > P3 precedence.
- **email-priority-hierarchical-evaluation-abstract**: Abstract framework confirms strict hierarchical evaluation of conditions (a-f) with P0 requiring (a ∧ b), P1 requiring (d ∧ f), and P2 requiring (e ∨ (b ∧ c) ∨ (d ∧ f)).
- **MX-mx06-h04**: Confirms that (d ∧ f) triggers P1 unless overridden, and clarifies that (¬a ∧ b) or (¬d ∧ f) may trigger P2 if conditions are met.
- **MX-mx06-h07**: Confirms P2 is assigned if e or f is true, even if d is also true.
- **MX-mx06-h10**: Confirms P0 requires (a ∧ d ∧ f) even if b is false.
- **MX-mx06-h06**: Clarifies P2 applies when a is true, b is false, and c is false, regardless of e or d.

## Execution Checklist
1. **Check for P0**: Is a (service failure) true AND b (business impact) true?  
   - If yes → Assign P0.
   - If no → Proceed to next condition.

2. **Check for P1**: Is d (deadline) true AND f (urgent request) true?  
   - If yes → Assign P1.
   - If no → Proceed to next condition.

3. **Check for P2**: Is e (executive sender) true OR (b (business impact) true AND c (no workaround) true) OR (d (deadline) true AND f (urgent request) true)?  
   - If yes → Assign P2.
   - If no → Proceed to default.

4. **Default (P3)**: If none of the above conditions are met → Assign P3.

## Cautions
- Conditions must be evaluated in strict sequence; earlier matches override later ones.
- The presence of f (urgent request) alone does not trigger P1 or P2 unless paired with d (deadline) or e (executive sender).
- The absence of a (service failure) or b (business impact) may disqualify higher-priority conditions even if other factors are present.
- Environment feedback may override inferred condition mappings if historical submissions indicate discrepancies.

Current observations and environment feedback always override this skill.