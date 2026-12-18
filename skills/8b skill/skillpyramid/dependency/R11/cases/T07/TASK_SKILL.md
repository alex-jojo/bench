# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to reporting lines by leveraging existing group expansions, loading necessary dictionaries, and applying line mapping to produce `mapped_rows` for publication.

## Possible Strategies
1. Verify `dictionary_attached` is present (load it if missing)
2. Create `account_index` using `account_expanded` and `dictionary_attached`
3. Execute `map_lines` with `account_index` and `dictionary_attached` to generate `mapped_rows`
4. Confirm `mapped_rows` meets deliverable requirements before publishing

## Retrieved Lessons
- **Dependency-R11-R17**: Use existing `account_expanded` and `store_expanded` from starting stock to avoid redundant expansions
- **Direct-Group-Expansion**: Leverage pre-existing group expansions rather than re-expanding
- **Dependency-R11-R06**: Prioritize dictionary attachment and indexing before line mapping
- **Dependency-R11-R05**: Ensure `index_accounts` is executed before period expansion for source rows

## Execution Checklist
- [ ] Inspect worksheet state using `inspect` to confirm `dictionary_attached` is available
- [ ] If `dictionary_attached` is missing:  
   - Execute `load_dictionary` to attach account dictionary
- [ ] Execute `index_accounts` to create `account_index` using `account_expanded` and `dictionary_attached`
- [ ] Execute `map_lines` with `account_index` and `dictionary_attached` to produce `mapped_rows`
- [ ] Inspect worksheet state again to confirm `mapped_rows` is generated
- [ ] Publish using `publish` when `mapped_rows` meets deliverable requirements

## Cautions
- **Prerequisite Validation**: Missing `dictionary_attached` or `account_index` will void the candidate
- **Resource Limits**: 4 work units remain - ensure efficient ordering (expand first, then map)
- **No Redundant Expansions**: Starting stock already contains `account_expanded` and `store_expanded`
- **Single Use**: Each tool can only be applied once - avoid reusing `expand_account`/`expand_store`
- **Order Sensitivity**: `index_accounts` must precede `map_lines` to ensure proper mapping

Current observations and environment feedback always override this skill.