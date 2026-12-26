

### Reusable Skill: **Prerequisite-Driven Output Generation**

#### **Supported Rules**
1. **Expand Store First**  
   - If the required output is `store_expanded`, `period_expanded`, `account_expanded`, or `source_rows`, **always expand_store** first.  
   - Example: R01, R02, R03, R08, R13, R14.  
   - **Counterexample**: R13 failed when `expand_account` was called without first ensuring `store_expanded` (though `store_expanded` was present, the error arose from another missing prerequisite).

2. **Sequential Expansion for Nested Keys**  
   - To achieve `period_expanded` or `account_expanded`, **expand_store → expand_period → expand_account**.  
   - Example: R02 (period_expanded), R03 (account_expanded), R08 (source_rows).  
   - **Counterexample**: R11 failed when `expand_period` was called without first verifying `store_expanded` (though it was present, the sequence was disrupted by unrelated steps).

3. **Indexing Requires Dictionary**  
   - Use `index_accounts` **only after** `dictionary_attached` is available.  
   - Example: R04 (account_index), R05, R06, R07, R10.  
   - **Counterexample**: R12 failed when `index_accounts` was called without `dictionary_attached`.

4. **Mapping Depends on Index and Expansion**  
   - `map_lines` requires **both** `account_index` and `account_expanded`.  
   - Example: R05, R06, R07, R10, R20.  
   - **Counterexample**: R15 failed when `map_lines` was called without `account_index`.

5. **Aggregation Needs Mapped Rows**  
   - `aggregate` requires `mapped_rows` as input.  
   - Example: R07 (store_totals), R20 (store_totals).  
   - **Counterexample**: R17 failed when `aggregate` was called without `mapped_rows`.

6. **Reuse Starting Stock**  
   - Skip steps for outputs already in `starting_stock`.  
   - Example: R04 reused `dictionary_attached`; R02 reused `dictionary_attached` for `period_expanded`.  
   - **Counterexample**: R14 failed by redundantly calling `load_dictionary` when `dictionary_attached` was already present.

#### **Unresolved Alternatives**
- **Order of Expansions**: While `store → period → account` is optimal, some tasks (e.g., R05) required `index_accounts` before `expand_account`. This suggests flexibility but risks missing prerequisites if not carefully ordered.  
- **Publication Timing**: Publishing too early (e.g., R18, R19) can reject the worksheet even if required outputs are present. Always verify all prerequisites before publishing.

#### **Application**
For a new task:  
1. Identify the **required output** (e.g., `mapped_rows`).  
2. Ensure `dictionary_attached` is present (load if missing).  
3. Expand `store`, then `period`, then `account`.  
4. Run `index_accounts`, then `map_lines`.  
5. Publish only when all prerequisites are met.  

**Cited Trajectories**: R01–R08, R10–R12, R14–R17, R20.