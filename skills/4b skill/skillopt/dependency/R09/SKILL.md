

inspect is a prerequisite for all operations
expand_account must precede index_accounts
load_dictionary must precede map_lines
aggregate must follow map_lines
publish requires all required outputs to be present

If required_output is source_rows, do not apply map_lines or aggregate. These tools are irrelevant for this output.

index_accounts can only be called if dictionary_attached is present.

If required_output is store_totals, apply aggregate. Applying map_lines is invalid.
