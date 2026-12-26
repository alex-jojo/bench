

# Markdown Skill: **Optimized Group Expansion and Output Generation for Deliverables**

## Application Procedure
1. **Initial Check**: Use `inspect` to confirm available outputs and starting_stock.  
2. **Prerequisite Validation**:  
   - If `dictionary_attached` is missing, call `load_dictionary` **before** `index_accounts`.  
   - If `account_index` is missing, call `index_accounts` **after** `load_dictionary`.  
3. **Group Expansion**:  
   - If the deliverable is `store_expanded`, call `expand_store` directly.  
   - If the deliverable is `period_expanded`, call `expand_period` directly.  
   - If the deliverable is `account_expanded`, expand `period` → `store` → `account` sequentially.  
4. **Mapping and Aggregation**:  
   - If `mapped_rows` is required, execute `map_lines` **after** `index_accounts` and `expand_account`.  
   - If `store_totals` is required, call `aggregate` **after** `map_lines`.  
5. **Publication**:  
   - Publish only if the required output (e.g., `store_expanded`, `mapped_rows`, `store_totals`) is available.  
   - Avoid publishing if intermediate outputs (e.g., `account_expanded`) are missing.  

## Conditional Rules
- **Rule 1**: If `dictionary_attached` is in `starting_stock`, skip `load_dictionary` to prevent redundancy.  
- **Rule 2**: If `store_expanded` is the target, skip expansions for `period` or `account` groups.  
- **Rule 3**: If `account_expanded` is required, expand `period` → `store` → `account` in sequence.  
- **Rule 4**: `map_lines` requires `source_rows` (generated via `expand_account` and `index_accounts`).  
- **Rule 5**: `aggregate` requires `mapped_rows` as input.  
- **Rule 6**: Directly publish if the deliverable is `period_expanded`, `store_expanded`, or `account_expanded` (no further steps needed).  

## Supported Cases
- **Case A**: Direct expansion for `store_expanded` (validated by R02).  
- **Case B**: Sequential expansion for `account_expanded` (validated by R03).  
- **Case C**: `index_accounts` requires `dictionary_attached` (validated by R12).  
- **Case D**: `map_lines` fails without `source_rows` (validated by R15).  
- **Case E**: `aggregate` fails without `mapped_rows` (validated by R17).  

## Unresolved Cases
- **Conflict 1**: If `store_expanded` and `store_totals` are both required, does `aggregate` need to be called after `store_expanded`?  
- **Conflict 2**: Can `expand_account` be skipped if `account_index` is already present in `starting_stock`?  
- **Conflict 3**: If `dictionary_attached` is missing, does `index_accounts` fail irreversibly (as in R12) or can it be resolved via other means?  
- **Edge Case**: If `account_expanded` is already in `starting_stock`, does the sequential expansion rule still apply?  

## Evidence-Based Exclusions
- **Excluded**: Redundant expansions (e.g., `expand_period` after `period_expanded` is confirmed).  
- **Excluded**: Skipping `load_dictionary` when `dictionary_attached` is absent (validated by R12).  
- **Excluded**: Publishing without `mapped_rows` or `store_totals` (validated by R15, R17).  

## Limitations
- This skill is context-specific to the observed trajectories (R02–R20).  
- Generalization to all workflows is not guaranteed (e.g., untested dependencies like `inspect` or unlisted tools).  
- Conflicts between rules (e.g., direct expansion vs. sequential expansion) remain unresolved without additional evidence.  

## Final Notes
- Always verify `available_outputs` before applying tools to avoid voiding the candidate.  
- Use `inspect` to confirm outputs are available before proceeding to publication.  
- Prioritize minimal calls by skipping redundant steps (e.g., `load_dictionary` if `dictionary_attached` is preloaded).