# Evaluate Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label (\"Double points\", \"CNY 20 off\", \"Free shipping\", or \"No promotion\") based on order attributes using a standardized condition evaluation sequence.

## Possible Strategies
Evaluate conditions in priority order: 
1. First-order member status (a AND b)
2. Subtotal ≥200 with store-brand item (d AND e)
3. Weekend app-order (f AND c)
Default to \"No promotion\" if all conditions fail.

## Retrieved Lessons
- **od-od09-h06**: Priority evaluation sequence must follow a AND b > d AND e > f AND c
- **evaluate-promotion-conditions**: Conditions must be checked in strict priority order with no overrides
- **od-od09-h12**: \"No promotion\" applies when membership (b) is true but d and e are false

## Execution Checklist
1. Check if a (first order) AND b (member) are both true → apply \"Double points\"
2. If not, check if d (subtotal ≥200) AND e (store-brand item) are both true → apply \"Free shipping\"
3. If not, check if f (weekend) AND c (app-order) are both true → apply \"CNY 20 off\"
4. If none apply, default to \"No promotion\"

## Cautions
- Must strictly follow the condition evaluation order (a AND b > d AND e > f AND c)
- \"Regular customer\" explicitly makes membership status (b) false
- Cannot assume command syntax from retrieved skills - only use the evaluation logic

Current observations and environment feedback always override this skill.