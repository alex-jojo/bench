

### Reusable Skill: **Targeted Expansion and Processing Sequence**

#### **Supported Rules**
1. **Identify Required Output**:  
   - Determine the target output (e.g., `store_expanded`, `account_index`, `mapped_rows`) from the work order's `required_output` field.  
   - Example: For "Store handoff" (R01), the target is `store_expanded`; for "Account index handoff" (R04), it is `account_index`.

2. **Prerequisite-Driven Tool Ordering**:  
   - Apply tools in an order that satisfies dependencies:  
     - **`expand_store` → `expand_account` → `expand_period`** (common for structural expansions).  
     - **`index_accounts` → `expand_period` → `map_lines`** (for reporting-line assignments).  
     - **`index_accounts` → `map_lines` → `aggregate`** (for store totals).  
   - Example: R05 (mapped_rows) required `index_accounts` (to link accounts), `expand_period` (for period keys), and `map_lines` (to assign reporting lines).  

3. **Publish Only When Target Output is Present**:  
   - Confirm the required output exists in `available_outputs` before publishing.  
   - Example: R03 published after `period_expanded` was generated; R07 published after `store_totals` was completed.

4. **Avoid Redundant or Premature Actions**:  
   - Skip tools already provided in `starting_stock` (e.g., `dictionary_attached` in R02).  
   - Do not apply tools with missing prerequisites (e.g., R11 failed by expanding `account` before `dictionary_attached` was loaded).

#### **Unresolved Cases**  
- **Ambiguous Dependencies**:  
  - Some workflows (e.g., R08) required `expand_store`, `expand_account`, and `expand_period` in sequence, but no explicit rule defines their order when multiple expansions are needed.  
  - **Counterexample**: R18 failed to publish despite completing `expand_store` and `expand_account` because `period_expanded` was missing.  

- **Tool Overlap**:  
  - `load_dictionary` (R06) and `index_accounts` (R05) both depend on `dictionary_attached`, but their interaction is not fully codified.  

#### **Citations**  
- **Success Cases**: R03 (store_expanded), R05 (mapped_rows), R07 (store_totals).  
- **Failure Cases**: R11 (missing prerequisites for `expand_account`), R18 (incomplete `period_expanded` before publishing).  

This skill prioritizes prerequisite fulfillment and targeted processing to minimize calls while ensuring publication validity.