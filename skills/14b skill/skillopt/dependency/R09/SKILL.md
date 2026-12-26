

**Prerequisite Dependencies**
| Tool | Required Output | Evidence |
|---|---|---|
| `expand_period` | `store_expanded` | R11 failure |
| `load_dictionary` | `account_index` | R12 failure |
| `expand_account` | `dictionary_attached`, `store_expanded`, `period_expanded` | R13 failure + success rules |
| `map_lines` | `source_rows`, `account_index`, `dictionary_attached` | R15/R16 failures + success rules |
| `index_accounts` | `source_rows` | success sequence |
| `expand_store` | `base_worksheet` in starting_stock | success rule |

**Execution Exclusions**
1. `expand_account` requires `dictionary_attached` in starting_stock (R13 failure)
2. `load_dictionary` cannot be skipped if `dictionary_attached` is not in starting_stock (R19 failure)
3. `index_accounts` voids candidate if `account_index` is already present (R14 failure)
4. `map_lines` replaces `source_rows` - avoid unless deliverable explicitly requires `mapped_rows` (R20 failure)
5. Processing tools (`expand_`, `map_lines`, `aggregate`, `index_accounts`) consume 1 work unit (success rule)

**Tool Output Requirements**
| Tool | Produces | Required For |
|---|---|---|
| `map_lines` | `mapped_rows` | Deliverables needing reporting line assignments |
| `aggregate` | `store_totals` | Deliverables needing period/store totals |
| `load_dictionary` | `dictionary_attached` | `expand_account` when missing in starting_stock |
| `index_accounts` | `account_index` | `map_lines` execution |
| `expand_store` | `store_expanded` | `expand_period` execution |

**Required Output Sequences**
| Target Output     | Required Sequence                                                                 |
|------------------|----------------------------------------------------------------------------------|
| account_index    | `expand_account` → `index_accounts`                                              |
| period_expanded  | `expand_store` → `expand_period` (requires `store_expanded`)                    |
| mapped_rows      | `index_accounts` → `load_dictionary` → `expand_account` → `map_lines`          |
| store_totals     | `load_dictionary` → `map_lines` → `aggregate`                                    |
| store_expanded   | `expand_store` (requires `base_worksheet` in starting_stock)                     |
