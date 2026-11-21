"""Public work orders. Installation snapshots can represent unfinished maintenance."""
from .core import PUBLIC_RELEASES

BASE = {name: min(values) for name, values in PUBLIC_RELEASES.items()}
HIGH = {"Export": 2, "PDF": 3, "Layout": 3, "Text": 3, "Preview": 2, "Screen": 2,
        "Font": 2, "Glyph": 3, "Runtime": 2}
HIGHEST = "highest_pdf_then_fewest_changes"
FEWEST = "fewest_changes"


def order(number, request, staged, required, pinned=(), objective=HIGHEST):
    return {"work_order_id": f"CU01-Q{number:02}", "request": request, "installed": BASE | staged,
            "required": required, "pinned": list(pinned), "objective": objective}


CASES = [
    order(1, "Upgrade the export plugin for the publishing desk.", {}, {"Export": 2}),
    order(2, "Upgrade the export plugin for the publishing desk.", {}, {"Export": 2}, ["Preview"]),
    order(3, "Finish the export upgrade on the workstation with a staged runtime.", {"Glyph": 3, "Runtime": 2},
          {"Export": 2}),
    order(4, "Finish the export upgrade on the workstation with a staged runtime.", {"Glyph": 3, "Runtime": 2},
          {"Export": 2}, ["Screen"]),
    order(5, "Restore the upgraded preview on the partially staged production image.",
          {"Layout": 2, "Preview": 2, "Screen": 2}, {"Preview": 2}, objective=FEWEST),
    order(6, "Restore the upgraded preview on the partially staged production image.",
          {"Layout": 2, "Preview": 2, "Screen": 2}, {"Preview": 2}),
    order(7, "Commission this shared-runtime installation after a partial rollback.",
          HIGH | {"Runtime": 1}, {"Export": 2}, objective=FEWEST),
    order(8, "Commission this shared-runtime installation after a partial rollback.",
          HIGH | {"Runtime": 1}, {"Export": 2}, ["Runtime"], FEWEST),
    order(9, "Bring the staged font workstation into service with the requested export release.",
          {"Font": 2}, {"Export": 2}, ["Font"], FEWEST),
    order(10, "Bring the staged font workstation into service with the requested export release.",
          {"Font": 2}, {"Export": 2}, [], FEWEST),
    order(11, "Repair the print-ready workstation and retain its requested PDF release.",
          HIGH | {"Glyph": 2, "Runtime": 1, "Screen": 1}, {"PDF": 3}, ["Print", "Raster"], FEWEST),
    order(12, "Repair the print-ready workstation and retain its requested PDF release.",
          HIGH | {"Glyph": 2, "Runtime": 1, "Screen": 1}, {"PDF": 2}, ["Print", "Raster"], FEWEST),
]
