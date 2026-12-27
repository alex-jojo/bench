---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer dependencies from target outputs. For assemble_unit, follow: treat_core → form_core → activate_joint → shape_joint → assemble_unit. For delivery, complete: calibrate_bench → tune_unit → package_unit → deliver. Use starting stock (treat_core, activate_joint, shape_joint, form_core) as direct inputs where applicable. Always inspect after processing to confirm outputs and remaining resources.

### Validation Checkpoints
- Check available_outputs before each step. Do not skip or reorder processing.
- Verify all required outputs are present before submission.
- Use `inspect` to confirm outputs and resources after each step.
- Avoid reprocessing completed operations.
- For submission: Only use `finish_work_order` when calibrate_bench and all prerequisites are validated.

DO NOT repeat completed operations. Use `inspect` to confirm available_outputs and remaining resources after each processing step. For direct outputs (e.g., activate_joint), inspect and submit immediately if no further processing is required.
