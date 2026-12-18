

```markdown
# Consolidated Skill: Task Execution for Deliverable Generation

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify available outputs (`base_worksheet`, `starting_stock`) and remaining resources (work units).
2. **Identify Target Deliverable**: Determine the required output (e.g., `store_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`).
3. **Execute Conditional Steps**: Follow the rules based on the deliverable type, ensuring prerequisites are met.
4. **Publish Final Output**: Once the deliverable is achieved, call `publish` to submit the worksheet.

## Conditional Rules
### 1. Direct Expansion for Single Group
- **If** the deliverable is `store_expanded`, `period_expanded`, or `account_expanded`:
  - **Do**: `expand_store`, `expand_period`, or `expand_account` respectively.
  - **Then**: `publish` immediately.
  - **Prerequisites**: `base_worksheet` must be present; no intermediate steps (e.g., `index_accounts`, `map_lines`) are required.
  - **Evidence**: Trajectories R01, R02, R03 confirm direct expansion suffices without prior processing.

### 2. Indexing and Mapping for `mapped_rows`
- **If** the deliverable is `mapped_rows`:
  - **Do**:
    1. `load_dictionary` (if `dictionary_attached` is not already present).
    2. `index_accounts` to generate `account_index`.
    3. `expand_account` to unlock `account_expanded`.
    4. `map_lines` to produce `mapped_rows`.
  - **Then**: `publish` after `mapped_rows` is confirmed.
  - **Prerequisites**: `source_rows` must be available; `dictionary_attached` is mandatory.
  - **Evidence**: Trajectories R05, R06, R10 validate this sequence. Skipping `load_dictionary` or `expand_account` voids the candidate (R12, R13).

### 3. Aggregation for `store_totals`
- **If** the deliverable is `store_totals`:
  - **Do**:
    1. `index_accounts` → `map_lines` → `aggregate`.
  - **Then**: `publish` after `store_totals` is generated.
  - **Prerequisites**: `mapped_rows` and `account_index` must be present.
  - **Evidence**: Trajectories R07, R20 confirm this sequence. Applying `aggregate` before `map_lines` voids the candidate (R17).

### 4. Dictionary Attachment
- **If** the deliverable is `dictionary_attached`:
  - **Do**: `load_dictionary` (if not already present).
  - **Then**: `publish` immediately.
  - **Prerequisites**: `base_worksheet` must be present; no expansions or mappings required.
  - **Evidence**: Trajectory R09 confirms direct attachment suffices. Repeating `load_dictionary` voids the candidate (R14).

### 5. Multi-Group Expansion for `source_rows`
- **If** the deliverable is `source_rows`:
  - **Do**: `expand_store` → `expand_period` → `expand_account` in sequence.
  - **Then**: `publish` after `source_rows` appears in `available_outputs`.
  - **Prerequisites**: No prior expansions or mappings are allowed.
  - **Evidence**: Trajectory R08 validates this sequence. Skipping expansions voids the candidate (R11).

## Unresolved Cases
1. **Ambiguity in Order**: 
   - Could `expand_period`/`expand_store` be reordered without affecting outcomes? Trajectories R05, R10 suggest independence, but R11 rules out premature expansion.
   - Is `account_expanded` always required before `index_accounts`? R13 and R19 imply `account_index` is critical, but R16 suggests `account_expanded` alone may suffice.

2. **Untested Dependencies**:
   - Can `map_lines` succeed without `source_rows` (e.g., via `base_worksheet`)? R15 confirms `source_rows` is mandatory.
   - Does `aggregate` require `store_expanded` or `period_expanded`? R17 and R20 suggest `mapped_rows` is the sole prerequisite.

3. **Tool Redundancy**:
   - Is `load_dictionary` always required before `index_accounts`? R12 confirms this in one case, but R04 shows `index_accounts` can succeed without it if `dictionary_attached` is preloaded.

4. **Publication Edge Cases**:
   - Can `publish` succeed with partial outputs (e.g., `mapped_rows` but not `store_totals`)? R01–R03 confirm publication requires **exactly** the target deliverable.

## Notes
- **Prerequisite Checks**: Always verify `inspect` outputs before applying tools. Missing prerequisites (e.g., `account_index`) void the candidate.
- **Work Unit Limits**: Use `inspect` to confirm work units before costly operations like `aggregate` or `map_lines`.
- **Instance-Specific Rules**: This skill is derived from R01–R20 and may not generalize to all scenarios. Adjust for new deliverables or tool dependencies.
```