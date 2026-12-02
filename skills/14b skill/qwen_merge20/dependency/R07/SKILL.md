

```markdown
# Synthesized Skill: Data Materialization and Processing Workflow

## Application Procedure
1. **Inspect** the worksheet to identify available outputs and required deliverables.
2. **Materialize Dependencies**:
   - For `period_expanded`: Use `expand_period` directly (no prerequisites).
   - For `account_expanded`: Use `expand_account` (no prerequisites).
   - For `store_expanded`: Use `expand_store` (no prerequisites).
3. **Preprocess Data**:
   - If `dictionary_attached` is missing, use `load_dictionary` before `index_accounts`.
   - If `account_index` is required, execute `index_accounts` after ensuring `dictionary_attached`.
   - If `source_rows` is required, execute `expand_store` first.
4. **Map and Aggregate**:
   - Use `map_lines` only after `source_rows` and `account_index` are available.
   - Use `aggregate` only after `mapped_rows` is generated.
5. **Publish** when the worksheet meets the requested deliverable (e.g., `mapped_rows`, `store_totals`, `account_index`).

## Conditional Rules
### Output-Specific Requirements
- **`period_expanded`**:
  - Use `expand_period` directly. No prior steps required.
- **`account_expanded`**:
  - Use `expand_account` directly. No prior steps required.
- **`store_expanded`**:
  - Use `expand_store` directly. No prior steps required.
- **`account_index`**:
  - Requires `dictionary_attached` (attach via `load_dictionary` if missing).
  - Use `index_accounts` after `dictionary_attached` is available.
- **`mapped_rows`**:
  - Requires `source_rows` (via `expand_store`) and `account_index` (via `index_accounts`).
  - Use `map_lines` only after both prerequisites are satisfied.
- **`store_totals`**:
  - Requires `mapped_rows` (via `map_lines`).
  - Use `aggregate` after `mapped_rows` is available.

### Conflict Resolution
- **Order Independence**: Independent operations (e.g., `expand_account` and `expand_period`) can be reordered without affecting success.
- **Single-Use Processing**: Reapplying an operation (e.g., `expand_store` after `store_expanded` exists) voids the candidate and ends the order.
- **Prerequisite Checks**: If a tool fails due to missing prerequisites (e.g., `map_lines` without `source_rows`), the candidate is voided. Always verify prerequisites via `inspect` before applying tools.

## Unresolved Cases
1. **Dependency Ambiguity**:
   - Whether `expand_store` requires prior `index_accounts` or `expand_account` (tested in R13 but unresolved).
   - Whether `map_lines` can bypass `index_accounts` if `account_expanded` or `dictionary_attached` is sufficient (untested).
2. **Optimal Sequencing**:
   - Whether `expand_store` alone suffices for deliverables requiring `source_rows` (R20 suggests it might, but publication failed despite `source_rows` being present).
   - Whether `load_dictionary` is redundant if `dictionary_attached` is in `starting_stock` (R14 shows it voids the candidate).
3. **Tool Redundancy**:
   - Whether `expand_account` or `expand_period` are ever required for tasks where `account_expanded` or `period_expanded` is already in `starting_stock` (untested in most cases).
   - Whether `inspect` is strictly necessary for tool selection (R02 shows it aids but is not mandatory).

## Key Constraints
- **Work Unit Efficiency**: Prioritize minimal calls by reusing existing outputs (e.g., `source_rows` from `expand_store`).
- **Voiding Rules**: Never reuse operations already applied (e.g., `expand_store` after `store_expanded` exists).
- **Publication Triggers**: Publish only when the worksheet meets the deliverable (e.g., `mapped_rows`, `store_totals`).
```

This skill synthesizes all 20 instances into a structured workflow, emphasizing required steps, conditional dependencies, and unresolved ambiguities while adhering to the task rules. It balances concrete guidance with preservation of untested edge cases.