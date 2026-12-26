

```markdown
# Skill: Comprehensive Worksheet Processing for Deliverables

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify `available_outputs`, `starting_stock`, and remaining work units.
2. **Determine Deliverable**: Identify the required output (e.g., `store_expanded`, `mapped_rows`, `store_totals`).
3. **Execute Conditional Steps**: Follow the rules below based on the deliverable.
4. **Publish**: Use `publish` only when the worksheet meets the deliverable criteria.

## Conditional Rules
### 1. **Direct Expansion for Single Group Output**
- **If** target is `store_expanded`, `account_expanded`, or `period_expanded`:
  - Execute `expand_store`, `expand_account`, or `expand_period` respectively.
  - **Publish** immediately after expansion (no additional steps needed).
  - **Exception**: If multiple expansions (e.g., `store_expanded` + `account_expanded`) are required, expand each group sequentially before publishing.

### 2. **Dictionary-Driven Mapping for `mapped_rows`**
- **If** target is `mapped_rows`:
  - **Prerequisite**: Ensure `account_expanded` and `period_expanded` are in `starting_stock`.
  - Execute: `load_dictionary` → `expand_period` → `map_lines`.
  - **Publish** after `map_lines` completes.
  - **Exception**: If `source_rows` is already available, skip `expand_period` and `map_lines` (but this is untested).

### 3. **Aggregation for `store_totals`**
- **If** target is `store_totals`:
  - **Prerequisite**: Ensure `account_expanded`, `period_expanded`, and `store_expanded` are in `starting_stock`.
  - Execute: `load_dictionary` → `expand_period` → `map_lines` → `aggregate`.
  - **Publish** after `aggregate` completes.
  - **Exception**: If `source_rows` is already available, skip `map_lines` (but this is untested).

### 4. **Source Rows for Publication**
- **If** target is `source_rows`:
  - Execute: `expand_store` → `expand_account` → `expand_period`.
  - **Publish** after `expand_period` completes.
  - **Exception**: If `source_rows` appears after fewer expansions (e.g., only `expand_period`), confirm via `inspect`.

### 5. **Dictionary Attachment for Deliverables**
- **If** target requires `dictionary_attached`:
  - Execute `load_dictionary` immediately before `publish`.
  - **Exception**: If `dictionary_attached` is already in `starting_stock`, skip this step.

### 6. **Prerequisite Checks**
- **Always Verify**: 
  - `map_lines` requires `source_rows` and `account_index`.
  - `aggregate` requires `mapped_rows`.
  - `expand_account` requires `mapped_rows`.
  - `expand_period` requires `account_expanded` and `dictionary_attached`.

### 7. **Single-Use Constraints**
- If an operation (e.g., `expand_store`) has already been applied, reapplying it voids the candidate. Always check `available_outputs` before executing tools.

## Unresolved Cases
- **Multiple Group Expansions**: No evidence confirms if expanding multiple groups (e.g., `store_expanded` + `account_expanded`) is mandatory or optional for deliverables like `source_rows`.
- **Redundant Steps**: Some workflows (e.g., R05) skip `expand_account` if `account_expanded` is in `starting_stock`, but this may not generalize.
- **Hidden Dependencies**: Tools like `expand_period` may rely on unlisted prerequisites (e.g., `dictionary_attached`), but this is unconfirmed.
- **Order of Operations**: The sequence of expansions (e.g., `store` vs. `account`) may affect outcomes, but no definitive rule exists.
- **Publication Rejection**: If `publish` fails, the cause could be missing outputs (e.g., `period_expanded`) or incorrect formatting, but the exact mechanism is unclear.

## Evidence-Based Exclusions
- **Unnecessary Steps**: 
  - `map_lines` is not required for `store_expanded` (R01).
  - `load_dictionary` is not required for `period_expanded` (R03).
- **Void Risks**: 
  - `expand_account` fails if `mapped_rows` is missing (R11).
  - `index_accounts` fails if `dictionary_attached` is absent (R14).
- **Success Validation**: 
  - `publish` succeeds only when all required outputs (e.g., `store_totals`) are available.
  - `inspect` confirms availability of intermediate outputs (e.g., `mapped_rows`) before proceeding.

## Notes
- **Generalization Limitations**: This skill is derived from a single instance (R04) and may not apply to all scenarios. Test for variations in `starting_stock` or deliverable requirements.
- **Work Unit Management**: Avoid unnecessary steps to conserve work units. For example, skip `inspect` if the deliverable is known to be achievable in 2 calls (R01).
- **Error Handling**: If a step fails (e.g., `expand_period` voids the candidate), revert to earlier steps or adjust prerequisites (e.g., attach `dictionary_attached`).
```