# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating six boolean facts in a strict hierarchical order.

## Possible Strategies
1. Check for P0: Service failure (a), business impact (b), and no workaround (c) all true.
2. Check for P1: Deadline (d) with executive sender (e) OR deadline (d) with urgent request (f).
3. Check for P2: Urgent request (f) alone.
4. Default to P3 if none apply.

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order** confirms strict evaluation order: P0 → P1 → P2 → P3.
- **Hierarchical-Email-Priority-Evaluation** verifies condition precedence and overrides.
- **MX-mx05-h04** shows (d ∧ e) → P1 even without urgent request (f).
- **MX-mx05-h05** clarifies that executive (e) + urgent (f) without deadline (d) or service failure (a) defaults to P3.
- **MX-mx05-h16** notes that a, b, c, e true but d and f false → P1, not P0.

## Execution Checklist
1. **Check P0**: Confirm if a (service failure), b (business impact), and c (no workaround) are all true.
   - *In this case: a = false (service normal), b = true (work blocked), c = false (workaround exists) → P0 not applicable.*
2. **Check P1**: Verify if (d ∧ e) or (d ∧ f) is true.
   - *d = false (no deadline), e = false (sender is Project Specialist, not executive), f = true (urgent request) → P1 not applicable.*
3. **Check P2**: Confirm if f (urgent request) is true.
   - *f = true → Assign P2.*
4. **Default to P3**: If none of the above apply, assign P3.

## Cautions
- **Strict condition order**: Earlier conditions override later ones.
- **Sender role interpretation**: "Executive" (e) may require explicit titles (e.g., COO, CTO); "Project Specialist" may not qualify.
- **Workaround availability**: A workaround (¬c) reduces urgency even if business is impacted (b).
- **Deadline ambiguity**: Any stated deadline (d) triggers P1 if paired with e or f, regardless of proximity.

Current observations and environment feedback always override this skill.