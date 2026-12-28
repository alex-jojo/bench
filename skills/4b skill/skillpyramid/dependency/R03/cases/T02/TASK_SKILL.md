# Attach Account Dictionary for Batch Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to a worksheet for batch processing, ensuring the correct output (`dictionary_attached`) is generated and published.

## Possible Strategies
1. **Expand the store** to materialize `store_expanded`, which is a prerequisite for dictionary attachment.
2. **Apply `load_dictionary`** to attach the account dictionary once `store_expanded` is available.
3. **Verify `dictionary_attached`** via `inspect` before publishing.
4. **Publish** when all required outputs are present and no irreparable failures occurred.

## Retrieved Lessons
- **tool-driven-output-generation**: Use sequential tool application to generate required outputs (e.g., `store_expanded` → `dictionary_attached`).
- **dependency-r03-r09**: `load_dictionary` requires `base_worksheet` and `store_expanded` to be available.
- **dependency-r03-r04**: `index_accounts` is the only tool to generate `account_index` directly, but it is not required here.

## Execution Checklist
1. **Expand the store** (`expand_store`) to generate `store_expanded` (required for dictionary attachment).
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary.
3. **Inspect** the worksheet to confirm `dictionary_attached` is present.
4. **Publish** the worksheet when all required outputs are validated.

## Cautions
- **Prerequisite Check**: Ensure `store_expanded` is available before applying `load_dictionary`. If missing, the dictionary cannot be attached.
- **Single-Use Rule**: Tools like `expand_store` and `load_dictionary` can only be applied once.
- **Failure Handling**: If `store_expanded` is missing or `dictionary_attached` is not generated, publication will fail. Reattempt with correct prerequisites.
- **Resource Management**: Use remaining work units efficiently, as each tool application consumes one unit.

Current observations and environment feedback always override this skill.