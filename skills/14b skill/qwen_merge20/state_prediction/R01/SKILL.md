

# Synthesized Skill for Instance R01

## Application Procedure

To determine the effect of a button press on the track map:
1. **Identify the button's inspection pair** (K1: AB, K2: CD, K3: BE).
2. **Classify the relationship** between the pair's stations before the press:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: Stations are connected via other tracks but no direct track.
   - **Disconnected**: No route exists between the pair.
3. **Apply the rule** for the button based on the relationship and inspection pair.
4. **Handle unresolved cases** by noting ambiguities and testing further.

---

## Conditional Rules

### **K1 (AB)**
- **If AB is direct**: Pressing K1 **removes AB** (e.g., H01, H04, H15).
- **If AB is disconnected**: Pressing K1 **adds AB** (H15) or **adds AE** (H03, H06, H16) — *inconsistent*.
- **If AB is indirect**: Pressing K1 may **remove AB** (H01) or **remove CD** (H06, H16) — *unresolved*.

### **K2 (CD)**
- **If CD is direct**: Pressing K2 **removes CD** (H01, H04, H15).
- **If CD is disconnected**: Pressing K2 **adds CD** (H15) or **adds BC/AD** (H03, H06, H16) — *inconsistent*.
- **If CD is indirect**: No evidence; behavior is **unresolved**.

### **K3 (BE)**
- **If BE is direct**: Pressing K3 **removes BE** (H01, H04, H06, H15).
- **If BE is disconnected**: Pressing K3 **adds BE** (H01, H04, H15, H16).
- **If BE is indirect**: Pressing K3 may **remove DE** (H03, H06, H16) or **remove BE** (H15) — *inconsistent*.

---

## Unresolved Cases

1. **K1 (AB)**
   - **Adds AE** instead of AB when AB is disconnected (H03, H06, H16).
   - **Removes CD** when AB is indirect (H06, H16) — not tied to inspection pair.

2. **K2 (CD)**
   - **Adds BC/AD** instead of CD when CD is disconnected (H03, H06, H16).
   - **Removes AC** when CD is direct (H02, H06) — not tied to inspection pair.

3. **K3 (BE)**
   - **Removes DE** when BE is indirect (H03, H06, H16) — not tied to inspection pair.
   - **Removes BE** when BE is direct (H01, H04, H15) — consistent, but **adds BE** when disconnected (H01, H04, H15).

---

## Notes

- **K3 (BE)** is the only button with **consistent behavior** across all observed cases.
- **K1 and K2** exhibit **state-dependent deviations** from their inspection pairs, possibly due to:
  - Unspecified rules for tracks involving other stations (e.g., AE, BC, AD).
  - Data inconsistencies or mislabeled inspection pairs.
- **Same button and relationship** may yield different effects in different states (e.g., K1 adds AE in one disconnected state but removes CD in another).

---

## Example: Applying the Skill

**Scenario**:  
- Current map: `["AB", "BE", "DE"]` (A-B direct, B-E direct via DE, E-D direct).
- Press **K3 (BE)**.

**Steps**:
1. **Inspection pair**: BE.
2. **Relationship**: BE is **direct** (track BE exists).
3. **Apply rule**: K3 removes BE.
4. **Result**: `["AB", "DE"]` (BE removed).

**Alternative Scenario**:  
- Current map: `["AB", "DE"]` (A-B direct, B-E disconnected).
- Press **K3 (BE)**.
1. **Inspection pair**: BE.
2. **Relationship**: BE is **disconnected**.
3. **Apply rule**: K3 adds BE.
4. **Result**: `["AB", "BE", "DE"]`.

**Unresolved Case**:  
- If BE is indirect (e.g., B-D-E), pressing K3 may remove DE instead of adding BE. This requires testing.