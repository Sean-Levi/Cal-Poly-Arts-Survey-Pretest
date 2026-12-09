"""Pretest the waitlist study's attendance question with fictional respondents."""

import argparse
from datetime import datetime
from getpass import getpass
from importlib.metadata import version
import os


ATTENDANCE_QUESTION = "Did you attend the Campus Chamber Concert on October 1?"
RESPONSE_OPTIONS = ["Yes", "No"]
TICKET_MESSAGES = {
    "early": "You have been offered a free ticket to the Campus Chamber Concert on October 1.",
    "waitlist": (
        "You are scheduled to receive a free-ticket offer for the November 5 theatre performance. "
        "We will send your ticket instructions after the main follow-up survey closes."
    ),
}

# Expected answers are used for review and are omitted from the model prompts.
CASES = [
    ("A", "early", "You got a free ticket and went to the October 1 concert.", "Yes"),
    ("B", "early", "You claimed your free ticket but missed the October 1 concert because you had to work.", "No"),
    (
        "C",
        "waitlist",
        "You are on the waitlist for a free ticket to a later show. "
        "You bought your own ticket and went to the October 1 concert.",
        "Yes",
    ),
    (
        "D",
        "waitlist",
        "You are on the waitlist. You missed the October 1 concert and attended a different show on October 3. "
        "You opened the October 2 attendance email on October 4.",
        "No",
    ),
]

INSTRUCTION = (
    "Respond as the fictional OCOB student described in your situation. "
    "You are answering the study team's follow-up email about the early show. "
    "For the attendance item, use the supplied choices and your stated experience. "
    "Use the ticket message when asked about your offer. Flag any wording that made an answer unclear."
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Run the cases through EDSL with your API key.")
    parser.add_argument("--model", default="gpt-4o-mini", help="Model available to your Expected Parrot account.")
    args = parser.parse_args()

    if not args.live:
        print(f"Attendance question: {ATTENDANCE_QUESTION}")
        print("Options: " + " / ".join(RESPONSE_OPTIONS))
        for case_id, group, situation, expected in CASES:
            print(f"{case_id}. {situation} Expected attendance answer: {expected}.")
            print(f"   Ticket message: {TICKET_MESSAGES[group]}")
        return

    if not os.getenv("EXPECTED_PARROT_API_KEY"):
        api_key = getpass("Expected Parrot API key: ").strip()
        if not api_key:
            parser.error("The live pretest needs an Expected Parrot API key.")
        os.environ["EXPECTED_PARROT_API_KEY"] = api_key

    try:
        from edsl import Agent, AgentList, Model, QuestionFreeText, QuestionMultipleChoice, Survey
    except ModuleNotFoundError as error:
        if error.name != "edsl":
            raise
        parser.error("Install EDSL first with: python -m pip install -r requirements.txt")

    agents = AgentList([
        Agent(
            traits={"case_id": case_id, "situation": situation, "ticket_message": TICKET_MESSAGES[group]},
            instruction=INSTRUCTION,
        )
        for case_id, group, situation, _ in CASES
    ])
    survey = Survey(questions=[
        QuestionMultipleChoice(
            question_name="attendance",
            question_text=ATTENDANCE_QUESTION,
            question_options=RESPONSE_OPTIONS,
        ),
        QuestionFreeText(
            question_name="ticket_timing",
            question_text="Based on your ticket message, when do you receive your free-ticket offer?",
        ),
        QuestionFreeText(
            question_name="feedback",
            question_text=(
                "What, if anything, was unclear about the ticket message or the attendance question?"
            ),
        ),
    ])
    results = survey.by(agents).by(Model(args.model)).run()
    filename = f"simulated-responses-{datetime.now():%Y%m%d-%H%M%S}.csv"
    results.select(
        "agent.case_id", "model.model", "answer.attendance", "answer.ticket_timing", "answer.feedback"
    ).to_csv(filename)
    print(f"Saved {filename} (EDSL {version('edsl')}).")


if __name__ == "__main__":
    main()
