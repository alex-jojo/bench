# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions derived from six binary facts (a-f) to select the first applicable promotion from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Map the six facts (a-f) to three distinct conditions using non-overlapping combinations.
2. Evaluate conditions in sequence, applying the first true condition.
3. If no conditions are true, apply the default "No promotion".

## Retrieved Lessons
- **promotion-rule-evaluation**: Conditions must use unique combinations of a-f facts, with all six facts used exactly once across conditions.
- **OD-od04-h18**: If an order is not the customer’s first (a=false), has no store-brand items (e=false), and lacks sufficient subtotal (d=false), default to "No promotion" unless a condition explicitly includes a with other untested facts.
- **OD-od04-h09**: If the customer is a Member (b=true) and the order was placed on a weekend (f=true), the promotion is "Free shipping" regardless of other conditions.

## Execution Checklist
1. **Map Facts to Conditions**:
   - Based on retrieved examples, likely conditions are:
     - Condition 1: `b AND f` (Member + weekend order)
     - Condition 2: `d AND NOT e` (Subtotal ≥200 + no store-brand items)
     - Condition 3: `a AND c` (First order + app channel)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: `b AND f` → `true AND true` = **true** (applies "Free shipping")
   - **Condition 2**: `d AND NOT e` → `false AND true` = **false**
   - **Condition 3**: `a AND c` → `false AND false` = **false**

3. **Select First True Condition**:
   - Condition 1 is true, so apply "Free shipping".

4. **Default if No Conditions Met**:
   - Not applicable here, as Condition 1 is true.

## Cautions
- The exact conditions are inferred from retrieved examples and may vary. Always verify against the current task's implicit condition structure.
- If conditions are structured differently (e.g., `a AND b`, `c AND e`, `d AND f`), the result could be "No promotion".
- Ensure that all six facts are used exactly once across conditions, as required by the task structure.

Current observations and environment feedback always override this skill.