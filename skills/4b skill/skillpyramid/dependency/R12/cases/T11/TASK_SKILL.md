# Source Posting Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings from the base worksheet to the required format with period, store, source account, and signed amount fields for delivery.

## Possible Strategies
1. Expand store and period groups to resolve grouping keys required for publication.
2. Use `map_lines` to assign reporting lines to original postings, ensuring the output includes period, store, source account, and signed amount fields.
3. Publish when the worksheet meets the deliverable criteria.

## Retrieved Lessons
- **workflow-driven-deliverable-resolution**: Sequential tool application (expand_store, expand_period, map_lines) is critical for generating required outputs.
- **dependency-r12-r08**: Expanding account, store, and period groups is required before publishing to meet deliverable criteria.
- **dependency-r12-r03**: Expanding period group (`expand_period`) is sufficient to materialize the period key for publication.

## Execution Checklist
1. **Check available outputs**: Ensure `store_expanded` and `period_expanded` are present (expand_store and expand_period if missing).
2. **Apply `expand_store`**: Open the store group to resolve store-level metadata.
3. **Apply `expand_period`**: Open the period group to resolve period-level metadata.
4. **Apply `map_lines`**: Assign reporting lines to original postings using the expanded store and period keys.
5. **Verify output**: Confirm `mapped_rows` contains period, store, source account, and signed amount fields.
6. **Publish**: Submit the worksheet when the deliverable criteria are met (source_rows with required fields).

## Cautions
- Ensure no prior operations invalidate the mapping (e.g., reapplying `expand_period` after it has been used).
- Check that `store_expanded` and `period_expanded` are correctly applied before using `map_lines`.
- If `dictionary_attached` is missing, load it before using `index_accounts` or `map_lines`.
- Publication is only valid when the worksheet contains `source_rows` with the required fields and all prerequisites are satisfied.