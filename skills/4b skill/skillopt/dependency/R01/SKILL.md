

publish is only allowed if required_output is present in available_outputs.

if required_output is account_index and account_index is missing, then call index_accounts after inspect and before publish

if required_output is store_expanded and store_expanded is missing, then call expand_store after expand_period and inspect and before publish

if required_output is mapped_rows and mapped_rows is missing, then call map_lines after load_dictionary and index_accounts and before publish
