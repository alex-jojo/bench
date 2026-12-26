# Source Posting Registry Formation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet processing to materialize source_rows with period, store, source account, and signed amount metadata by expanding groups, loading dictionaries, and mapping lines.

## Possible Strategies
1. Expand store and period groups to expose hierarchical structures.
2. Load account dictionary to enable mapping of reporting lines.
3. Map lines to assign period, store, account, and amount metadata.
4. Publish when worksheet meets deliverable criteria.

## Retrieved Lessons
- **Group Expansion**: Expand store and period groups to expose hierarchical structures (dependency-r12-r10).
- **Dictionary Attachment**: Load account dictionary before mapping (dependency-r12-r07).
- **Mapping**: Use map_lines to assign reporting lines with period, store, account, and amount (dependency-r12-r07).

## Execution Checklist
1. **Check for store expansion**: If store_expanded is missing, apply `expand_store`.
2. **Load dictionary**: Apply `load_dictionary` to attach account dictionary.
3. **Check for period expansion**: If period_expanded is missing, apply `expand_period`.
4. **Map lines**: Apply `map_lines` to assign reporting lines with period, store, account, and amount.
5. **Publish**: Submit worksheet for delivery once `mapped_rows` are present and meet criteria.

## Cautions
- Single-use processing operations void existing candidates if applied incorrectly.
- Missing prerequisites (e.g., unexpanded groups, unattached dictionaries) void the candidate.
- Work units are limited (3), prioritize essential steps to meet deliverable criteria.
- If period expansion is required but work units are insufficient, consider alternative workflows or reordering steps.