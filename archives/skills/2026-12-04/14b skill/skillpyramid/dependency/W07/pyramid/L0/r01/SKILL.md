---
name: dependency-w07-r01
description: |
  Provisional Skill: Treated Core Production Workflow
---

### Provisional Skill: Treated Core Production Workflow

**Established Rules:**
- The `treat_core` operation is **required** to produce the `output:treat_core` target when no prior processing exists (as shown in this trajectory).
- A successful `treat_core` operation consumes 1 work unit and generates the required output, which can then be submitted via `finish_work_order`.

**Applicability:**
- This applies to work orders targeting `output:treat_core` with no pre-existing processing steps (as per `starting_stock` in this case).

**Unresolved Cases:**
- **Untested possibility:** Whether intermediate steps (e.g., `form_core` or `calibrate_bench`) are ever required for `treat_core` in other configurations (not ruled out here, as this trajectory did not test them).
- **Evidence rules out:** No need for `form_core` or `assemble_unit` in this specific case, as the target was achieved directly via `treat_core`.

**Alternative Explanations Preserved:**
- The necessity of `inspect` steps before submission (observed here) may vary depending on system state or hidden dependencies not tested in this instance.
