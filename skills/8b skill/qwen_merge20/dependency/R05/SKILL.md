

```markdown
# Conditional Processing for Deliverables

## Application Procedure
1. **Determine the required output** from the work order (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`, etc.).
2. **Check the available outputs** in `available_outputs` to identify missing prerequisites.
3. **Execute the necessary tools** in the correct order to produce the required output, ensuring all dependencies are met.
4. **Publish** when the worksheet meets the requested deliverable, ensuring no invalid operations have been applied.

## Conditional Rules
### 1. **Direct Expansion for Group Outputs**
- **If** the required output is `store_expanded`, `period_expanded`, or `account_expanded`, **execute**:
  - `expand_store`, `expand_period`, or `expand_account` respectively.
  - **No prerequisites** are required for these direct expansions.
  - **Publication** is valid upon completion of the expansion.

### 2. **Dictionary Attachment**
- **If** the required output is `dictionary_attached`:
  - **Execute** `load_dictionary` **after** expanding all necessary groups (`account_expanded`, `period_expanded`, `store_expanded`).
  - **Verify** `dictionary_attached` is present in `available_outputs` before proceeding to `publish`.
  - **Failure** to expand required groups will void the candidate.

### 3. **Mapping Lines (`mapped_rows`)**
- **If** the required output is `mapped_rows`:
  - **Execute**:
    1. `load_dictionary` (to attach the dictionary).
    2. `expand_store` or `expand_period` (to ensure `source_rows` is accessible).
    3. `map_lines` (to assign reporting lines).
  - **Publication** is valid only after `mapped_rows` is produced.
  - **Note**: `expand_account` is optional if `account_expanded` is already present in `starting_stock`.

### 4. **Store Totals (`store_totals`)**
- **If** the required output is `store_totals`:
  - **Execute**:
    1. `load_dictionary` (to attach the dictionary).
    2. `map_lines` (to produce `mapped_rows`).
    3. `aggregate` (to generate totals).
  - **Publication** is valid only after `store_totals` is produced.
  - **Note**: `aggregate` must follow `map_lines` to avoid voiding the candidate.

### 5. **Source Rows (`source_rows`)**
- **If** the required output is `source_rows`:
  - **Execute** `expand_store` to unlock `source_rows`.
  - **Note**: This may involve untested dependencies (e.g., `expand_store` indirectly generates `source_rows`), and publication may fail if further steps (e.g., `map_lines`) are missing.

### 6. **General Prerequisites**
- **Always inspect** `available_outputs` before proceeding to ensure prerequisites are met.
- **Avoid** applying operations already performed by the supplier or during this order, as this voids the candidate.
- **Publish** only when the worksheet meets the deliverable, and ensure all required outputs are present.

## Unresolved Cases
1. **Conflict Between Expansion Orders**:
   - If multiple expansions (e.g., `store_expanded`, `period_expanded`) are required, the order may affect efficiency. No universal rule exists for prioritization.

2. **Dictionary Attachment Dependencies**:
   - Whether `load_dictionary` always requires prior expansions (`account_expanded`, `period_expanded`, `store_expanded`) remains unresolved. A single failure (e.g., R12) does not confirm a universal dependency.

3. **`expand_store` and `source_rows`**:
   - The tool `expand_store` is documented to produce `store_expanded`, but trajectory R20 suggests it may indirectly generate `source_rows`. This discrepancy requires further testing.

4. **Optional Inspections**:
   - Whether additional `inspect` steps are mandatory or optional in non-training scenarios is unresolved. Trajectory R01 shows they are not strictly necessary but may be used for verification.

5. **Aggregate Premature Use**:
   - Applying `aggregate` before `map_lines` (as in R17) voids the candidate, but this does not generalize to all cases where `aggregate` is used.

## Notes
- **Publication** is valid only when the required output is explicitly listed in the work order and all prerequisites are met.
- **Work units** are consumed by applied processing; ensure sufficient units before critical steps.
- **Failure to meet prerequisites** (e.g., missing `dictionary_attached`) results in publication rejection, as seen in R19.
```