

### Reusable Skill: Sequential Processing with Prerequisite Checks

**Supported Rules:**
1. **Core Treatment First:** If the target requires a treated core (`output:treat_core`) or dependent steps (e.g., `form_core`, `assemble_unit`), prioritize `treat_core` as a prerequisite.  
   - *Applicability:* Trajectories like **R01**, **R02**, **R05**, **R08** show `treat_core` as a foundational step.  
   - *Counterexample:* **R11** failed due to missing `treat_core` before `form_core`.

2. **Core Formation After Treatment:** `form_core` requires `treat_core` (and sometimes `calibrate_bench` in **R08**).  
   - *Applicability:* **R02**, **R08**, **R10** use `form_core` after `treat_core`.  
   - *Counterexample:* **R13** failed due to missing `form_core` before `shape_joint`.

3. **Joint Activation and Shaping:** `activate_joint` and `shape_joint` depend on prior core steps (`treat_core`, `form_core`).  
   - *Applicability:* **R03**, **R04**, **R09** sequence `treat_core` → `form_core` → `activate_joint` → `shape_joint`.  
   - *Counterexample:* **R12** failed due to missing `treat_core` before `activate_joint`.

4. **Assembly and Tuning:** `assemble_unit` and `tune_unit` require completed joints and cores.  
   - *Applicability:* **R08**, **R09**, **R10** chain `assemble_unit` → `tune_unit` after joints.  
   - *Counterexample:* **R14** failed due to missing `assemble_unit` prerequisites.

5. **Packaging and Delivery:** Final steps require all prior outputs.  
   - *Applicability:* **R08**, **R09**, **R10** use `package_unit` and `deliver` after assembly.  
   - *Counterexample:* **R16** failed due to missing `package_unit` prerequisites.

**Unresolved Cases:**  
- **Product-Specific Variations:** Some trajectories (e.g., **R04**, **R05**) require additional steps like `shape_joint` or `assemble_unit` not seen in others.  
- **Optional Prerequisites:** **R08** and **R10** include `calibrate_bench` as a prerequisite for `assemble_unit`, while others skip it.  

**Skill Summary:**  
- **Check Prerequisites:** Use `inspect` to verify available outputs before each step.  
- **Follow Sequences:** Prioritize `treat_core` → `form_core` → joints → assembly → tuning → packaging → delivery.  
- **Adapt to Stock:** If starting stock includes pre-formed cores (e.g., **R02**), skip `treat_core`.  
- **Avoid Missing Steps:** Ensure all prerequisites are completed before attempting a step (e.g., `form_core` after `treat_core`).  

This skill balances efficiency (minimizing calls) with correctness (ensuring prerequisites), adapting to both direct targets and complex product workflows.