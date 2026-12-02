# Promotion Evaluation Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions using six binary facts to determine the first applicable promotion from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
Evaluate conditions in sequence using the following structure:
1. Check if the order includes a store-brand item (`e`) → "CNY 20 off"
2. Check if subtotal ≥ CNY 200 (`d`) AND weekend order (`f`) → "Free shipping"
3. Check if (member status `b` OR app order `c`) AND subtotal ≥ CNY 200 (`d`) → "CNY 20 off"
4. If all conditions false, apply default "No promotion"

## Retrieved Lessons
- **sequential-promotion-evaluation**: Confirms ordered condition evaluation is critical; each condition must be a distinct logical combination of facts.
- **OD-od01-h13**: Confirms `c AND d` triggers "CNY 20 off", but only if not overridden by higher-priority conditions.
- **OD-od01-h17**: Confirms `b AND d` also triggers "CNY 20 off", suggesting multiple conditions may map to the same promotion.

## Execution Checklist
1. **Check condition 1**: Is `e` (store-brand item) true? If yes → apply "CNY 20 off".
2. **If false**, check condition 2: Are `d` (subtotal ≥ 200) AND `f` (weekend) true? If yes → apply "Free shipping".
3. **If false**, check condition 3: Is `(b OR c)` (member or app) AND `d` (subtotal ≥ 200) true? If yes → apply "CNY 20 off".
4. **If all false**, apply "No promotion" as default.

## Cautions
- Ensure evaluation order strictly follows the sequence (e → d+f → b/c+d).
- Each of the six facts (a-f) must be used exactly once across conditions.
- Do not assume `c` (app) affects conditions unless explicitly tied to a rule.
- Historical feedback may only rule out labels, not confirm them definitively.

Current observations and environment feedback always override this skill.