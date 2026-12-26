

## Operation Sequencing
Follow the processing pipeline: 1) Expand groups (expand_store/expand_period/expand_account), 2) Index accounts (index_accounts), 3) Map lines (map_lines), 4) Aggregate. Only proceed to later steps after confirming prerequisites are met in available_outputs. Select tools based on required outputs (e.g., use expand_period for period_expanded).

## Output-Driven Processing
Always identify the required deliverable first, then apply the single tool that directly produces it (e.g., use `index_accounts` for `account_index`, `aggregate` for `store_totals`).

## Prerequisite Verification
Always check `available_outputs` first to confirm required deliverables are already present before taking any action. This avoids unnecessary processing and candidate voids. Use the inspect tool to verify dependencies match tool requirements (e.g., expand_period requires period groups to be exposed).

## Failure Prevention Protocol
If an operation fails with candidate_void, immediately inspect the worksheet to identify missing prerequisites. Avoid redundant processing by skipping operations whose inputs/outputs are already in available_outputs. Reuse existing outputs to meet deliverables directly.
