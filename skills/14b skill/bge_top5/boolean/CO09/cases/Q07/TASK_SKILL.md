<trajectory_skill id="H02">


### Provisional Skill for Team Assignment

**Observation:**  
If the file path starts with `sdk/tests/payments/`, the team is **`@example/core`**. This is supported by **trajectory H02**, where the path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` was correctly labeled as `@example/core`.

**Unresolved Alternatives:**  
- Other paths in `sdk/src/payments/` or `sdk/tests/payments/` may fall under different teams (e.g., `@example/payments`), but no evidence rules this out.  
- The presence of `v1`, `codecs`, or `test` in the path does not override the team assignment in this case.  

**Instance-Specific Guidance:**  
Prioritize the first condition that matches the path structure. For paths starting with `sdk/tests/payments/`, assign to `@example/core`. If no condition matches, default to `@example/quality` or `@example/sdk-tooling` based on other directory components (`generated`, `v2`, `models`).
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the path starts with `sdk/tests/payments/`, the team is `@example/payments` (condition a). Other factors like `generated`, `v2`, or `models` in the path do not override this.  

**Observation from H08:**  
The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies condition a (directory after `sdk/tests/` is `payments`). The correct label is `@example/payments`, not `@example/quality`.  

**Unresolved Alternatives:**  
- Could there be a rule where `generated` or `v2` implies a different team? Not in this case, as condition a takes precedence.  
- Could `test_` in the filename imply `@example/quality`? No, as the filename is irrelevant for condition a.  

**Instance-Specific Guidance:**  
Always prioritize condition a (path starts with `sdk/tests/payments/`) over other factors. Use `@example/payments` for such paths.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. This takes precedence over other conditions like `generated`, `models`, or `.py` extensions.  

**Evidence:**  
- Trajectory H13: Path `sdk/src/payments/v1/generated/models/refund.py` triggered `@example/payments` via condition **a** (directory after `sdk/src/` is `payments`).  
- Conditions **c** (generated) and **e** (models) were present but irrelevant because **a** was evaluated first.  

**Unresolved Alternatives:**  
- No evidence yet rules out whether `generated`/`models` paths under non-`payments` directories (e.g., `sdk/src/core/models/`) would map to another team.  
- The exact order of conditions (e.g., whether **a** is first) must be preserved for consistency.  

**Future Guidance:**  
Always prioritize condition **a** (payments directory) over other flags. Only apply fallback logic (e.g., `generated`, `models`) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. The presence of `generated`, `v2`, or `models` in deeper directories does not override this, as condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) is evaluated first.  

**Evidence:**  
- Trajectory H16: Path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` triggered condition **a** (immediate `payments` directory after `sdk/src/`), leading to correct label `@example/payments`.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., `generated` or `models`) ever override **a**? Not in this instance, but further examples would clarify.  
- Does the filename extension (e.g., `.ts`) influence the decision? No, as condition **f** (`.py` files) is unrelated here.
</trajectory_skill>

<trajectory_skill id="H20">


**Provisional Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, regardless of deeper directories like `v2`, `generated`, or `models`.  

**Supporting Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v2/generated/models/refund.py` satisfies **a** (immediate `payments` directory after `sdk/src`). The incorrect submission of `@example/quality` was ruled out, confirming **@example/payments** as the correct label.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `v2`, or `models` directories override **a**.  
- No feedback distinguishes between `@example/sdk-tooling` or `@example/core` for paths under **a**.  

**Future Guidance:**  
Prioritize **a** (immediate `payments` directory) over deeper directories (`generated`, `v2`, etc.) when determining ownership. Use **@example/payments** unless additional rules explicitly override it.
</trajectory_skill>