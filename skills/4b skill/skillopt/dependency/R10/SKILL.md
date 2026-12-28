

If required_output == 'store_totals', apply 'aggregate'. Applying any other tool results in candidate void.

If required_output == 'mapped_rows', apply 'map_lines'. Applying any other tool results in candidate void.

Ordered decisions: inspect -> [aggregate if required_output is store_totals] -> publish

If required_output == 'mapped_rows', then [inspect, expand_period, index_accounts, expand_account, map_lines, publish] is required and sufficient.
