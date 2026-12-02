

## Promotion Evaluation Process
1. Evaluate conditions in strict order: Condition 1 → Condition 2 → Condition 3
2. For each condition, check if all required facts are true
3. Select the first true condition and apply its mapped promotion
4. If all conditions are false, apply the default promotion

## Condition-Promotion Mapping Rules
- Condition 1 (first order) → Double points
- Condition 2 (Member status) → CNY 20 off
- Condition 3 (App order) → Free shipping
- Default → No promotion

## Fact Mapping
- CNY 200+ subtotal = fact d
- First order = fact a
- Weekend order = fact f
- Membership status = fact b
- App-based purchase = fact c
- Store-brand item = fact e
- All facts are mutually exclusive across conditions

## Validate Against All Facts
Cross-check all six facts (a-f) against the order data. Use this to determine which conditions are true and in what order they apply.
