---
name: dependency-r02-r20
description: |
  Execute core data processing pipeline with dictionary initialization for source_rows deliverable
---

### Core Data Processing Pipeline

**Purpose**  
Execute the essential data processing sequence to generate source_rows deliverable, incorporating dictionary initialization for accurate mapping and aggregation.

**When to Use**  
When the target deliverable is 'source_rows' and the workflow requires dictionary attachment, account indexing, and multi-step expansion/mapping.

**Inputs / Expected Context**  
- `starting_stock` must include supplier batch and unprocessed data  
- No prior `dictionary_attached` or `account_index` outputs  
- Available tools: `expand_period`, `expand_store`, `expand_account`, `map_lines`, `aggregate`

**Workflow**  
1. [reuse skill: load-dictionary-and-index-accounts | when: dictionary initialization | provides: dictionary_attached, account_index]  
2. Expand period group to prepare for temporal filtering  
3. Expand store group to establish location context  
4. Expand account group to reveal detailed financial breakdowns  
5. Map lines to associate postings with reporting structure  
6. Aggregate results to produce final source_rows deliverable  

**Verification**  
Confirm `source_rows` appears in `available_outputs` after successful aggregation, with all prerequisite outputs (`dictionary_attached`, `account_index`, `period_expanded`, `store_expanded`, `account_expanded`, `mapped_rows`) validated through `inspect`.

**Constraints / Guardrails**  
- Requires `starting_stock` to contain supplier batch  
- Fails if any prerequisite outputs are missing  
- Publication fails without explicit `source_rows` validation  
- Cannot reapply `load_dictionary` or `index_accounts` after reuse  

**Output**  
Provides fully processed `source_rows` deliverable with complete accounting context, ready for publication
