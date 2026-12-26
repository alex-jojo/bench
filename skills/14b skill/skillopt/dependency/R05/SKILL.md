

## Dependencies
- **expand_store** requires: [account_expanded, period_expanded] → produces: [store_expanded, source_rows]
- **index_accounts** requires: [source_rows] → produces: [account_index]
- **map_lines** requires: [account_index, dictionary_attached, source_rows] → produces: [mapped_rows]
- **aggregate** requires: [mapped_rows] → produces: [store_totals]
- **load_dictionary** requires: [] → produces: [dictionary_attached]
- **expand_period** requires: [expand_account] → produces: [period_expanded]
- **publish** requires: [required_output] → ends order

## State Transitions
- **expand_account** → adds **account_expanded**
- **expand_period** → adds **period_expanded**
- **expand_store** → adds **store_expanded**, **source_rows**
- **load_dictionary** → adds **dictionary_attached**
- **index_accounts** → adds **account_index**
- **map_lines** → replaces **source_rows** with **mapped_rows**
- **aggregate** → replaces **mapped_rows** with **store_totals**

## Ordered Decisions
1. **account_index**: inspect → expand_store → index_accounts → publish
2. **period_expanded**: inspect → expand_account → expand_period → publish
3. **mapped_rows**: expand_store → index_accounts → load_dictionary → map_lines → publish
4. **store_totals**: expand_store → index_accounts → load_dictionary → map_lines → aggregate → publish
5. **source_rows**: expand_store → publish
6. **dictionary_attached**: load_dictionary → publish

## Selection Constraints
- **expand_* operations** require their corresponding group to be exposed
- **map_lines** requires **account_index**, **dictionary_attached**, and **source_rows**
- **aggregate** requires **mapped_rows**
- **publish** is blocked until **required_output** is explicitly in available_outputs
- **inspect** is optional but reveals available resources
- **expand_store** requires **account_expanded** and **period_expanded**
