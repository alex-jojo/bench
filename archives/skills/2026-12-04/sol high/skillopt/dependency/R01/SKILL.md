

### Plan backward from the requested deliverable
Start with `required_output` and work backward through its prerequisites. Reuse supplied and completed work, and run only the missing operations in prerequisite order. Mapping replaces `source_rows` with `mapped_rows`; aggregation replaces `mapped_rows` with `store_totals`. Do not process past the requested stage. As soon as the current worksheet contains the exact requested output and meets the delivery conditions, call `publish` without further processing or inspection. Publication ends the order.

### Follow the prerequisite chains
Open only the outermost remaining group: period → store → account. Skip layers already opened. Opening the account layer yields both `account_expanded` and `source_rows`. The index and dictionary path is independent of group expansion: if `load_dictionary` is needed, first reuse or build `account_index` with `index_accounts`. Run `map_lines` only when `source_rows`, `account_index`, and `dictionary_attached` are present. Run `aggregate` only when `mapped_rows` is present.

### Track current outputs and completed operations separately
Initialize worksheet state from `starting_stock` and update it from the latest `available_outputs`. Before processing, confirm that all prerequisites are present and the operation has not already been performed by the supplier or on this order. A consumed or replaced output does not make its single-use producer eligible to run again. Call `inspect` only to resolve a specific uncertainty that affects the next legal action; it costs a call even though it costs no work units.

### Check the work-unit budget
Before starting the planned processing, verify that the missing operations fit within the remaining work units. Update the budget from processing responses. Each applied processing operation costs one work unit; `publish` costs a call but no work units.
