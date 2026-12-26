# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions and a default, mapping facts to labels based on retrieved insights.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check the three conditions sequentially. The first true condition determines the promotion.
2. **Map Facts to Labels**: Use retrieved insights to associate conditions with labels (e.g., store-brand items → "CNY 20 off", weekends → "Free shipping").
3. **Default to No Promotion**: If all conditions are false, select "No promotion".

## Retrieved Lessons
- **Condition Prioritization**: Conditions are evaluated in sequence (e.g., `(a AND b)` → `(c OR d)` → `(e AND f)`).
- **Label Mapping**: 
  - `e` (store-brand item) may trigger "CNY 20 off".
  - `f` (Saturday) may trigger "Free shipping".
  - `a` (first order) may trigger "Double points".
- **Feedback Handling**: Incorrect labels (e.g., "No promotion") rule out options but do not confirm the exact mapping.

## Execution Checklist
1. **Check Condition 1**: `(a AND b)` (first order and member).  
   - **Result**: `a` is false (prior orders = 2), so condition 1 is false.
2. **Check Condition 2**: `(c OR d)` (app or subtotal ≥ CNY 200).  
   - **Result**: `c` is false (website), `d` is false (subtotal = 86), so condition 2 is false.
3. **Check Condition 3**: `(e AND f)` (store-brand item and Saturday).  
   - **Result**: `e` is true (store-brand item), `f` is true (Saturday), so condition 3 is true.
4. **Map Condition 3 to Label**:  
   - Since `e` and `f` are true, and "Double points" was ruled out, the promotion is either "CNY 20 off" (linked to `e`) or "Free shipping" (linked to `f`).  
   - Based on retrieved insights, **"CNY 20 off"** is the most likely label for store-brand items.

## Cautions
- **Ambiguity in Mapping**: Condition-to-label mappings are not explicitly defined, requiring inference from feedback.
- **Feedback Limitations**: Incorrect labels (e.g., "No promotion") only rule out options, not confirm the correct one.
- **Condition Order**: Ensure conditions are evaluated in the correct sequence to avoid misapplication.

Current observations and environment feedback always override this skill.