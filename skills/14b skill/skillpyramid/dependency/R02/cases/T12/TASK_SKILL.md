# Account Index and Line Mapping Deliverable

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` with reporting lines assigned to source accounts while preserving year-end adjustment batch entries, using existing `account_index` and `dictionary_attached` from starting stock.

## Possible Strategies
Follow the proven sequence of account expansion → index-accounts-map-lines workflow to produce mapped rows, leveraging existing prerequisites from starting stock.

## Retrieved Lessons
- **dependency-r02-r05**: Confirmed that expanding account groups first unlocks `source_rows`, enabling the shared index-accounts-map-lines workflow to produce `mapped_rows` with minimal calls
- **index-accounts-map-lines**: Core pattern of account indexing and line mapping for mapped_rows generation, requiring `dictionary_attached` and `source_rows`
- **dependency-r02-r08**: Established that period expansion is already satisfied by starting stock, focusing on account expansion for source rows

## Execution Checklist
1. Verify `account_expanded` is present in available outputs
   - If missing, apply `expand_account` to expose `source_rows`
2. Confirm `dictionary_attached` and `source_rows` are available (from starting stock and prior expansion)
3. Reuse the `index-accounts-map-lines` workflow:
   - This will use existing `account_index` and map `source_rows` to reporting lines
   - Produces required `mapped_rows` output
4. Validate `mapped_rows` appears in available outputs
5. Apply `publish` to submit deliverable

## Cautions
- Avoid using `aggregate` as it would replace `mapped_rows` with `store_totals`
- Confirm year-end adjustment entries remain separate and balanced during mapping
- Do not reapply `index_accounts` if `account_index` is already present in starting stock
- Ensure no prior `expand_account` operations have been performed to avoid voiding the candidate

Current observations and environment feedback always override this skill.