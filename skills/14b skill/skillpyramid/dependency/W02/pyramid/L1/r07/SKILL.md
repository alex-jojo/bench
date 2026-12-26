---
name: dependency-w02-r07
description: |
  Provisional Skill: **Joint-Activation and Unit Assembly Sequence for Product-Nova** with prerequisite validation
---

### Provisional Skill: **Joint-Activation and Unit Assembly Sequence for Product-Nova**

**Observed Conditions & Supported Rules**  
- The trajectory successfully produced `product-nova` by completing the sequence:  
  `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `finish_work_order`.  
- Starting stock included pre-existing outputs (`form_core`, `calibrate_bench`, `treat_core`), so these steps were not repeated.  
- All operations completed without irreversible failure, and submission via `finish_work_order` was accepted.  

**Applicability**  
- This sequence satisfies the acceptance rule for `product-nova` by generating required outputs in a valid order.  
- Independent operations (e.g., `calibrate_bench`, `package_unit`) were not needed here, as their outputs were already present or not required.  

**Unresolved Cases**  
- **Untested Possibility**: Could `shape_joint` precede `activate_joint`? The evidence does not rule this out, but the observed success depends on the current order.  
- **Evidence-Ruled-Out**: Repeating steps (e.g., re-activating a joint) would scrap the workpiece, as per the "single-use processing" rule.  

**Preserved Alternatives**  
- Other sequences (e.g., `tune_unit` before `assemble_unit`) might work if prerequisites differ, but this instance does not test them.  
- The role of `calibrate_bench` in the starting stock suggests it may not be required for this product variant.  

**Conclusion**  
This trajectory establishes a valid path for `product-nova` but does not confirm universal dependencies. Future tasks should test alternative orders and verify if pre-existing outputs can be reused across variants.

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
   - Validate all tool prerequisites for the entire sequence
2. Execute `activate_joint` to produce `output:activate_joint`
3. Execute `shape_joint` to produce `output:shape_joint`
4. Execute `assemble_unit` to produce `output:assemble_unit`
5. Execute `tune_unit` to produce `output:tune_unit`
6. Submit via `finish_work_order` to complete the work order.
