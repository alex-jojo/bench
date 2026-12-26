

### Reusable Skill: **Targeted Expansion and Processing for Deliverables**

#### **Rule:**
To complete a work order, identify the **required output** and execute the **minimal sequence of operations** needed to produce it, respecting dependencies and prerequisites. Prioritize expansions (`expand_account`, `expand_period`, `expand_store`) and processing steps (`index_accounts`, `map_lines`, `aggregate`) in the order required by the deliverable, then publish.

#### **Applicability:**
- **Account handoff** (`account_expanded`): Use `expand_account` directly.
- **Period/Store handoff** (`period_expanded`, `store_expanded`): Expand the relevant group (e.g., `expand_period` for period).
- **Reporting-line detail** (`mapped_rows`): Sequence `index_accounts` → `expand_store` → `map_lines`.
- **Store totals** (`store_totals`): Sequence `index_accounts` → `map_lines` → `aggregate`.
- **Source posting register** (`source_rows`): Expand `account`, `period`, and `store` groups.
- **Dictionary attachment** (`dictionary_attached`): Use `load_dictionary` if missing.

#### **Dependencies:**
- Expansions (`expand_*`) must be applied to **exposed groups** (e.g., `account_expanded` must be present before `map_lines` can use it).
- `index_accounts` requires `account_expanded` and `dictionary_attached`.
- `map_lines` depends on `account_index` and `source_rows`.
- `aggregate` requires `mapped_rows`.

#### **Unresolved Cases:**
- **Order of expansions**: If multiple expansions are required (e.g., `account`, `period`, `store`), prioritize based on deliverable. For `source_rows`, expand all three; for `store_totals`, expand `store` last.
- **Dictionary attachment**: If `dictionary_attached` is missing, use `load_dictionary` before `index_accounts` (as in R06).

#### **Counterexamples:**
- **Failed R11**: Attempted `expand_period` without `dictionary_attached` (prerequisite for `index_accounts` in some workflows).
- **Failed R12**: Ran `index_accounts` without `account_expanded` (required input).
- **Failed R18**: Published before completing `source_rows` (required for `source_rows` deliverable).

#### **Efficiency Tip:**
Use `inspect` to verify available outputs before acting to avoid redundant steps or voiding the order. Always publish **only when the required output is fully materialized** (e.g., `store_totals` must exist for publication). 

**Example:** For `store_totals`, follow:  
`index_accounts` → `map_lines` → `aggregate` → `publish`.