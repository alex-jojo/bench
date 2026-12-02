# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the worksheet's preloaded dictionary and index_accounts tool.

## Possible Strategies
1. Confirm the dictionary is attached (already present in starting stock).
2. Apply index_accounts to generate account_index.
3. Publish once account_index is produced.

## Retrieved Lessons
- **dependency-r10-r04**: index_accounts directly produces account_index when dictionary_attached is available, eliminating need for expansions or mappings.
- **sequential-group-expansion-mapping**: indexing is core to the workflow, but expansions are redundant here due to preloaded resources.

## Execution Checklist
- **Check**: dictionary_attached is present (confirmed via initial observation).
- **Action**: Execute index_accounts to generate account_index.
- **Verify**: account_index appears in available_outputs.
- **Action**: Publish the worksheet to submit the deliverable.

## Cautions
- Avoid reapplying index_accounts if already executed (perows single-use rule).
- Ensure no other operations (e.g., expansions) are performed unnecessarily.
- Publication is valid only when account_index is explicitly present.