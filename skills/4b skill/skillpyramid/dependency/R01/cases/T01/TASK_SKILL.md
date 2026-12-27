# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking each source account code to its supplier record key by attaching the account dictionary and applying the index_accounts tool.

## Possible Strategies
1. **Attach the account dictionary** using `load_dictionary` to ensure the index tool has necessary data.
2. **Expand the account group** with `expand_account` to materialize account codes.
3. **Apply index_accounts** to generate the required `account_index` output.
4. **Publish** the worksheet once the deliverable is complete.

## Retrieved Lessons
- **load_dictionary**: Essential to attach the account dictionary before indexing.
- **index_accounts**: Directly produces the required `account_index` when prerequisites are met.
- **publish**: Validates the worksheet meets deliverable criteria.

## Execution Checklist
1. **Load the account dictionary** (`load_dictionary`) to attach the supplier's account dictionary.
2. **Expand the account group** (`expand_account`) to materialize account codes.
3. **Apply index_accounts** to generate the `account_index` output.
4. **Publish** the worksheet using `publish` once all prerequisites are met.

## Cautions
- Ensure the dictionary is loaded before indexing to avoid irreversible errors.
- Do not reapply operations already performed (e.g., `expand_account` or `index_accounts`).
- Verify that `account_index` is present in available_outputs before publishing.
- If `dictionary_attached` is already present, skip `load_dictionary`.

Current observations and environment feedback always override this skill.