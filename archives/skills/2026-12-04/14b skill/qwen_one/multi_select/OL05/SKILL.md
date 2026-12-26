

### Reusable Skill for Onboarding Letter Preparation

**Key Rules for Section Inclusion:**

1. **Always Required Sections:**
   - **Section `a`** (Position and Start Date): Always included, as it contains core onboarding information.
   - **Section `b`** (Contact Name and Email): Always required for communication details.
   - **Section `f`** (Access Slot): Always included, as it specifies the onboarding access time.

2. **Conditionally Required Sections:**
   - **Section `d`** (Handover Method and Date): Required **only when** `company_equipment` is **true**. This aligns with cases where equipment issuance necessitates handover logistics (e.g., R03, R07).
   - **Section `e`** (Relocation Contact and Deadline): Required **only when** both `cross_city_move` is **true** and `support_requested` is **true**. This ensures relocation support details are included when needed (e.g., R06, R07).

3. **Unresolved Alternatives:**
   - **Section `c`** (Training Session and Date): Appears inconsistently. While included in some successful cases (e.g., R04, R08) when `cohort_training` is **true**, it is **not always required**. Further analysis is needed to determine if it depends on `company_equipment` or `normally_remote` flags.
   - **Section `x`** (Referral Code): Added in some cases (e.g., R02, R10) but often leads to task failure when included unnecessarily. Its inclusion may depend on `support_requested` or `company_equipment`, but this is unclear and requires validation.
   - **Section `y`** (Benefit Name): Observed in only one failed case (R13). Its inclusion seems optional and not tied to any flag.

**Action Plan:**
- **Always** include sections `a`, `b`, and `f`.
- Include `d` if `company_equipment` is **true**.
- Include `e` if **both** `cross_city_move` and `support_requested` are **true**.
- **Avoid** including `c`, `x`, or `y` unless explicitly validated by additional rules or reference data.

**Evidence:**
- **R01, R03, R07, R17:** Confirm `a`, `b`, and `f` are always included.
- **R03, R07:** Show `d` is included when `company_equipment` is **true**.
- **R06, R07:** Demonstrate `e` is included when `cross_city_move` and `support_requested` are both **true**.
- **R02, R10:** Highlight risks of including `x` without clear conditions.