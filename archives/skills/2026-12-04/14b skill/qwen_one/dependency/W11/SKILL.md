

### Reusable Skill: Processing Dependencies and Submission Logic

#### **Rules and Applicability**
1. **Direct Output Production**  
   - To produce a **single required output** (e.g., `output:treat_core`, `output:form_core`), use the corresponding tool directly (e.g., `treat_core`, `form_core`).  
   - **Example**: In R01, `treat_core` was called immediately to produce `output:treat_core` and submit via `finish_work_order`.

2. **Product Delivery Sequence**  
   - For **product delivery** (`delivered`), follow this sequence:  
     `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  
   - **Example**: R08 and R09 succeeded by completing all intermediate steps (shaping, assembly, calibration, tuning, packaging) before calling `deliver`.

3. **Prerequisite Checks**  
   - Use `inspect` to verify available outputs and ensure prerequisites are met before proceeding.  
   - **Example**: R05 used `inspect` after `form_core` to confirm progress before `assemble_unit`.

4. **Submission Timing**  
   - Submit via `finish_work_order` or `deliver` **only when all required outputs are present**.  
   - **Example**: R01 submitted after `treat_core` was produced; R08 submitted after all packaging steps.

#### **Unresolved Cases**
- **Alternative Paths**: Some tools (e.g., `form_core`, `assemble_unit`) may have overlapping dependencies. For instance, `assemble_unit` might require `form_core` (R05) but not always (R02).  
- **Product Acceptance Rules**: The exact acceptance rules for `product-orion` or `delivered` are not explicitly defined in the data, though R08/R09 suggest a fixed sequence.

#### **Counterexamples**
- **Failure on Missing Prerequisites**:  
  - R11 failed because `form_core` was called without prior `shape_joint` (if required).  
  - R12 failed because `shape_joint` was called without prior `form_core`.  
- **Redundant Steps**: R20 failed by reusing `treat_core` after it was already present, violating the "single-use" rule.

#### **Summary**  
Always produce required outputs via their dedicated tools. For product delivery, follow the fixed sequence of operations. Use `inspect` to validate prerequisites and avoid redundant or missing steps. Submit only when all outputs are confirmed.