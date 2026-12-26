

## Prerequisite Verification
Always inspect available_outputs before executing operations. For example, `map_lines` requires `source_rows` and `account_index`, while `aggregate` requires `mapped_rows`. Missing prerequisites void the candidate.

## Operation Sequencing
Follow dependencies: expansions → indexing → mapping → aggregation. Never apply `aggregate` without `map_lines`, or `map_lines` without `source_rows` and `account_index`. Use inspection to track progress.

## Group Expansion Strategy
Always expand outermost groups (store → period → account) sequentially to access nested data structures. This creates the necessary hierarchy for subsequent operations like mapping and aggregation.

## Output Availability & Deliverable Focus
Before acting, verify if required outputs exist in starting_stock. Skip redundant steps. Identify the required deliverable output and prioritize operations that directly contribute to it.
