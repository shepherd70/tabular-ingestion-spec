"""Generate the small binary XLSX conformance fixtures."""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.utils.datetime import CALENDAR_MAC_1904

ROOT = Path(__file__).resolve().parents[1] / "conformance" / "fixtures"


def save_multi_header() -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Data"
    sheet.append(["Sample", "Metals", None])
    sheet.append(["ID", "Copper (mg/L)", "Zinc (mg/L)"])
    sheet.append(["A", "0.2", "<0.01"])
    workbook.save(ROOT / "multi_header.xlsx")


def save_1904_dates() -> None:
    workbook = Workbook()
    workbook.epoch = CALENDAR_MAC_1904
    sheet = workbook.active
    sheet.title = "Dates"
    sheet.append(["site", "date"])
    sheet.append(["A", "2026-07-12"])
    workbook.save(ROOT / "excel_1904_dates.xlsx")


def save_transposed() -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Results"
    sheet.append(["Analyte", "A", "B"])
    sheet.append(["Units", "mg/L", "mg/L"])
    sheet.append(["Copper", "0.2", "0.3"])
    sheet.append(["Zinc", "<0.01", "0.02"])
    workbook.save(ROOT / "transposed.xlsx")


def save_formulas() -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Sales"
    sheet.merge_cells("A1:B1")
    sheet["A1"] = "Sales export"
    sheet.append(["quantity", "total"])
    sheet.append([2, "=A3*10"])
    sheet.append([3, None])
    sheet.append([4, "=A5*12"])
    workbook.save(ROOT / "formulas_merged.xlsx")


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    save_multi_header()
    save_1904_dates()
    save_transposed()
    save_formulas()


if __name__ == "__main__":
    main()
