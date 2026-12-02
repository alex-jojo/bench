

### Skill: Determine Team Ownership Based on File Path

**Guidance for Future Cases:**

1. **Check for `generated` in the path**:
   - If any directory component is `generated`, assign `@example/core`.

2. **Check for `tests/payments` and `codecs`**:
   - If the path starts with `sdk/tests/payments/` and contains `codecs`, assign `@example/payments`.

3. **Check for `payments` and `custom` with `codecs` or `models`**:
   - If the path is under `sdk/src/payments/` and contains `custom` along with `codecs` or `models`, assign `@example/quality`.

4. **Default to `@example/sdk-tooling`**:
   - If none of the above conditions apply, assign `@example/sdk-tooling`.

**Unresolved Alternatives:**
- The rule for `@example/core` may not always apply when the file type is `.ts` (e.g., H03), but no clear pattern was identified to refine this. Further data or feedback would help clarify this edge case.