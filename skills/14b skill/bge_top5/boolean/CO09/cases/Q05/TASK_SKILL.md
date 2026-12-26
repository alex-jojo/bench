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

<trajectory_skill id="H15">


**Skill:**  
If a file path contains a `models` directory component and ends with `.py`, assign `@example/sdk-tooling`. Files under `sdk/src/` with `payments` as the immediate subdirectory (not this case) go to `@example/payments`. The presence of `models` and `.py` overrides other conditions.  

**Evidence:**  
- Trajectory H15: Path includes `models` (fact e) and ends with `.py` (fact f), satisfying condition 3.  
- Incorrect submission of `@example/payments` was ruled out, confirming `@example/sdk-tooling` as the correct label for this pattern.  

**Unresolved Alternatives:**  
- No evidence yet for how `generated`, `v2`, or other combinations map to labels.  
- Default `@example/core` remains untested in this instance.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Induction

**Observation:**  
In trajectory `H19`, the path `sdk/src/orders/v2/custom/models/dispatch.py` was correctly labeled `@example/core`. This path includes the presence of `v2` (d), `models` (e), and ends with `.py` (f), but none of the three conditions triggered the labels `@example/payments`, `@example/quality`, or `@example/sdk-tooling`. This implies the conditions were structured to **exclude** these facts in this case, leading to the default label `@example/core`.

**Provisional Skill:**  
If a file path contains `v2` or `models` directories **and** ends with `.py`, but does **not** match any of the three explicit conditions for `@example/payments`, `@example/quality`, or `@example/sdk-tooling`, assign the default label `@example/core`.  

**Unresolved Alternatives:**  
- It is unclear whether the presence of `v2` and `models` alone would trigger a different label under other conditions (e.g., if combined with `generated` or `payments`).  
- The exact structure of the three conditions for this instance remains ambiguous, as the example does not fully align with the stated rules for fact usage.  

**Instance-Specific Guidance:**  
Prioritize the default label `@example/core` for files in non-payments modules with `.py` extensions, unless explicitly matched by other conditions (e.g., `generated` directories or `sdk/tests/`).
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