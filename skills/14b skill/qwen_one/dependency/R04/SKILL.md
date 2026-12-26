

### Reusable Skill for Ledger Work Orders

#### **Rule:**
To complete a work order, **identify the required output** and apply the **corresponding tool** to generate it, ensuring all **prerequisites** are met. Once the required output is present, **publish** the worksheet.

---

#### **Key Mappings:**

| Required Output       | Tool Used         | Prerequisites (if any)                           |
|-----------------------|-------------------|--------------------------------------------------|
| `store_expanded`      | `expand_store`    | None                                             |
| `account_expanded`    | `expand_account`  | None (but may require `account_index` in some cases) |
| `period_expanded`     | `expand_period`   | None                                             |
| `dictionary_attached` | `load_dictionary` | None                                             |
| `mapped_rows`         | `map_lines`       | `dictionary_attached` and `period_expanded`      |
| `store_totals`        | `aggregate`       | `mapped_rows`                                    |

---

#### **Applicability:**
- **Direct Output Tools:** Use the tool directly if the required output matches its product (e.g., `expand_store` → `store_expanded`).
- **Dependent Outputs:** For outputs like `mapped_rows` or `store_totals`, ensure prerequisites (e.g., `dictionary_attached`, `period_expanded`, `mapped_rows`) are met **before** applying the tool.
- **Order Independence:** Tools without prerequisites (e.g., `expand_store`, `load_dictionary`) can be applied at any time, but **inspect** first to confirm available outputs.

---

#### **Unresolved Cases:**
- **`expand_account` Prerequisites:** In some cases (e.g., R11), `expand_account` failed despite `account_index` being present. This suggests **additional prerequisites** (e.g., `store_expanded`) might be required, but this is not explicitly documented in the tool descriptions. Further validation is needed.

---

#### **Examples:**
- **R01 (Store handoff):**  
  `expand_store` → `store_expanded` → `publish` (no prerequisites needed).
- **R05 (Reporting-line detail):**  
  `load_dictionary` → `expand_period` → `map_lines` → `mapped_rows` → `publish`.
- **R07 (Store close schedule):**  
  `load_dictionary` → `map_lines` → `aggregate` → `store_totals` → `publish`.

---

#### **Failed Cases:**
- **R11 (Account handoff):**  
  Failed `expand_account` despite `account_index` being present. Likely missing a hidden prerequisite (e.g., `store_expanded` or `dictionary_attached`).
- **R18 (Period handoff):**  
  Published without meeting all prerequisites (`period_expanded` missing), leading to rejected submission.

---

#### **Conclusion:**
This skill ensures minimal steps by focusing on the **direct tool-output mapping** and **prerequisite fulfillment**. Always inspect available outputs and apply tools in the correct order to avoid irreversible failures.