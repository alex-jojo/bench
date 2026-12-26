

## Core Rules

**Publication Dependency Rule**: `publish` can only succeed if the task's `required_output` is present in `available_outputs` at submission time (failure R18, success R05).

**Operation Reuse Rule**: Applying an operation already in `starting_stock` permanently voids the candidate (failure R13/R14).

**Output Production Rule**: `load_dictionary` must be executed to produce `dictionary_attached` when required (failure R19), which requires `account_index` in available_outputs (failure R12).

**Expansion Order Rule**: Nested group expansion must proceed outermost to innermost. `expand_account` must precede publication (failure R18).

## Tool Dependencies

- **expand_store** requires `period_expanded` in available_outputs (failure R11, success R02)
- **load_dictionary** requires `account_index` in available_outputs (failure R12, success R02)
- **map_lines** requires both `account_expanded` AND `dictionary_attached` in available_outputs (failure R15/R16, success R02)
- **aggregate** is only valid when required_output == `store_totals` (failure R17, success R03)

## State Transitions

**State Transitions**: `publish` is valid only if:
1. Required_output is present in starting_stock (failure R18)
2. No processing steps have been applied (failure R18)

**Selection Constraints**: `aggregate` produces `store_totals` exclusively (failure R17, success R03).

**Tool Outputs**: 
- `expand_account` → adds `account_expanded` and `source_rows` (success R06)
- `expand_period` → adds `period_expanded` (success R06)
- `expand_store` → adds `store_expanded` (success R06)
- `index_accounts` → adds `account_index` (success R06)
- `load_dictionary` → adds `dictionary_attached` (success R06)
- `map_lines` → replaces `source_rows` with `mapped_rows` (success R06)
- `aggregate` → replaces `mapped_rows` with `store_totals` (success R06)

## Ordered Processing

1. Inspect first to confirm available_outputs and resources (success R07)
2. Expand groups in sequence: period → store for store_expanded; account for account_index (success R07)
3. Load dictionary before mapping or aggregating (success R07)
4. Execute: `index_accounts` → `map_lines` → `aggregate` in dependency order (success R07)
5. Publish only when required_output is present in available_outputs (failure R18, success R05)
