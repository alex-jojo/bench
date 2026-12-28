

deliver requires all outputs in acceptance rule
- If any required output is missing, deliver action is rejected

calibrate_bench requires form_core and treat_core
- If form_core or treat_core are missing, calibrate_bench cannot be executed

If output:treat_core is present in starting_stock, it must be processed through tool:treat_core. This ensures all required processing steps are explicitly executed.

Steps must be ordered to ensure each operation's inputs are available from previous steps or starting stock.
