

### Reusable Skill for Onboarding Letter Preparation

**Rules for Section Inclusion:**

1. **Always Required Sections:**
   - **Section `a`** (position, start_date): Included in all successful cases.  
   - **Section `b`** (contact_name, contact_email): Always required for employee contact details.

2. **Conditionally Required Sections:**
   - **Section `c`** (training_session, training_date): Required **only if** `cohort_training` is **true** (e.g., R02, R08, R17).  
   - **Section `e`** (relocation_contact, relocation_deadline): Required **only if** `support_requested` is **true** (e.g., R02, R05, R16).  
   - **Section `f`** (access_slot): Required **only if** `normally_remote` is **true** (e.g., R02, R05, R17).  

3. **Unresolved Cases:**
   - **Section `d`** (handover_method, handover_date): Appears in some cases (e.g., R02, R17) but lacks a clear rule. No consistent pattern links it to `company_equipment`, `cross_city_move`, or other flags.  
   - **Sections `x`, `y`** (referral_code, benefit_name): Never required in successful cases, even when referenced in work orders (e.g., R06, R10, R13).  

**Exclusions and Counterexamples:**
- **Section `d`** was omitted in successful cases where `company_equipment` was true (e.g., R05) and included in others with the same flag (e.g., R02), indicating no definitive rule.  
- **Section `f`** was included in R08 (normally_remote: false) and excluded in R15 (normally_remote: false), suggesting `normally_remote` is not a strict condition. However, most successful cases with `normally_remote: true` included `f`, and failures with missing `f` (e.g., R01) align with this pattern.  

**Final Rule Summary:**
- Include **sections `a` and `b`** unconditionally.  
- Include **`c` if `cohort_training` is true**, **`e` if `support_requested` is true**, and **`f` if `normally_remote` is true**.  
- Avoid **sections `d`, `x`, `y`** unless further evidence links them to specific flags.  

**Citations:**
- R02, R05, R08, R17, R19, R20: Support for `a`, `b`, `c`, `e`, `f` rules.  
- R06, R10, R13: Evidence that `x` and `y` are not required.  
- R05, R02: Contradictions in `d` inclusion, leading to unresolved status.