

## Output Dependency Order
Always apply processing tools in the order their outputs are required for subsequent steps. For example, expand groups before indexing, load dictionaries before mapping, and complete all prerequisites before finalizing.

Execute operations in dependency order: index_accounts → load_dictionary → expand_account/period/store before other transformations

Always inspect available_outputs after each action to verify prerequisites before proceeding with new operations.

Check if the required_output is already present in available_outputs before performing any operation that could generate it
