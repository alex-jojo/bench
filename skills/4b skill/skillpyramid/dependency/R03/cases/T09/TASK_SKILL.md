# Ledger Close: Source Posting Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `source_rows` with period, store, source account, and signed amount metadata by expanding groups and mapping lines, then publish when deliverables are met.

## Possible Strategies
1. Expand store, account, and period groups to access metadata.
2. Map lines to assign reporting lines and include required fields.
3. Validate `source_rows` presence before publishing.

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence (expand_store → expand_account → expand_period → map_lines → publish).
- **dependency-r03-r09**: Expand store first to materialize `store_expanded`, then account and period.
- **dependency-r03-r20**: `source_rows` must be derived from base worksheet or mapped lines, not directly from tools.

## Execution Checklist
1. **Expand store**: Use `expand_store` to generate `store_expanded` (required for metadata).
2. **Expand account**: Apply `expand_account` to unlock account metadata.
3. **Expand period**: Use `expand_period` to materialize period details.
4. **Map lines**: Run `map_lines` to assign reporting lines and include period, store, account, and signed amount.
5. **Validate source_rows**: Confirm `source_rows` are present with correct metadata via `inspect`.
6. **Publish**: Call `publish` only when `source_rows` meet criteria and no irreparable failures occurred.

## Cautions
- Apply expansions to outermost groups first; reusing already performed operations voids the candidate.
- Check work units before expanding; insufficient units prevent tool application.
- If `source_rows` are missing, ensure base worksheet contains them and are not overwritten by mappings.
- Avoid skipping expansions (e.g., `store_expanded` is critical for publication).
- Terminal failure (e.g., `candidate_void`) ends the order immediately.

Current observations and environment feedback always override this skill.