

**Ordered Processing Sequence**
- Required flow: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver
- Outputs in starting_stock allow skipping corresponding steps
- deliver requires all 6 intermediate outputs

**Processing Prerequisites**
- assemble_unit requires: [output:form_core, output:shape_joint]
- calibrate_bench requires: [output:assemble_unit, output:shape_joint]
- tune_unit requires: [output:calibrate_bench, output:assemble_unit]
- form_core requires: [output:treat_core] (input prerequisite)
- shape_joint requires: [output:activate_joint] (input prerequisite)

**Submission Requirements**
- finish_work_order/deliver requires: [output:package_unit, output:calibrate_bench] + all core/assembly outputs
- deliver must be final step with all 6 intermediate outputs present

**Critical Constraints**
- No-reprocessing rule: If output exists in starting_stock, skip corresponding processing step (repeating scrapps workpiece)
- Single-use operations: Repeating any completed step ends order with scrapped workpiece
