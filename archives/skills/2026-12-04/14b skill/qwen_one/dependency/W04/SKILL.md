

### Reusable Skill: Processing Dependency and Acceptance Rule Inference

**Rules:**
1. **Target-Specific Output Generation:**
   - For **local outputs** (e.g., `output:treat_core`, `output:form_core`), directly execute the corresponding processing tool (e.g., `treat_core`, `form_core`) if not already present in starting stock. Submit via `finish_work_order` after completion.

2. **Product/Delivery Acceptance Sequence:**
   - For **product delivery** (e.g., `delivered`), the required sequence is:
     ```
     activate_joint → shape_joint → assemble_unit → tune_unit → package_unit → deliver
     ```
     All intermediate outputs (`output:activate_joint`, `output:shape_joint`, etc.) must be generated in order. Missing any step results in `publication_rejected` or `missing_processing_prerequisite`.

3. **Prerequisite Validation:**
   - Use `inspect` to verify available outputs and completed operations before proceeding. For example, `tune_unit` requires prior completion of `calibrate_bench` (as in R08, R09).

4. **Independent Operations:**
   - Tools like `calibrate_bench` (R06) or `tune_unit` (R07) can be executed independently if their prerequisites are met (e.g., no prior steps required for `calibrate_bench`).

**Unresolved Cases:**
- **Product-Specific Rules:** The exact acceptance rules for `product-solis` vs. `product-luma` are not explicitly defined in the trajectories. Both require assembly steps, but differences in required outputs (e.g., `tune_unit` in R05 vs. R19) suggest variant dependencies not fully captured here.
- **Resource Constraints:** Trajectories with `work_units` depletion (e.g., R11) may require prioritizing steps with higher process scores to avoid premature failure.

**Application:**
- For a new work order, first check starting stock and target output. If a product is required, follow the inferred sequence, using `inspect` to validate progress. For local outputs, execute the direct tool if prerequisites are met. Always submit via the specified tool (`finish_work_order` or `deliver`) only after all required outputs are confirmed.