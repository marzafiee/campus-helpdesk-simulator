"""this is the menu. it asks for input, calls Helpdesk and prints the result
so NO RULES LIVE HERE - Helpdesk still validates everything

functions in this file:

print_request_row(request)
    docstring: prints one waiting request as a short row
    why: keeps each waiting-list row consistent and easy to scan
    scenario: print_request_row(request_b) -> prints Student B, Wi-Fi and 5 min on one row
main()
    docstring: creates one helpdesk and runs the menu loop until the user picks 0
    why: connects menu input and output to Helpdesk operations
    scenario: main() -> asks "Load the sample requests? (y/n)" before showing the menu"""

from helpdesk import Helpdesk
from sample_requests import DEMO_REQUESTS

MENU = """
~~~~~ Campus Helpdesk ~~~~~~
1. Register a request
2. View waiting requests
3. Process the next request
4. Undo processing
5. Find a request
6. Show categories
7. Show a sorted report
0. Exit"""


def print_request_row(request) -> None:
    """prints one waiting request as a short row"""
    print(f"  ID {request.request_id} | {request.student_alias} | "
          f"{request.category} | {request.estimated_minutes} min")


def main() -> None:
    """creates one helpdesk and runs the menu loop until the user picks 0"""
    helpdesk = Helpdesk()
    if input("Load the sample requests? (y/n): ").strip().lower() == "y":
        print(f"Loaded {helpdesk.load_samples(DEMO_REQUESTS)} sample requests.")

    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            alias = input("Student alias: ")
            category = input("Category: ")
            description = input("Description: ")
            minutes_text = input("Estimated minutes: ")
            try:
                minutes = int(minutes_text)
            except ValueError:
                print("Rejected! Estimated minutes must be a whole number.")
                continue
            try:
                request = helpdesk.register(alias, category, description, minutes)
                print(f"Registered request #{request.request_id}.")
            except ValueError as error:
                print(f"Rejected: {error}")

        elif choice == "2":
            waiting = helpdesk.waiting_requests()
            if len(waiting) == 0:
                print("No requests are waiting.")
            else:
                print("Waiting requests (front to rear):")
                for request in waiting:
                    print_request_row(request)

        elif choice == "3":
            request = helpdesk.process_next()
            if request is None:
                print("Nothing to process as the waiting line is empty.")
            else:
                print(f"Processed request #{request.request_id}.")

        elif choice == "4":
            request = helpdesk.undo()
            if request is None:
                print("Nothing to undo: no processed requests.")
            else:
                print(f"Undid request #{request.request_id}; it is back at the front.")

        elif choice == "5":
            try:
                request_id = int(input("Request ID: "))
            except ValueError:
                print("Please enter a whole number.")
                continue
            request = helpdesk.find_by_id(request_id)
            if request is None:
                print(f"Request #{request_id} not found.")
            else:
                print(f"ID: {request.request_id}")
                print(f"Student alias: {request.student_alias}")
                print(f"Category: {request.category}")
                print(f"Description: {request.description}")
                print(f"Estimated minutes: {request.estimated_minutes}")
                print(f"Status: {request.status}")

        elif choice == "6":
            for line in helpdesk.category_lines():
                print(line)

        elif choice == "7":
            pick = input("Sort with 1) insertion sort or 2) merge sort: ").strip()
            algorithm = "insertion" if pick == "1" else "merge" if pick == "2" else ""
            report = helpdesk.sorted_report(algorithm)
            if report is None:
                print("Please choose 1 or 2.")
            elif len(report) == 0:
                print("No requests registered yet.")
            else:
                print("Report by estimated minutes, then ID:")
                for request in report:
                    print(f"  {request}")

        elif choice == "0":
            print("Adios amigo!")
            break

        else:
            print("Please choose a number from the menu!!")


if __name__ == "__main__":
    main()