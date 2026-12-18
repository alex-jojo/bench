---
name: dependency-r10-r07
description: |
  Sequential Processing for Store Totals with Group Expansion
---

### Sequential Processing for Store Totals with Group Expansion  
**Purpose**  
Generate `store_totals` by first expanding the store group and then executing mapping and aggregation steps.  

**When to Use**  
When the deliverable requires expanding the store group (`store_expanded`) as the first step, followed by mapping and aggregation to produce `store_totals`.  

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- The `store_expanded` output must already be available (from `expand_store`)  
- No prerequisites like `mapped_rows` or `account_index` required for this atomic step  

**Workflow**  
1. **Expand the store group**:  
   [reuse skill: expand-group-and-publish | when: need to expand store group | provides: store_expanded]  
2. **Map lines**: Use `map_lines` to generate `mapped_rows` from the expanded data.  
3. **Aggregate totals**: Apply `aggregate` to produce `store_totals` from `mapped_rows`.  
4. **Publish**: Finalize the worksheet with `publish` once all required outputs are present.  

**Verification**  
Confirm `store_expanded` is in `available_outputs` before mapping. Validate `store_totals` is generated successfully before publishing.  

**Constraints / Guardrails**  
- **Single Expansion**: This operation is strictly for expanding the store group. Other expansions must be handled in separate skills.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `mapped_rows` or `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `store_totals` deliverable and a finalized worksheet ready for submission.
