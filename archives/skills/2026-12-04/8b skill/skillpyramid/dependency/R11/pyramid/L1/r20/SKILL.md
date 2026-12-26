---
name: dependency-r11-r20
description: |
  Ensure required outputs are fully processed and available before publication with proper expansion.
---

### Ensure Proper Expansion Before Publication

**Purpose**  
Validate that group expansion outputs (account_expanded, store_expanded, period_expanded) are generated and properly processed before publication, ensuring deliverables meet specifications.

**When to Use**  
Use this skill when the deliverable requires materialized group expansions (account, store, or period) as prerequisites for subsequent processing (e.g., mapping, aggregation). It ensures outputs are fully prepared before publication.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `dictionary_attached`).  
- The deliverable requires one of the expanded group outputs (`account_expanded`, `store_expanded`, or `period_expanded`).  
- No intermediate steps (e.g., mapping, indexing, or aggregation) are required for the deliverable.  

**Workflow**  
1. **Expand Required Group**:  
   [reuse skill: expand-group-output | when: group expansion needed | provides: expanded group output]  
2. **Verify Expansion Output**: Confirm the target expanded output (e.g., `period_expanded`) appears in `available_outputs`.  
3. **Proceed with Processing**:  
   - Use `map_lines` to generate `mapped_rows` from the expanded output.  
   - Apply `aggregate` to produce `store_totals` if needed.  
4. **Publish Worksheet**: Finalize publication only after all prerequisites are validated.  

**Verification**  
- Confirm the expanded group output (e.g., `period_expanded`) is present in `available_outputs`.  
- Validate that subsequent steps (mapping, aggregation) execute without errors.  
- Ensure publication succeeds with no missing prerequisites or formatting issues.  

**Constraints / Guardrails**  
- Only supports single-group expansion as a prerequisite; multiple expansions are not handled.  
- Requires the deliverable to explicitly depend on one of the three expanded group outputs.  
- The expanded output must be fully materialized before proceeding to mapping or aggregation.  

**Output**  
- The expanded group output (`account_expanded`, `store_expanded`, or `period_expanded`) materialized on the worksheet.  
- The deliverable is published only after all required processing steps are validated.
