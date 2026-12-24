"""Run only the three additional archived practices, using synthetic CSV fixtures."""
import contextlib
import io
import os
from pathlib import Path
import tempfile
import unittest
import warnings

os.environ.setdefault("MPLBACKEND", "Agg")

import nbformat

NOTEBOOKS = Path(__file__).resolve().parents[1] / "notebooks"


class AdditionalPractices(unittest.TestCase):
    def run_notebook(self, filename, files=None):
        notebook = nbformat.read(NOTEBOOKS / filename, as_version=4)
        nbformat.validate(notebook)
        scope = {"__name__": "__main__"}
        old_cwd = Path.cwd()
        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                data = Path("data")
                data.mkdir()
                for name, contents in (files or {}).items():
                    (data / name).write_text(contents, encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
                    warnings.filterwarnings("ignore", message="FigureCanvasAgg is non-interactive")
                    for index, cell in enumerate(notebook.cells):
                        if cell.cell_type == "code":
                            self.assertIsNone(cell.execution_count)
                            self.assertEqual(cell.outputs, [])
                            exec(compile(cell.source, f"{filename}:cell-{index + 1}", "exec"), scope)
            finally:
                os.chdir(old_cwd)
        return scope

    def test_fundamentals(self):
        result = self.run_notebook("practice-data-science-fundamentals.ipynb")
        self.assertEqual(result["mean_value"], 3)
        self.assertGreater(result["corr_val"], 0.7)
        self.assertTrue(0 <= result["p_value"] <= 1)
        self.assertTrue(0 <= result["r2"] <= 1)
        self.assertFalse(result["df_filled"]["A"].isna().any())

    def test_titanic_fare_statistics(self):
        result = self.run_notebook(
            "practice-titanic-fare-statistics.ipynb",
            {"Titanic-Dataset.csv": "Fare\n10\n20\n30\n"},
        )
        self.assertEqual(result["df"]["Fare"].mean(), 20)
        self.assertEqual(result["df"]["Fare"].var(), 100)

    def test_employee_exploration(self):
        result = self.run_notebook(
            "practice-employee-exploration-numpy.ipynb",
            {
                "Employee.csv": "Gender,Joining_Date\nFemale,2024-01-01\nMale,2024-02-02\n",
                "employee_training_dataset.csv": "Employee_ID,Training_Hours\n1,4\n2,8\n",
            },
        )
        self.assertEqual(result["data1"]["Gender"].tolist(), ["female", "male"])
        self.assertEqual(result["sum_list"], result["sum_np"])


if __name__ == "__main__":
    unittest.main()
