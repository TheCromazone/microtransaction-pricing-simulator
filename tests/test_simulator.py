"""The rarity controls allow zero, so an empty distribution needs a usable error."""

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class SimulationTests(unittest.TestCase):
    def test_default_simulation_renders_results(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py")).run()
        app.button(key="run_button").click().run(timeout=60)
        self.assertFalse(app.exception)
        self.assertGreater(len(app.metric), 0)
        self.assertGreater(len(app.get("plotly_chart")), 0)

    def test_zero_rarity_probabilities_show_an_error_instead_of_crashing(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py")).run()
        for rarity in ["common", "rare", "epic", "legendary"]:
            app.slider(key=rarity).set_value(0)
        app.button(key="run_button").click().run(timeout=60)
        self.assertFalse(app.exception)
        self.assertTrue(app.error)
        app.slider(key="common").set_value(100).run(timeout=60)
        self.assertFalse(app.exception)
        self.assertFalse(app.error)
        self.assertGreater(len(app.metric), 0)


if __name__ == "__main__":
    unittest.main()
