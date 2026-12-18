# Map Lines with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` for reporting-line detail by expanding the account group, loading the account dictionary, indexing source accounts, and mapping original postings to reporting lines.

## Possible Strategies
1. Expand the missing `account_expanded` group using `expand_account`.
2. Load the account dictionary with `load_dictionary` to attach the dictionary.
3. Index source accounts using `index_accounts` to link accounts to supplier keys.
4. Map original postings to reporting lines using `map_lines` with the indexed accounts.
5. Publish the worksheet once `mapped_rows` is complete.

## Retrieved Lessons
- **Expand Group First**: Use `expand_account` to ensure `account_expanded` is available before indexing (replaces `expand-group-and-publish` to avoid premature publication).
- **Dictionary Attachment**: Load the dictionary (`load_dictionary`) as a prerequisite for mapping.
- **Index Before Mapping**: `index_accounts` is required to create the linkage between source accounts and supplier records.
- **Single-Use Processing**: Ensure no duplicate operations are performed, as they void the candidate.

## Execution Checklist
1. **Check for `account_expanded`**:
   - If missing, execute `expand_account` to generate it.
   - Verify `account_expanded` appears in `available_outputs` via `inspect`.

2. **Load Dictionary**:
   - Execute `load_dictionary` to attach the account dictionary.
   - Confirm `dictionary_attached` is in `available_outputs` via `inspect`.

3. **Index Accounts**:
   - Run `index_accounts` to create `account_index`.
   - Validate `account_index` exists in `available_outputs` via `inspect`.

4. **Map Lines**:
   - Apply `map_lines` to assign reporting lines to original postings.
   - Ensure `mapped_rows` is generated and appears in `available_outputs` via `inspect`.

5. **Publish**:
   - Confirm `mapped_rows` is complete and all prerequisites are met.
   - Use `publish` to submit the worksheet for delivery.

## Cautions
- **No Premature Publication**: Avoid using `expand-group-and-publish` for account expansion, as it ends the order immediately.
- **Prerequisite Checks**: Always verify outputs like `account_expanded`, `dictionary_attached`, and `account_index` via `inspect` before proceeding.
- **Single-Use Constraints**: Reusing operations (e.g., `expand_account`) after they’ve been performed voids the candidate.
- **Work Unit Limits**: Ensure remaining work units (`work_units`: 4) are sufficient for all steps before execution.

Current observations and environment feedback always override this skill.