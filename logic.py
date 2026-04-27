"""
logic.py
Business logic for the Voting Application.
Handles validation and vote recording.
"""

import csv
import os


class VotingLogic:
    """Logic layer that validates input and records votes."""

    def __init__(self):
        self.votes = {"Democrat": 0, "Republican": 0}

        # NEW: Track voter IDs that already voted
        self.voted_ids = set()

    def validate_voter_id(self, voter_id: str):
        if not voter_id:
            return False, "ID cannot be empty."

        if len(voter_id) < 3:
            return False, "ID must be at least 3 characters."

        if not voter_id.isalnum():
            return False, "ID must contain only letters and numbers."

        return True, ""

    def save_vote_to_csv(self, voter_id: str, party: str):
        file_exists = os.path.isfile("votes.csv")

        with open("votes.csv", "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["Voter ID", "Party"])

            writer.writerow([voter_id, party])

    def submit_vote(self, voter_id: str, party: str):
        # Validate ID
        valid, msg = self.validate_voter_id(voter_id)
        if not valid:
            return False, msg

        # Prevent duplicate voting
        if voter_id in self.voted_ids:
            return False, "This voter ID has already voted."

        # Validate party
        if party not in self.votes:
            return False, "You must select a political party."

        # Record vote
        self.votes[party] += 1

        # Save to CSV
        self.save_vote_to_csv(voter_id, party)

        # Mark ID as used
        self.voted_ids.add(voter_id)

        return True, f"Vote submitted for {party}!"

    def get_vote_counts(self):
        return self.votes["Democrat"], self.votes["Republican"]