# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by expanding the account group and applying the indexing operation to link source accounts to supplier record keys.

## Possible Strategies
1. Expand the account group to produce `account_expanded` using `expand_account`.
2. Apply `index_accounts` to create the required `account_index` output.
3. Publish the final result once the `account_index` is complete.

## Retrieved Lessons
- **dependency-r09-r09**: Account indexing requires expanding the account group first.
- **dependency-r09-r03**: Use `expand_account` directly to generate `account_expanded` when the account group is the outermost remaining group.
- **dependency-r09-r18**: Ensure the `account_expanded` output is explicitly generated before indexing.

## Execution Checklist
1. **Inspect** the worksheet to confirm `account_expanded` is missing (initially missing per observation).
2. **Expand account group**: Apply `expand_account` to generate `account_expanded` (costs 1 call, 1 work unit).
3. **Verify** `account_expanded` appears in `available_outputs` after expansion.
4. **Index accounts**: Apply `index_accounts` to produce `account_index` (costs 1 call, 1 work unit).
5. **Publish** the worksheet when `account_index` is complete (costs 0 work units).

## Cautions
- The account group must be the outermost remaining group before expansion.
- Do not reuse `expand_account` after it has been applied.
- Ensure sufficient work units (minimum 2) to perform both expansion and indexing.
- Monitor remaining calls (maximum 4 allowed) to avoid exceeding limits.
- This skill assumes no additional prerequisites like `load_dictionary` are required for indexing.

Current observations and environment feedback always override this skill.