# Prepare Worksheet for Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare a worksheet by expanding account, period, and store groups, mapping original postings to reporting lines, and ensuring the required output `source_rows` is present before publication.

## Possible Strategies
1. **Expand Groups**: Apply `expand_store`, `expand_account`, and `expand_period` to materialize key groupings.
2. **Load Dictionary**: Attach the account dictionary using `load_dictionary` to enable accurate mapping.
3. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
4. **Verify Outputs**: Confirm `source_rows` are present in the worksheet (from `base_worksheet`) and match the target format.
5. **Publish**: Submit the worksheet when all required outputs are validated.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Sequential tool application (expand_store → expand_account → expand_period → load_dictionary → map_lines) ensures required outputs are generated.
- **dependency-r03-r10**: `map_lines` produces `mapped_rows` after indexing and period expansion, aligning with the "Reporting-line detail" task.
- **dependency-r03-r08**: Expanding store, account, and period groups is critical for publication, as confirmed by successful trajectories.
- **dependency-r03-r20**: `source_rows` must be explicitly present in the worksheet for publication; derived outputs like `mapped_rows` are insufficient.

## Execution Checklist
1. **Expand Groups**: 
   - Call `expand_store` to materialize store groupings.
   - Call `expand_account` to materialize account groupings.
   - Call `expand_period` to materialize period groupings.
2. **Load Dictionary**: 
   - Call `load_dictionary` to attach the account dictionary (required for mapping).
3. **Map Lines**: 
   - Call `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
4. **Verify Outputs**: 
   - Use `inspect` to confirm `source_rows` are present in the worksheet (from `base_worksheet`) and match the target format.
5. **Publish**: 
   - Call `publish` when `source_rows` and other required outputs are validated.

## Cautions
- **Single-Use Processing**: Avoid reapplying tools already performed (e.g., `expand_store` cannot be reapplied).
- **Work Unit Allocation**: Ensure work units are reserved for expansions and mappings (3 work units available).
- **Source Rows**: `source_rows` must be explicitly present in the worksheet; derived outputs like `mapped_rows` are not sufficient for publication.
- **Order Dependency**: Expansions must follow the sequence `expand_store → expand_account → expand_period` to ensure proper grouping.
- **Dictionary Attachment**: `load_dictionary` is required for accurate mapping, even if `dictionary_attached` is in the starting stock.