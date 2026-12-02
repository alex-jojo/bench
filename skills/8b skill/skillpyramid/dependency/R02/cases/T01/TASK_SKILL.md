# Account Index Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` deliverable by attaching the account dictionary and executing the indexing operation, avoiding unnecessary expansions since the deliverable does not require grouped outputs.

## Possible Strategies
1. **Attach Dictionary**: Use `load_dictionary` to ensure the account dictionary is attached before indexing.
2. **Index Accounts**: Execute `index_accounts` to build the batch index linking source accounts to supplier record keys.
3. **Publish**: Finalize the deliverable by calling `publish` once the index is generated.

## Retrieved Lessons
- **Dictionary Prerequisite** (from `dependency-r02-r12`): `load_dictionary` must precede `index_accounts` to avoid irreversible failure.
- **Direct Indexing** (from `dependency-r02-r19`): Indexing can be performed directly on the base worksheet without expansion if the deliverable does not require grouped outputs.

## Execution Checklist
- **Check Dictionary Attachment**: Confirm `dictionary_attached` is available. If missing, call `load_dictionary` (1 call, 1 work unit).
- **Execute Indexing**: Call `index_accounts` to produce `account_index` (1 call, 1 work unit).
- **Publish Deliverable**: Call `publish` to submit the worksheet with `account_index` (1 call, 0 work units).

## Cautions
- **Irreversible Failure**: Missing `dictionary_attached` voids the candidate. Ensure `load_dictionary` is called before `index_accounts`.
- **Work Unit Limits**: This workflow uses 2 work units (1 for `load_dictionary`, 1 for `index_accounts`). Remaining calls: 3.
- **No Group Expansion**: Avoid unnecessary expansions like `expand_account` to conserve work units and simplify the workflow.

Current observations and environment feedback always override this skill.