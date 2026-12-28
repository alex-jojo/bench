

If required_output is 'mapped_rows', then expand_store → index_accounts → expand_account → map_lines → publish

If required_output is 'store_expanded', then expand_period → expand_store → expand_account → publish

If required_output is 'account_index', then expand_period → expand_store → index_accounts → publish

If required_output is 'account_expanded', then expand_period → expand_store → expand_account → publish

If required_output == 'store_totals', then use 'aggregate'.

If required_output == 'mapped_rows', then use 'map_lines' only if 'dictionary_attached' and 'source_rows' are present.

If required_output == 'source_rows', then 'source_rows' must be in available_outputs.

If required_output is not present in available_outputs, then publish is rejected.

If dictionary_attached is already present, then load_dictionary is invalid.

If dictionary_attached is not present, then expand_account is invalid.

If required_output is 'dictionary_attached', then load_dictionary must be executed before publish

If required_output is 'store_totals', then index_accounts and map_lines must be executed before aggregate, which must be executed before publish
