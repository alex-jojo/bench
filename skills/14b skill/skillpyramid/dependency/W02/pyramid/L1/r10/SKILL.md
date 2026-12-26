---
name: dependency-w02-r10
description: |
  Provisional Skill: Product-Nova Assembly Workflow
---

### Provisional Skill: Product-Nova Assembly Workflow

**Supported Rules**:  
To produce a qualified `product-nova`, the trajectory establishes that the following sequence of operations is required:  
1. **treat_core** → 2. **activate_joint** → 3. **form_core** → 4. **shape_joint** → 5. **calibrate_bench** → 6. **assemble_unit** → 7. **tune_unit** → 8. **finish_work_order**.  

**Applicability**:  
- All outputs (`output:treat_core`, `output:activate_joint`, `output:form_core`, `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`) must be generated for `product-nova` acceptance.  
- The submission tool `finish_work_order` is used, confirming the target was explicitly stated in the work order.  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences or omitted steps (e.g., reordering operations, skipping `calibrate_bench` if redundant) are not ruled out by this single example.  
- **Evidence-Ruled-Out Cases**: None—this trajectory does not demonstrate failures or constraints that invalidate the observed steps.  

**Observations**:  
- All operations completed successfully, with no irreversible failures or scrapping.  
- The work order ended optimally with 8 calls (minimum required) and 7 work units spent.  

**Note**: This skill is provisional and context-specific to the `product-nova` target. Independent operations (e.g., `inspect`) or alternative dependencies may exist in other configurations.

## Workflow
1. Execute `treat_core` to generate `output:treat_core`  
2. Execute `activate_joint` to generate `output:activate_joint`  
3. [reuse skill: validate-prerequisites | when: form_core execution | provides: prerequisite validation]  
4. Execute `form_core` to generate `output:form_core`  
5. [reuse skill: validate-prerequisites | when: shape_joint execution | provides: prerequisite validation]  
6. Execute `shape_joint` to generate `output:shape_joint`  
7. [reuse skill: validate-prerequisites | when: calibrate_bench execution | provides: prerequisite validation]  
8. Execute `calibrate_bench` to generate `output:calibrate_bench`  
9. [reuse skill: validate-prerequisites | when: assemble_unit execution | provides: prerequisite validation]  
10. Execute `assemble_unit` to generate `output:assemble_unit`  
11. [reuse skill: validate-prerequisites | when: tune_unit execution | provides: prerequisite validation]  
12. Execute `tune_unit` to generate `output:tune_unit`  
13. Submit using `finish_work_order` to complete the product-nova
