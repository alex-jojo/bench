

## Rule Table

| Button | Relationship | Operation | Target Track |
|--------|--------------|-----------|--------------|
| K1     | direct       | remove    | AB           |
| K1     | indirect     | add       | AB           |
| K1     | disconnected | add       | AB           |
| K2     | direct       | remove    | CD           |
| K2     | disconnected | add       | BD           |
| K3     | direct       | remove    | BE           |
| K3     | disconnected | add       | AE           |

## Rule: Track Addition Constraint
Only add tracks explicitly required by the goal. Avoid adding tracks not in the goal.
