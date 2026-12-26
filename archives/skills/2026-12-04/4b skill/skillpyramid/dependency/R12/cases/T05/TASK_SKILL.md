# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the account dictionary and mapping tool when account expansion is already available.

## Possible Strategies
1. Load the account dictionary to establish mapping rules.
2. Apply the map_lines tool to assign reporting lines to source accounts.
3. Verify that the worksheet contains the required output "mapped_rows" and meets delivery criteria.

## Retrieved Lessons
- **Grouped Tool Application**: Sequentially apply tools to resolve grouping constraints and generate deliverables through precise workflow ordering.
- **Structured Tool Sequence**: Apply tools in a defined sequence to ensure dependencies are met (e.g., load_dictionary before map_lines).

## Execution Checklist
1. **Check dictionary attachment**: Ensure `load_dictionary` is executed to attach the account dictionary. This is required for `map_lines` to function.
2. **Apply mapping tool**: Execute `map_lines` to assign reporting lines to source accounts. This step is only valid after `dictionary_attached` is present.
3. **Verify output**: Confirm the worksheet now contains `mapped_rows` and meets the deliverable criteria for "Reporting-line detail".
4. **Publish result**: Submit the worksheet using `publish` once all required outputs are materialized.

## Cautions
- **Avoid reapplying tools**: Do not reapply `expand_account` or other tools already performed by the supplier, as this voids the candidate.
- **Order dependency**: `load_dictionary` must precede `map_lines`; reordering these steps will fail.
- **Minimal calls**: Use only necessary tools (e.g., skip `expand_store` or `aggregate` if not required by the deliverable).
- **Supplier batch**: The base worksheet already contains `account_expanded`, so no further expansion is needed unless explicitly required.

Current observations and environment feedback always override this skill.