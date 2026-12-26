

```markdown
# Unified Skill: Task Execution Workflow for Data Processing

## Application Procedure
1. **Inspect** available outputs and remaining resources to identify prerequisites and deliverable requirements.
2. **Determine required deliverable** (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`) from the work order.
3. **Apply operations in sequence** based on deliverable dependencies, ensuring:
   - No operation is applied if already performed or if prerequisites are unmet.
   - Outputs from `starting_stock` are reused to minimize calls.
4. **Publish** when the worksheet meets the deliverable requirements.

---

## Conditional Rules

### Deliverable-Specific Workflows
| Required Output         | Required Sequence                                                                 | Notes                                                                 |
|-------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| `store_expanded`        | `expand_store`                                                                   | Directly produces the output; no prerequisites.                     |
| `period_expanded`       | `expand_period`                                                                  | Independent of other expansions unless nested.                      |
| `account_expanded`      | `expand_store` → `expand_period` → `expand_account`                             | Outermost groups must be expanded first.                            |
| `mapped_rows`           | `load_dictionary` → `expand_account` → `map_lines`                              | Dictionary must be attached before mapping.                         |
| `dictionary_attached`   | `load_dictionary`                                                                | No prerequisites; single call suffices.                             |
| `account_index`         | `expand_account` → `index_accounts`                                              | Account expansion is required for indexing.                         |
| `store_totals`          | `load_dictionary` → `map_lines` → `aggregate`                                   | Mapping must precede aggregation.                                   |

---

## Precedence and Dependencies
- **`expand_account`** is a prerequisite for:
  - `source_rows` (required for `map_lines`)
  - `account_index`
  - `account_expanded`
- **`load_dictionary`** is a prerequisite for:
  - `index_accounts`
  - `map_lines`
- **`map_lines`** is a prerequisite for:
  - `aggregate` (to generate `store_totals`)

---

## Critical Exceptions and Constraints
- **Avoid** applying `map_lines` if the deliverable explicitly requires `source_rows` (replaces `source_rows` with `mapped_rows`).
- **Do not** use `aggregate` unless `mapped_rows` is already present (fails without `store_totals`).
- **`expand_store`/`expand_period`** are **not** prerequisites for `account_expanded` unless nested in the worksheet.
- **`index_accounts`** **must not** be applied before `load_dictionary` (voids the candidate).

---

## Unresolved Cases
1. **Dependency Variability**: 
   - Whether `expand_store` is required before `expand_account` if `account_expanded` is not nested (untested).
   - If `load_dictionary` can be skipped for `map_lines` if the dictionary is already attached (unconfirmed).
2. **Order Flexibility**:
   - Whether `expand_period` can precede `expand_store` in workflows requiring `account_expanded` (untested).
   - If `index_accounts` is universally required for `load_dictionary` (single example only).
3. **Redundant Steps**:
   - Whether `inspect` calls are strictly necessary (used in examples but not required for success).
   - If `aggregate` can be skipped when `mapped_rows` is the deliverable (untested).

---

## Output Requirements
- **Publish** only when the worksheet contains the required deliverable output (e.g., `store_expanded`, `mapped_rows`).
- **Avoid** voiding operations by:
  - Reusing existing outputs from `starting_stock`.
  - Ensuring all prerequisites are met before applying an operation.
  - Not reapplying operations already performed (single-use rule).

---

## Example Trajectory Mapping
- **R01**: `expand_store` → `publish` (direct path for `store_expanded`).
- **R05**: `load_dictionary` → `expand_account` → `map_lines` → `publish` (for `mapped_rows`).
- **R19**: `load_dictionary` → `publish` (for `dictionary_attached`).

---

## Final Notes
This skill assumes the worksheet structure and dependencies observed in the provided trajectories. For tasks with untested configurations (e.g., nested groups, missing `starting_stock`), additional inspections or alternative sequences may be required.
```