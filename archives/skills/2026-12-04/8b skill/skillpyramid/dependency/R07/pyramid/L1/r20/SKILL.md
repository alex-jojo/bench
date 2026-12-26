---
name: dependency-r07-r20
description: |
  Ensures source_rows persistence through strategic expansion and mapping
---

### Dependency R07-R20: Source Rows Preservation

**Purpose**  
Guarantees availability of source_rows by leveraging foundational expansion operations and careful mapping sequencing.

**When to Use**  
When the deliverable requires source_rows to remain unaltered until publication, particularly after expansion operations that generate it.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- No pre-existing expanded groups or indexes  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: store expansion needed | provides: expanded groups and account index]  
2. Confirm `source_rows` is available in `available_outputs`  
3. Execute `map_lines` to assign reporting lines  
4. Execute `aggregate` to calculate totals  
5. Verify `source_rows` remains in `available_outputs` before `publish`  

**Verification**  
Check that `source_rows` persists through mapping and aggregation steps. Confirm publication succeeds only when all required outputs are intact.

**Constraints / Guardrails**  
- Must follow group-expansion-indexing-prerequisites to ensure prerequisite outputs  
- Cannot execute mapping/aggregate without confirmed source_rows presence  
- Requires sufficient work units (minimum 5 calls)  
- Failure to preserve source_rows voids the candidate  

**Output**  
Provides the deliverable with source_rows preserved through expansion, mapping, and aggregation operations.
