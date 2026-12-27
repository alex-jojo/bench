<trajectory_skill id="H03">


The file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` satisfies **condition b** (path starts with `sdk/tests/`), which maps to the team `@example/quality`. 

**Skill:**  
If the file path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the feedback ruling out `@example/payments` for this path.  

**Unresolved Alternative:**  
If the path contains `generated`, `v2`, or `models` directories (even at deeper levels), it could override condition b, but this path only triggers condition b.  

**Instance-Specific Guidance:**  
Always check condition b first. If true, use `@example/quality`. If not, check for `generated`, `v2`, or `models` directories.
</trajectory_skill>

<trajectory_skill id="H05">


The path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` meets condition **d** (a directory component is exactly `v2`). Since none of the first three conditions (a, b, c) are true, the default is applied. The presence of `v2` in the path suggests it belongs to the **core** SDK infrastructure, as `v2` is a versioned directory often used for stable, foundational modules. The filename ending in `.py` (condition f) is irrelevant here. The correct team is **@example/core**.

**Skill:**  
If a file path contains a directory named `v2` (or any versioned directory) in `sdk/src/`, it belongs to `@example/core`.  
**Unresolved Alternative:**  
If the `v2` directory is part of a specific module (e.g., `payments`), the team might be `@example/payments`, but the immediate parent directory (`orders`) does not match `payments`.  
**Instance-Specific Guidance:**  
Prioritize `v2`-based directories in `sdk/src/` for `@example/core` unless explicitly tied to `payments` via `sdk/src/payments/`.
</trajectory_skill>

<trajectory_skill id="H06">


The correct team for the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is determined by the presence of the `generated` directory component (condition **c**). This matches the rule that if a directory component is `generated`, the team is `@example/sdk-tooling`. 

**Skill Induction:**  
When a file path contains a directory named `generated` (regardless of depth), the team is `@example/sdk-tooling`. This is supported by the example where `generated` directly precedes the filename, leading to the correct label. 

**Unresolved Alternatives:**  
- If `generated` appears in a nested directory (e.g., `sdk/src/generated/models/...`), the same rule applies.  
- If no `generated`, `v2`, or `models` directories are present, the default team (`@example/core`) would apply, but this case does not require it.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated` as the first matching condition. If `generated` is present, the team is `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H09">


The path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` fails all three conditions (a, b, c) and defaults to the fourth option. The filename ends with `.py`, but this is not part of the conditions. The directory structure under `sdk/src/orders/` does not match any specific module (e.g., `payments`), and the file is not in a `generated`, `v2`, or `models` directory. The default is determined by the file's placement in the SDK's source directory, which aligns with the core SDK team. 

**Skill:**  
The team is determined by the file's directory structure. If the path does not match `payments`, `generated`, `v2`, or `models`, the default is `@example/core`.  

**Unresolved Alternative:**  
The file's `.py` extension could hint at `sdk-tooling`, but the default logic prioritizes directory structure over file type. This suggests that the core team owns files in `sdk/src/` unless explicitly marked by other conditions.  

**Label:** `@example/core`
</trajectory_skill>

<trajectory_skill id="H17">


The correct team for the file path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` is determined by evaluating the conditions in order. The path starts with `sdk/tests/` (condition b), and contains directories `v2` (d) and `generated` (c), satisfying the combined condition of `b AND (c OR d OR e)`. This matches the second condition, leading to the team `@example/sdk-tooling`. 

**Skill:**  
The team is determined by checking if the path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models`. If true, the team is `@example/sdk-tooling`. Otherwise, the default is used.  

**Instance-specific guidance:**  
- **Condition b** (path starts with `sdk/tests/`) is critical for this case.  
- **Directories `v2` or `generated`** in the path trigger the second condition, overriding the default.  
- **Filename ending in `.py`** (condition f) is irrelevant here.  

**Unresolved alternatives:**  
- If the path had no `generated`, `v2`, or `models` directories, the default `@example/core` would apply.  
- The presence of `v2` or `generated` is sufficient to trigger the second condition.
</trajectory_skill>