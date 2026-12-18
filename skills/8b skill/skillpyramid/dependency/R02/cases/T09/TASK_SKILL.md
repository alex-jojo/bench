# Source Posting Extraction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount by expanding groups and mapping data from the base worksheet.

## Possible Strategies
1. Load the account dictionary and build the account index for field mapping.
2. Sequentially expand period, store, and account groups to unlock hierarchical data access.
3. Validate group expansions and mapping prerequisites before finalizing output.
4. Publish the worksheet once source_rows are confirmed in available_outputs.

## Retrieved Lessons
- **dependency-r02-r08**: Expand period/store/account groups after dictionary/indexing to generate source_rows.
- **sequential-account-expansion**: Follow period → store → account expansion order to comply with group nesting rules.
- **dependency-r02-r06**: Ensure dictionary and index operations complete before mapping lines (though not required here).

## Execution Checklist
- **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary (produces `dictionary_attached`).  
- **Index Accounts**: Use `index_accounts` to build the batch index (produces `account_index`).  
- **Expand Period**: Apply `expand_period` to open the outermost period group.  
- **Expand Store**: Use `expand_store` to open the next store group.  
- **Expand Account**: Execute `expand_account` to unlock account details.  
- **Publish Source Rows**: Submit the worksheet for delivery once `source_rows` appears in `available_outputs`.  

## Cautions
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Expansion order must follow period → store → account to comply with "outermost remaining group" constraints.  
- Publication fails without explicit `source_rows` validation.  
Current observations and environment feedback always override this skill.