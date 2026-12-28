

## Publish Rule
If required_output not in available_outputs, publication is rejected.

## Index Accounts Prerequisite
If dictionary_attached not present, index_accounts operation fails.

## Operation Reapplication
If operation already in episode_completed_operations, reapplication voids candidate.

If operation is map_lines and dictionary_attached is not present, then candidate_void.

If operation is aggregate and required_output is not store_totals, then candidate_void.

If operation is publish and source_rows is not present, then publication_rejected.

If operation is map_lines and required_output is not mapped_rows, then candidate_void.

If required_output is mapped_rows, then index_accounts must be called after load_dictionary and inspect, expand_period must be called after load_dictionary, and map_lines must be called after index_accounts and load_dictionary, followed by publish.

If required_output is store_totals, then aggregate must be called after load_dictionary, map_lines, and expand_period.
