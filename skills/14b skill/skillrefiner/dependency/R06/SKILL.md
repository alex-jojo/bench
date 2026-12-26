---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Deliverable-specific processing
1. **account_expanded**:
   - Required tool: `expand_account` (R01: expand_account → account_expanded)
   - Prerequisites: None (starting_stock may already contain account_expanded)
   - Output: account_expanded

2. **period_expanded**:
   - Required tool: `expand_period` (R02: expand_period → period_expanded)
   - Prerequisites: source_rows or period_expanded must be present (R06/R11: candidate_void if missing)
   - Output: period_expanded

3. **store_expanded**:
   - Required tool: `expand_store` (R03: expand_store → store_expanded)
   - Prerequisites: mapped_rows, account_index, or period_expanded (R06/R13: candidate_void if missing)
   - Output: store_expanded

4. **account_index**:
   - Required tool: `index_accounts` (R04: index_accounts → account_index)
   - Prerequisites: dictionary_attached (R06/R12: candidate_void if missing)
   - Output: account_index

5. **dictionary_attached**:
   - Required tool: `load_dictionary` (R09: load_dictionary → dictionary_attached)
   - Prerequisites: None (but may be skipped if present in starting_stock)
   - Output: dictionary_attached

6. **source_rows**:
   - Required tools: expand_account → expand_period → expand_store (R08: sequential expansion required)
   - Prerequisites: None (if starting_stock contains source_rows, skip expansions)
   - Output: source_rows

7. **mapped_rows**:
   - Required tool: `map_lines` (R06/R05: map_lines → mapped_rows)
   - Prerequisites:
     a. dictionary_attached (via load_dictionary if missing)
     b. account_index (via index_accounts)
     c. source_rows (via expand_store if missing)
   - Output: mapped_rows

8. **store_totals**:
   - Required tools: map_lines → aggregate (R06/R07: aggregate → store_totals)
   - Prerequisites: mapped_rows (from map_lines)
   - Output: store_totals

### Terminal acceptance requirements
- **Publication**:
  - Required output: store_expanded (R06/R18: publication fails without store_expanded)
  - Additional deliverables (e.g., mapped_rows, store_totals) must be present if requested.

### Rejected operations
- **expand_period** fails if source_rows or period_expanded are missing (R06/R11)
- **expand_store** fails if mapped_rows, account_index, or period_expanded are missing (R06/R13)
- **index_accounts** fails if dictionary_attached is missing (R06/R12)
- **load_dictionary** fails if account_index is missing (R06/R14)
- **map_lines** fails if source_rows or account_index are missing (R06/R15, R06/R16)
- **aggregate** fails if mapped_rows are missing (R06/R17)

### Starting stock considerations
- If starting_stock contains account_expanded/period_expanded/store_expanded, skip corresponding expansions.
- If starting_stock lacks dictionary_attached, load_dictionary must be executed before index_accounts.
- If starting_stock lacks source_rows, expand_account → expand_period → expand_store must be executed sequentially.

### Unresolved conflicts
- Whether expand_account is strictly required for account_expanded deliverables when starting_stock contains account_expanded (R06/R01 vs. R06/R08).
- Whether expand_period can bypass source_rows prerequisite if period_expanded is already present (R06/R11 vs. R06/R02).
- Whether load_dictionary is a prerequisite for index_accounts (R06/R12 vs. R06/R04).

### Fallback paths
- If expand_store fails, check if account_index or period_expanded is missing (R06/R13).
- If map_lines fails, verify source_rows and account_index are available (R06/R15, R06/R16).
- If publication fails, ensure store_expanded is present (R06/R18).