# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using account and period expansions, dictionary attachment, and mapping operations to produce `mapped_rows`.

## Possible Strategies
1. Expand account and period groups to unlock mapping prerequisites.
2. Attach the account dictionary for line assignment.
3. Map original postings to reporting lines using expanded data.
4. Publish the worksheet once `mapped_rows` is available.

## Retrieved Lessons
- **dependency-r04-r10**: Mapping requires account/period expansion, dictionary, and optional store expansion.
- **dependency-r04-r06**: Store expansion and dictionary loading are critical for line assignment, but store expansion is optional here.
- **dependency-r04-r17**: Ordered processing ensures dictionary attachment precedes mapping.

## Execution Checklist
1. **Expand Account Group**  
   - Execute `expand_account` to produce `account_expanded`.  
   - Verify `account_expanded` appears in `available_outputs` via `inspect`.

2. **Expand Period Group**  
   - Execute `expand_period` to produce `period_expanded`.  
   - Confirm `period_expanded` is available using `inspect`.

3. **Load Account Dictionary**  
   - Execute `load_dictionary` to attach the account dictionary.  
   - Validate `dictionary_attached` is in `available_outputs` with `inspect`.

4. **Map Postings to Reporting Lines**  
   - Execute `map_lines` using expanded accounts, periods, and the dictionary.  
   - Ensure `mapped_rows` appears in `available_outputs` after mapping.

5. **Publish Final Output**  
   - Use `publish` to submit the worksheet if `mapped_rows` meets deliverable criteria.

## Cautions
- Missing `account_expanded`, `period_expanded`, or `dictionary_attached` will prevent successful mapping.  
- Do not reuse `expand_store` unless store-level grouping is explicitly required.  
- Verify all prerequisites are available via `inspect` before proceeding to avoid single-use processing failures.  
- Ensure `mapped_rows` is the only required output; avoid unnecessary aggregation steps like `store_totals`.  

Current observations and environment feedback always override this skill.