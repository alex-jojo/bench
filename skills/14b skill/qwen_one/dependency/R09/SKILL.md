

### Reusable Skill: **Targeted Expansion and Processing for Required Outputs**

#### **Supported Rules**
1. **Identify Required Output**: Determine the target output (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`) from the work order's `required_output` field.
2. **Check Starting Stock**: Use pre-existing outputs in `starting_stock` to skip redundant steps (e.g., if `store_expanded` is already present, avoid calling `expand_store`).
3. **Prerequisite-Driven Workflow**:
   - **Expansions**: Use `expand_store`, `expand_period`, or `expand_account` to materialize keys (`store_expanded`, `period_expanded`, `account_expanded`) if required.
   - **Dictionary Attachment**: Call `load_dictionary` to attach the account dictionary if `dictionary_attached` is needed.
   - **Mapping**: Use `map_lines` to assign reporting lines to postings, requiring `account_index` and `dictionary_attached` as prerequisites.
   - **Aggregation**: Use `aggregate` to produce `store_totals` after `mapped_rows` and expansions are complete.
4. **Publish When Ready**: Submit via `publish` only when the worksheet meets the `required_output` and all dependencies are satisfied.

#### **Applicability**
- **Success Cases**: 
  - R03 (Account handoff): Expanded `store`, `period`, and `account` sequentially.
  - R05 (Reporting-line detail): Loaded dictionary, expanded `account`, then mapped lines.
  - R07 (Store close schedule): Loaded dictionary, mapped lines, then aggregated.
- **Failed Cases**:
  - R11, R12, R13, R14: Attempted expansions or processing without prerequisites (e.g., `expand_period` before `account_index`), leading to voided candidates.
  - R18, R19, R20: Published prematurely without meeting `required_output` (e.g., `source_rows` missing in R18).

#### **Unresolved Alternatives**
- **Order Flexibility**: Some steps (e.g., `expand_store` vs. `expand_period`) may be reordered if dependencies are met, but this requires validation.
- **Redundant Steps**: If `account_index` is in `starting_stock`, `index_accounts` can be skipped, but this depends on the work order's initial state.

#### **Key Observations**
- **Efficiency**: Optimal workflows (e.g., R03, R05) used 4 steps (including `publish`) by prioritizing prerequisites.
- **Failure Mode**: Premature `publish` or missing prerequisites (e.g., R11's `expand_period` without `account_index`) caused rejections or voids.
- **Tool Dependencies**: 
  - `map_lines` requires `account_index` and `dictionary_attached`.
  - `aggregate` depends on `mapped_rows` and expansions.

#### **Action Plan**
1. **Inspect** the worksheet to confirm available outputs and remaining resources.
2. **Sequence Operations** to build required outputs in dependency order (e.g., `expand_store` → `expand_period` → `expand_account` → `map_lines` → `publish` for `mapped_rows`).
3. **Avoid Redundancy**: Skip steps where outputs are already in `starting_stock`.
4. **Validate Before Publishing**: Ensure the worksheet meets the `required_output` and all dependencies are fulfilled.