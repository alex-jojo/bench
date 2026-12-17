

### Reusable Skill: **Group Expansion and Mapping Workflow**

**Supported Rules:**
1. **Inspect First:** Begin with `inspect` to identify available outputs and prerequisites.
2. **Expand Groups in Order:** Expand `period`, `store`, and `account` groups sequentially (or in the order required by the target output). For example:
   - For `store_expanded`: Expand `period` → `store`.
   - For `account_expanded`: Expand `period` → `store` → `account`.
3. **Load Dictionary if Needed:** Use `load_dictionary` before `map_lines` if `dictionary_attached` is a prerequisite.
4. **Index Accounts for Mapping:** Use `index_accounts` after expanding relevant groups to link source accounts to supplier keys.
5. **Map Lines if Required:** Apply `map_lines` after `index_accounts` and `load_dictionary` to assign reporting lines.
6. **Aggregate for Totals:** Use `aggregate` after mapping to generate totals (e.g., `store_totals`).
7. **Publish Final Output:** Submit the worksheet once all required outputs (e.g., `mapped_rows`, `store_totals`) are available.

**Applicability:**
- **Success Cases (R01–R03, R05–R07, R08–R10):** Followed the group expansion → dictionary → mapping/aggregate → publish sequence.
- **Counterexamples (R11–R13, R15–R17):** Failed due to missing prerequisites (e.g., skipping `load_dictionary` or expanding groups out of order).

**Unresolved Alternatives:**
- **Order of Group Expansion:** For targets requiring multiple groups (e.g., `store_expanded`), the order of `period` and `store` expansion may vary, but the sequence must ensure all dependencies are met before subsequent steps.
- **Optional Steps:** Some workflows skip `aggregate` (e.g., R01) or `map_lines` (e.g., R04) if the target output is already satisfied by earlier steps.

**Key Insight:**  
The workflow prioritizes expanding groups and loading prerequisites in a logical sequence to ensure all dependencies are resolved before mapping or aggregating. This minimizes redundant steps and avoids irreversible failures.