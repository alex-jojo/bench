

## Prerequisite Validation
Always use `inspect` to verify required inputs are available in available_outputs before executing operations. For expansions, confirm prerequisites like account_index and dictionary_attached are present. Never apply operations with missing prerequisites as this voids the candidate.

## Operation Sequencing
Follow dependency chains: load_dictionary and index_accounts → expansions (expand_account → expand_period → expand_store) → map_lines → aggregate. Never execute aggregation before mapping or expansions before their prerequisites are satisfied.

## Publishing Efficiency
Publish immediately when the required output is available on the worksheet. This completes the task with minimal calls and avoids unnecessary operations.

## Operation Relevance
Only execute operations that directly contribute to the required_output. For example, skip aggregation if mapped_rows are not needed, and avoid redundant expansions.
