# Account Index Materialization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys through dictionary loading and index tool application.

## Possible Strategies
1. Load the account dictionary to establish mapping references.
2. Apply the index_accounts tool to create the required account_index output.
3. Publish the worksheet once the account_index is validated.

## Retrieved Lessons
- **dictionary_attached** must be loaded before indexing operations can succeed.
- **index_accounts** directly produces the required deliverable when applied to the base worksheet.
- Publication is conditional on the presence of the account_index output.

## Execution Checklist
- [ ] Load the account dictionary using `load_dictionary` (required prerequisite for indexing).
- [ ] Apply `index_accounts` to generate the account_index output.
- [ ] Verify the presence of `account_index` in the worksheet.
- [ ] Use `publish` to submit the worksheet when the deliverable is complete.

## Cautions
- Do not reapply `load_dictionary` or `index_accounts` after they've been used, as this voids the candidate.
- Ensure the dictionary is fully attached before initiating indexing.
- Publication is irreversible and occurs only when all required outputs (account_index) are present.
- Work units are limited, so prioritize operations that directly contribute to the deliverable.