"""
main.py
Application entry point and controller for the Voting Application.
Connects the view (display.py) and logic (logic.py).
"""

import sys
from PyQt6.QtWidgets import QApplication, QMessageBox

from display import VotingWindow
from logic import VotingLogic


class VotingController:
    """Controller that connects the view and logic layers."""

    def __init__(self, view, logic):
        self.view = view
        self.logic = logic

         #Connect button if it exists
        if hasattr(self.view, "submit_button"):
            self.view.submit_button.clicked.connect(self.handle_submit)
        else:
           print("WARNING: submit_button not found in UI")

        # Initialize tally display
        dem, rep = self.logic.get_vote_counts()
        self.view.update_vote_counts(dem, rep)

    def handle_submit(self):
        voter_id = self.view.get_voter_id()
        party = self.view.get_selected_candidate()

        success, message = self.logic.submit_vote(voter_id, party)

        if success:
            self.view.set_message(message, "green")
            self.view.clear_inputs()

            # Update tally
            dem, rep = self.logic.get_vote_counts()
            self.view.update_vote_counts(dem, rep)

        else:
            # Duplicate ID or invalid input → popup
            self.view.set_message("", "black")
            self.show_error(message)

    def show_error(self, text: str):
        box = QMessageBox()
        box.setWindowTitle("Error")
        box.setText(text)
        box.setIcon(QMessageBox.Icon.Critical)
        box.exec()


def main():
        app = QApplication(sys.argv)

        print("Creating UI window...")
        view = VotingWindow()
        print("UI window created.")

        logic = VotingLogic()
        controller = VotingController(view, logic)

        view.show()
        sys.exit(app.exec())


if __name__ == "__main__":
    main()