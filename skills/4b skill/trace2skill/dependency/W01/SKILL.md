---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: form_core → activate_joint → shape_joint → assemble_unit → finish_work_order. Verify each output is produced before proceeding. Check starting stock via inspection. Execute shape_joint on activated_joint output. Submit via finish_work_order when shaped_joint is produced. DO NOT skip inspection steps. Always check available_outputs after form_core and before submission. Use calibrate_bench when fixture calibration is required. Apply learned dependencies in order from work-order history. Submit immediately after required output.

Check starting_stock for treat_core before form_core. Follow this exact sequence: treat_core → form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → finish_work_order. Use inspect() after each operation to verify outputs. DO NOT skip inspection steps, repeat completed operations, or use incorrect submission tools.

If treat_core is missing from starting_stock, fail the work order immediately. Only submit with all required outputs in the specified order and verified by inspect().
