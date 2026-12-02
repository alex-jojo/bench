---
name: dependency-r02-r14
description: |
  Prerequisite Expansion for Dictionary Attachment with Reused Indexing Workflow
---

### Prerequisite Expansion for Dictionary Attachment with Reused Indexing Workflow

**Observations from Trajectory R14**  
- Attempting `load_dictionary` failed immediately after only `expand_period` was completed, suggesting that incomplete expansions (missing `expand_account`/`expand_store`) may have caused the void.  
- The terminal outcome confirms that processing steps must respect dependencies: `load_dictionary` likely requires all exposed groups (account, period, store) to be expanded first, as per the tool's implicit prerequisites.  

**Supported Rule**  
- **Untested possibility**: Expanding all three groups (`expand_account`, `expand_period`, `expand_store`) *before* `load_dictionary` might succeed (not confirmed here).  
- **Evidence rules out**: Calling `load_dictionary` without fully expanding all required groups (as in R14) permanently voids the candidate.  

**Unresolved Cases**  
- Whether partial expansions (e.g., only `expand_account` and `expand_store`) suffice for `load_dictionary` remains untested.  
- The trajectory does not confirm if `map_lines` or `index_accounts` are required prior to dictionary attachment.  

**Applicability**  
This rule applies to tasks requiring dictionary attachment in workflows with nested group expansions. Future steps should prioritize full group expansion before dictionary operations.

## Workflow
1. Apply `expand_account` to open the account group
2. Apply `expand_period` to open the period group
3. Apply `expand_store` to open the store group
4. Apply `load_dictionary` to attach the account dictionary
5. [reuse skill: index-accounts-map-lines | when: source_rows and dictionary_attached are present | provides: mapped_rows]

## Constraints / Guardrails
- Requires all three groups (`account`, `period`, `store`) to be expanded before `load_dictionary`
- Cannot be applied if `dictionary_attached` already exists
- Avoids redundant operations by assuming no prior expansions or dictionary attachment

## Verification
Confirm `mapped_rows` appears in `available_outputs` after the reuse step completes, and `dictionary_attached` is successfully applied after all expansions.
