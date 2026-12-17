

**Reusable Skill: Sequential Expansion, Mapping, and Aggregation for Worksheet Delivery**

**Supported Rules:**
1. **Inspect First:** Begin with `inspect` to identify available outputs and remaining resources. This ensures prerequisite checks and avoids redundant steps.
2. **Expand Required Groups:** Expand the outermost groups (e.g., `period`, `account`, `store`) based on the target output. For example:
   - `period_expanded` requires `expand_period`.
   - `account_expanded` requires `expand_account`.
   - `store_expanded` requires `expand_store`.
3. **Load Dictionary if Missing:** Use `load_dictionary` if the `dictionary_attached` output is not already present. This is critical for mapping lines (`map_lines`) and ensuring accurate reporting.
4. **Index Accounts if Needed:** If the target involves `mapped_rows` or `store_totals`, use `index_accounts` to link source accounts to supplier records.
5. **Map Lines for Detail Outputs:** For tasks requiring `mapped_rows` (e.g., reporting-line detail), execute `map_lines` after loading the dictionary and expanding relevant groups.
6. **Aggregate for Totals:** For targets like `store_totals`, apply `aggregate` after mapping lines to produce grouped totals.
7. **Publish When Ready:** Submit the worksheet via `publish` only after all required outputs (e.g., `period_expanded`, `mapped_rows`, `store_totals`) are available.

**Applicability:**
- **Period/Account/Store Expansion:** Directly applicable to tasks requiring expanded group keys (e.g., `period_expanded`, `account_expanded`).
- **Reporting-Line Detail:** Requires `load_dictionary`, `expand_account`, `expand_period`, and `map_lines` to assign reporting lines to source accounts.
- **Store Totals:** Needs `load_dictionary`, `map_lines`, and `aggregate` to compute totals by period, store, and reporting line.

**Unresolved Cases:**
- **Order of Expansions:** Some trajectories (e.g., R03) expand `period`, `account`, and `store` sequentially, while others (e.g., R07) prioritize `load_dictionary` and `map_lines` first. The skill assumes sequential expansion of required groups but may need adjustment based on dependencies.
- **Optional Steps:** If starting_stock includes `dictionary_attached` or `account_index`, steps like `load_dictionary` or `index_accounts` may be skipped, but the skill does not explicitly account for this. Users must verify starting stock availability.

**Counterexamples:**
- **R11/R12:** Failed due to incorrect order (e.g., expanding `account` before `load_dictionary`). The skill emphasizes inspecting first to avoid such errors.
- **R17:** Failed during `aggregate` due to missing `dictionary_attached`. The skill ensures `load_dictionary` is executed before aggregation.

**Conclusion:**  
This skill provides a structured sequence for processing worksheets, ensuring dependencies are met and outputs are generated in the correct order. It balances generality with flexibility, accommodating varied targets while avoiding common pitfalls like incorrect step order or missing prerequisites.