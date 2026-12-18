# Account Index Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the batch index linking source accounts to supplier record keys by attaching the account dictionary and executing the index operation.

## Possible Strategies
1. Attach the account dictionary using `load_dictionary` to enable supplier record linkage
2. Execute `index_accounts` to build the required account index from the base worksheet
3. Verify outputs via `inspect` before final publication

## Retrieved Lessons
- **load-dictionary**: Dictionary attachment is strictly required before indexing operations
- **dependency-r05-r14**: Indexing requires dictionary attachment as a prerequisite
- **dependency-r05-r01**: Store expansion may be optional if source rows are preloaded

## Execution Checklist
- [ ] Call `load_dictionary` to produce `dictionary_attached` (1 call, 1 work unit)
- [ ] Use `inspect` to verify `dictionary_attached` appears in `available_outputs` (1 call)
- [ ] Call `index_accounts` to produce `account_index` (1 call, 1 work unit)
- [ ] Use `inspect` to confirm `account_index` is in `available_outputs` (1 call)
- [ ] Call `publish` to submit the worksheet with `account_index` (1 call)

## Cautions
- Dictionary attachment is strictly required before indexing (failure voids candidate)
- Limited work units (2) and calls (4) require efficient processing
- Cannot reapply `load_dictionary` or `index_accounts` after failure
- Ensure `account_index` is verified before publication

Current observations and environment feedback always override this skill.