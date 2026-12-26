---
name: dependency-w01-r09
description: |
  Provisional Skill: Product-Nova Assembly Sequence
---

### Provisional Skill: Product-Nova Assembly Sequence

**Supported Rules**  
To produce a qualified `product-nova`, the following processing sequence is required:  
1. **Form the core**  
   [reuse skill: direct-tool-execution | when: target output is a single tool execution without prerequisites | provides: output:form_core]  
2. **Activate the joint**  
   [reuse skill: direct-tool-execution | when: target output is a single tool execution without prerequisites | provides: output:activate_joint]  
3. **Shape the joint**  
   [reuse skill: direct-tool-execution | when: target output is a single tool execution without prerequisites | provides: output:shape_joint]  
4. **Assemble the unit** (`assemble_unit`) to generate `output:assemble_unit`.  
5. **Calibrate the bench**  
   [reuse skill: direct-tool-execution | when: target output is a single tool execution without prerequisites | provides: output:calibrate_bench]  
6. **Tune the unit** (`tune_unit`) to generate `output:tune_unit`.  
7. Submit using `finish_work_order` when all outputs are available.  

**Applicability**  
- The sequence assumes `output:treat_core` is already present in starting_stock (as noted in the initial state).  
- All steps must be completed in order; reusing outputs is permitted (e.g., `output:form_core` is reused in later steps).  
- The submission tool `finish_work_order` is valid only after all required outputs are generated.  

**Unresolved Cases**  
- **Untested possibilities**: Alternative orders of independent operations (e.g., `calibrate_bench` before `assemble_unit`) are not ruled out by this evidence.  
- **Evidence rules out**: Repeating steps (e.g., re-running `form_core`) or omitting any step in the observed sequence (e.g., skipping `shape_joint`) would invalidate the product-nova acceptance rule.  

**Observations**  
The trajectory confirms that completing all six processing steps in the listed order, with no prior failures, satisfies the product-nova acceptance condition. However, this single example does not prove that other sequences or subsets of steps are invalid.
