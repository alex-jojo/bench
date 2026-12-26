

## Priority Assignment Rules

- **P0**: Assign when the sender explicitly requests urgent action (f is true)
- **P1**: Assign when both deadline (d) is present and customer business is affected (b is true)
- **P2**: Assign when deadline (d) is present and no workaround (c) exists
- **P3**: Default when none of the above conditions are met

## Condition Evaluation Protocol
Always evaluate conditions in the specified order. For each condition, check if its logical expression (using AND/OR) is satisfied by the email's facts. Use the first true condition to determine the label.

## Fact Combination Rules
When evaluating a condition with multiple facts:
1. Resolve AND operations before OR operations
2. Group expressions with parentheses if needed
3. A condition is true if its logical expression evaluates to true based on the email's facts

## Default Priority Handling
If all three conditions are false, apply the default priority (P3) as specified in the task structure. Do not assume alternative default values unless explicitly stated.
