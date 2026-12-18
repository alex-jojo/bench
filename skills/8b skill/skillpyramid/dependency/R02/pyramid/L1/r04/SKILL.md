---
name: dependency-r02-r04
description: |
  Generate account_index via reusable dictionary loading and indexing foundation
---

### Direct Account Index Generation with Attached Dictionary

**Purpose**  
Produce `account_index` directly by reusing the foundational dictionary loading and indexing capability, ensuring minimal calls while maintaining required outputs.

**When to Use**  
When `dictionary_attached` is already available in `starting_stock` and the deliverable is `account_index` without requiring intermediate expansions.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch.  
- `dictionary_attached` must already be present in `available_outputs` from prior processing.  

**Workflow**  
1. **Reuse Foundation**: [reuse skill: load-dictionary-and-index-accounts | when: dictionary_attached is available | provides: dictionary_attached and account_index]  
2. **Publish**: Use `publish` to submit the worksheet with `account_index` as the terminal deliverable.  

**Verification**  
Confirm `account_index` is present in `available_outputs` and published as the final output. Ensure no redundant operations are applied.  

**Constraints / Guardrails**  
- Requires `dictionary_attached` to be pre-existing; expansions like `expand_account` may be required otherwise.  
- Fails if `load-dictionary-and-index-accounts` or `index_accounts` are already applied.  

**Output**  
Provides `account_index` directly after `dictionary_attached` is confirmed, enabling efficient task completion with minimal calls.
