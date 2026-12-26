

```markdown
# Button Press Effects on Track Map for Instance R04

## Application Procedure

When a button is pressed:
1. **Determine the relationship** between the assigned pair (direct, indirect, disconnected) before the press.
2. **Apply the primary rule**: Toggle the track between the assigned pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE).
3. **Check for exceptions** based on the pre-press relationship:
   - If the pair is **direct**, some buttons may remove unrelated tracks (e.g., K2 removes AB when CD is direct).
   - If the pair is **disconnected**, some buttons may add unrelated tracks (e.g., K3 adds DE when BE is disconnected).
4. **Ignore unconfirmed effects** (e.g., K1 adding CE or K3 adding AC) unless explicitly supported by tested cases.

---

## Conditional Rules

### K1 (AB)
- **Direct (AB exists)**: Remove AB (e.g., H01 step 6, H20 step 6).
- **Disconnected (AB absent)**: Add AB (e.g., H01 step 1, H20 step 1).
- **Unconfirmed**: May add unrelated tracks like CE (e.g., H05 step 7, H14 step 4).

### K2 (CD)
- **Direct (CD exists)**: Remove CD (e.g., H07 step 7, H20 step 5).
- **Disconnected (CD absent)**: Add CD (e.g., H02 step 2, H13 step 3).
- **Unconfirmed**: May remove unrelated tracks like AB or BD (e.g., H05 step 8, H13 step 1).

### K3 (BE)
- **Direct (BE exists)**: Remove BE (e.g., H01 step 3, H20 step 3).
- **Disconnected (BE absent)**: Add BE (e.g., H07 step 4) or unrelated tracks like DE or AC (e.g., H06 step 1, H14 step 3).
- **Indirect (BE connected via other stations)**: May add unrelated tracks like AC (e.g., H06 step 2, H19 step 1).

---

## Unresolved Cases

1. **K1 (AB)**: Adds CE or removes AD when AB is disconnected or direct (e.g., H05 step 7, H14 step 4). No clear rule.
2. **K2 (CD)**: Removes AB or BD when CD is disconnected (e.g., H05 step 8, H13 step 1). Conflicts with toggle logic.
3. **K3 (BE)**: Adds DE or AC instead of BE when BE is disconnected (e.g., H06 step 1, H14 step 3). No consistent pattern.
4. **Relationship Dependency**: Some buttons (e.g., K2, K3) may modify tracks based on the relationship (direct/indirect/disconnected), but this is untested for all cases (e.g., K2 when CD is indirect).

---

## Supported Rules

- **Primary Toggle Rule**: Buttons toggle their assigned pair (K1: AB, K2: CD, K3: BE) when the pair is direct or disconnected (e.g., H07, H10, H20).
- **Exception for K3 (BE)**: Adds unrelated tracks (DE/AC) when BE is disconnected (e.g., H06, H14).
- **Exception for K1/K2**: May remove unrelated tracks (e.g., K1 removes AD, K2 removes AB) under specific conditions (e.g., H14, H05).

---

## Notes

- **Conflicts**: Some steps (e.g., H05 step 8, H13 step 1) show inconsistent behavior. These may reflect data errors or untested rules.
- **Prioritize Tested Rules**: Use the primary toggle rule unless the pre-press relationship (direct/indirect/disconnected) triggers an exception.
- **Unconfirmed Effects**: Actions like K1 adding CE or K3 adding DE/AC are untested and should be treated as uncertain unless repeated in future data.
```