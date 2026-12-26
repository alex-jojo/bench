

## Dependency Rules
- **map_lines** requires **source_rows** (via **expand_store** or starting_stock) and **dictionary_attached** (from **load_dictionary** if not in starting_stock)
- **index_accounts** requires **source_rows** (via **expand_store** or starting_stock)
- **aggregate** requires **mapped_rows** (from **map_lines**)
- **expand_account**, **expand_period**, and **expand_store** must all be completed to generate **source_rows** or **mapped_rows**
- **load_dictionary** is mandatory if **dictionary_attached** is not in starting_stock or required by **map_lines**

## State Transition Rules
- **expand_account** → adds **account_expanded** to available_outputs
- **expand_period** → adds **period_expanded** to available_outputs
- **expand_store** → adds **source_rows** and **store_expanded** to available_outputs
- **map_lines** → replaces **source_rows** with **mapped_rows** in available_outputs
- **publish** → ends the work_order when required_output is present in available_outputs and no unprocessed groups remain

## Ordering Constraints
- **publish** must be final action and has highest precedence
- **expand_account** and **expand_period** must precede **expand_store**
- **expand_store** must precede **map_lines** and **index_accounts**
- **load_dictionary** must precede **map_lines** if **dictionary_attached** is not in starting_stock
- **expand_period** is required if **period_expanded** is not in starting_stock and is the required_output

## Publication Rules
- **publish** is valid only if **required_output** is present in available_outputs and no unprocessed groups remain
- If **required_output** is present but unprocessed groups exist, **publish** is rejected with **publication_rejected** status
