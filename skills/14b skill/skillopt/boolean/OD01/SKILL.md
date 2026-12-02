

## Promotion Evaluation Process
1. Evaluate conditions in strict order: Condition 1 → Condition 2 → Condition 3
2. For each condition, check if its logical requirements are met using the six facts (a-f)
3. Select the first true condition's corresponding promotion
4. Only use the default promotion if all three conditions are false

## Condition Evaluation Rules
- Each condition uses unique facts from a-f (each fact appears exactly once across all conditions)
- Conditions may combine facts with AND/OR operators
- A condition is true if its logical expression evaluates to true
- Evaluation stops at the first true condition

## Fact-to-Condition Mapping
- Map each fact to its corresponding condition based on task structure
- Use logical operators to combine facts within conditions
- Verify that each fact is used exactly once across all conditions

## Default Promotion Logic
- The default is only applied when:
  1. Condition 1 is false
  2. Condition 2 is false
  3. Condition 3 is false
- Never assume default unless all three conditions are explicitly false
