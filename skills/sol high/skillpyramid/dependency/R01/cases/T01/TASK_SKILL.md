# Deliver a Supplied-Batch Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish a worksheet containing `account_index`, which links each source account code to its supplier record key. Preserve the sole release candidate and stay within both the call and work-unit budgets.

## Possible Strategies
Work backward from `account_index`. If it is already available, publish without further processing. Otherwise, `index_accounts` is its named producer. Use it directly when the current state is known to satisfy its prerequisites; otherwise, perform only the confirmed missing preparation. The list of initially missing outputs is not a checklist.

## Retrieved Lessons
- The worksheet dependency-planning skill uses `starting_stock` and each receipt’s `available_outputs` to avoid duplicating supplier or order work. An empty order history does not mean the supplier did no processing.
- In the retrieved index case, the supplier had already opened the period and store groups. The reported two-call minimum supports indexing and publishing without opening the account group or separately exposing `source_rows` in that state. It does not establish whether indexing requires either supplied expansion or whether the base worksheet alone suffices.
- The group-handoff cases show why expansion order matters when expansion is actually needed: only the outermost remaining group may be opened. They do not establish that indexing requires an expansion.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and any newer receipt. The supplied order starts with only `base_worksheet`, two work units, and four calls. The base worksheet contains the supplier’s batch, but the tool description does not state the full indexing prerequisites.
2. Reserve one call for `publish`. If the index is missing, reserve one call and one work unit for `index_accounts`. At the supplied budget, at most one additional processing operation can fit. If the index is already present, skip indexing.
3. Determine whether the current worksheet satisfies the indexing prerequisites. If the base-only state is established as sufficient, `index_accounts` followed by `publish` is the two-call route. If a missing prerequisite is established, perform only its legal producer and check the receipt before indexing. If that producer is an expansion, confirm the required group is the outermost remaining one. Use `inspect` only if it can resolve an uncertainty that changes the next action; do not spend a call merely to reconfirm the stated stock.
4. After indexing, check that the latest receipt lists `account_index` in `available_outputs`. Once it is present, call `publish` without further processing and confirm acceptance from the terminal result, such as `terminal.task_success: true` when reported.

## Cautions
Do not infer a prerequisite solely from a missing output, a previous batch’s group layout, or the available budget. In particular, do not assume that an attached dictionary, exposed source rows, or opened groups are needed for the index. Never test an uncertain prerequisite with a processing call: an invalid call or a repeated operation can permanently void the candidate. Every attempted action costs a call, including inspection; publication is terminal.

Current observations and environment feedback always override this skill.