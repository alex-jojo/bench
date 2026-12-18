# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, executive senders, and urgent requests using organizational policy.

## Possible Strategies
1. Check for service failure (a) - assign P0 if true
2. Evaluate (b ∧ c) ∨ d - assign P1 if true
3. Check e ∨ f - assign P2 if true
4. Default to P3 if all conditions are false

## Retrieved Lessons
- Use condition-evaluation-priority skill for core logic
- Override to P1 when both deadline (d) and urgent request (f) are true
- Prioritize service failures (a) over all other factors

## Execution Checklist
- Check if service failure (a) is reported: False
- Evaluate (b ∧ c) ∨ d: (True ∧ False) ∨ True → True
- Check e ∨ f: True ∨ False → True (but condition 2 already met)
- Default to P3: False

## Cautions
- Assumes email content accurately reflects service status and business impact
- May misclassify if deadline is ambiguous or sender role is unclear
- Follows strict condition evaluation order (a → (b ∧ c) ∨ d → e ∨ f)

Current observations and environment feedback always override this skill.