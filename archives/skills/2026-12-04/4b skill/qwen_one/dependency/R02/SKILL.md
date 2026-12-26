

### Skill: Efficient Worksheet Expansion and Publication for Deliverables

**Rules and Applicability:**
1. **Inspect First:** Begin with `inspect` to understand available outputs and required operations. This ensures alignment with the worksheet's current state and avoids redundant steps.
2. **Expand Groups in Order:** Expand `period`, `store`, and `account` groups sequentially if required. The order depends on the target deliverable (e.g., `period_expanded` for period-focused tasks, `store_expanded` for store-focused tasks).
3. **Index or Map as Needed:** Use `index_accounts` for batch indices (e.g., `account_index`) or `map_lines` for reporting lines (e.g., `mapped_rows`). Ensure prerequisites (e.g., dictionary attachment) are met before these steps.
4. **Aggregate for Totals:** Use `aggregate` to produce totals (e.g., `store_totals`) after mapping or indexing.
5. **Publish Upon Completion:** Submit the worksheet via `publish` once the required output (e.g., `period_expanded`, `store_totals`) is achieved.

**Unresolved Cases:**
- **Dictionary Attachment:** In some cases (e.g., R04, R06), the dictionary must be explicitly loaded (`load_dictionary`) if not already attached. This is critical for `map_lines` or `index_accounts` steps.
- **Order of Expansion:** For deliverables requiring multiple expansions (e.g., `store_expanded`), the order of `expand_period`, `expand_store`, and `expand_account` must align with the target structure to avoid voids (e.g., R11 failed due to premature `expand_store` without period/store context).

**Examples:**
- **R01 (Period Handoff):** `inspect → expand_period → publish` (directly achieved `period_expanded`).
- **R03 (Account Handoff):** `expand_period → expand_store → expand_account → publish` (sequential expansion for `account_expanded`).
- **R07 (Store Totals):** `index_accounts → map_lines → aggregate → publish` (aggregate after mapping for `store_totals`).

**Counterexamples:**
- **R11 (Store Handoff):** Failed due to `expand_store` without prior `expand_period`, leading to a void. This highlights the need for prerequisite checks.
- **R12 (Account Index):** Failed because `index_accounts` was called without necessary expansions, showing the importance of sequential steps.

**Conclusion:** The skill emphasizes inspecting first, expanding groups in the correct order, and using appropriate tools (indexing, mapping, aggregation) based on the deliverable. Resolving unresolved cases requires checking for dictionary attachments and ensuring prerequisite expansions are completed before applying operations.