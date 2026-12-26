# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for an email based on predefined conditions in a specific order of evaluation.

## Possible Strategies
Check conditions in sequence: (1) service failure + business impact + no workaround → P0; (2) deadline + executive OR urgent request → P1; (3) urgent request → P2; default to P3.

## Retrieved Lessons
- **email-priority-evaluation-logic** provides explicit condition hierarchy: P0 requires all of a, b, c; P1 requires d with e or f; P2 requires f alone.
- **MX-mx11-h11** confirms that executive sender (e) is a critical factor but only affects condition 2 when combined with a deadline (d).
- **MX-mx11-h07** clarifies that "follow the usual schedule" explicitly negates urgent request (f), even for executives.

## Execution Checklist
1. **Check condition 1**: Is a (service failure) true? Is b (business impact) true? Is c (no workaround) true?  
   - If **all true**, assign **P0**.
   - If **any false**, proceed.

2. **Check condition 2**: Is d (deadline) true? Is e (executive sender) true? OR Is f (urgent request) true?  
   - If **(d AND e)** OR **(d AND f)** is true, assign **P1**.
   - If **only d is true** without e/f, **do not assign P1** (see MX-mx11-h11).

3. **Check condition 3**: Is f (urgent request) true?  
   - If **true**, assign **P2**.

4. **Default**: If all conditions are false, assign **P3**.

## Cautions
- **Strict evaluation order**: Earlier conditions override later ones.
- **Deadline alone is insufficient**: d must be combined with e or f to trigger P1.
- **Executive sender (e) is not sufficient alone**: e only affects P1 when paired with d or f.
- **"Follow usual schedule" explicitly negates f**: Even for executives, this phrase makes f false.

Current observations and environment feedback always override this skill.