"""
display.py
View layer for the Voting Application using PyQt6.
Loads the UI from proj_1_UI.ui and exposes helper methods for the controller.
"""

from PyQt6.QtWidgets import QMainWindow
from PyQt6 import uic


class VotingWindow(QMainWindow):
    """Main GUI window for the Voting Application."""

    def __init__(self):
        super().__init__()

        print("Loading UI file...")
        uic.loadUi("proj_1_UI.ui", self)
        print("UI file loaded.")

        # Safe initialization of tally labels
        if hasattr(self, "dem_count_label"):
            self.dem_count_label.setText("Democrat: 0")
        else:
            print("WARNING: dem_count_label missing from UI")

        if hasattr(self, "rep_count_label"):
            self.rep_count_label.setText("Republican: 0")
        else:
            print("WARNING: rep_count_label missing from UI")

    def get_voter_id(self) -> str:
        if hasattr(self, "id_input"):
            return self.id_input.text().strip()
        print("ERROR: id_input missing from UI")
        return ""

    def get_selected_candidate(self):
        if hasattr(self, "dem_radio") and self.dem_radio.isChecked():
            return "Democrat"
        if hasattr(self, "rep_radio") and self.rep_radio.isChecked():
            return "Republican"
        return None

    def clear_inputs(self):
        if hasattr(self, "id_input"):
            self.id_input.clear()
        if hasattr(self, "dem_radio"):
            self.dem_radio.setChecked(False)
        if hasattr(self, "rep_radio"):
            self.rep_radio.setChecked(False)

    def set_message(self, text: str, color: str):
        if hasattr(self, "message_label"):
            self.message_label.setText(text)
            self.message_label.setStyleSheet(f"color: {color};")
        else:
            print("WARNING: message_label missing from UI")

    def update_vote_counts(self, dem_count: int, rep_count: int):
        if hasattr(self, "dem_count_label"):
            self.dem_count_label.setText(f"Democrat: {dem_count}")
        if hasattr(self, "rep_count_label"):
            self.rep_count_label.setText(f"Republican: {rep_count}")