

```markdown
# Unified Skill: Task Execution with Prerequisite Validation

## Application Procedure
1. **Inspect** the worksheet to verify `available_outputs`, `starting_stock`, and remaining work units.
2. **Identify the required deliverable** (e.g., `account_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`).
3. **Apply expansions** (expand_account, expand_store, expand_period) to unlock required data:
   - Expand groups in the order of dependencies (e.g., expand_account before expand_period if needed).
   - Skip expansions if their outputs are already in `starting_stock`.
4. **Attach the account dictionary** (load_dictionary) if `dictionary_attached` is required for mapping or deliverables.
5. **Map lines** (map_lines) only if `source_rows` and `dictionary_attached` are available.
6. **Aggregate** (aggregate) if `mapped_rows` is required for `store_totals`.
7. **Publish** when the deliverable output is available in `available_outputs`.

---

## Conditional Rules

### Expansion Requirements
- **`account_expanded`**: Apply `expand_account` directly if deliverable is `account_expanded` and `starting_stock` lacks it.
- **`store_expanded`**: Apply `expand_store` if deliverable is `store_expanded` and `starting_stock` lacks it.
- **`period_expanded`**: Apply `expand_period` if deliverable is `period_expanded` and `starting_stock` lacks it.
- **`source_rows`**: Required for `map_lines` and `aggregate`. Unlock via `expand_period` or other group expansions if missing.

### Dictionary and Mapping Dependencies
- **`load_dictionary`** is required before `map_lines` or `index_accounts` if `dictionary_attached` is missing.
- **`map_lines`** must follow `load_dictionary` and have `source_rows` available.
- **`aggregate`** requires `mapped_rows` (produced by `map_lines`).

### Prerequisite Checks
- **Avoid redundant operations**: Do not apply tools whose outputs are already in `starting_stock` (e.g., skip `index_accounts` if `account_index` is present).
- **Order matters**: `expand_period` may be required before `index_accounts` or `map_lines` if `source_rows` are not available.

---

## Unresolved Cases

1. **Expansion Order Flexibility**:
   - Unclear if `expand_store` or `expand_account` can be skipped if `source_rows` are available via other means (e.g., `expand_period` alone).
   - Trajectory R11 shows `expand_store` may fail without prior exposure of the store group, but alternative paths (e.g., `map_lines` → `aggregate` → `expand_store`) are untested.

2. **Dictionary Attachment Prerequisites**:
   - Trajectory R12 suggests `load_dictionary` may require `account_index` or `mapped_rows` as prerequisites, but this is not universally confirmed.
   - Whether `index_accounts` can bypass `load_dictionary` if the dictionary is already attached is untested.

3. **Mapping and Aggregation Conflicts**:
   - Trajectory R20 shows `map_lines` invalidates `source_rows` (deliverable). If the deliverable is `source_rows`, skip `map_lines` and `aggregate`.

4. **Period Handoff Dependencies**:
   - Trajectory R18 confirms `period_expanded` is required for "Period handoff," but whether `expand_account` or `expand_store` are also mandatory is untested.

---

## Key Constraints
- **Publication**: Only attempt `publish` when the deliverable output is in `available_outputs`.
- **Voided Operations**: Applying a tool with missing prerequisites or already completed outputs voids the candidate and ends the order.
- **Work Units**: Use `inspect` to confirm remaining work units before costly operations (e.g., `map_lines`, `aggregate`).

---

## Example Workflow for `store_totals`
1. Inspect → Confirm `source_rows` is missing.
2. Expand `store` and `period` groups to unlock `source_rows`.
3. Load dictionary (`load_dictionary`).
4. Map lines (`map_lines`) to produce `mapped_rows`.
5. Aggregate (`aggregate`) to generate `store_totals`.
6. Publish.
```