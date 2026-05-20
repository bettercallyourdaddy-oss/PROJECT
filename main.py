from repository.crime_record_management import CrimeRecordManagement
from exception.crime_not_found_exception import CrimeNotFoundException


def print_menu():
    print("\n1. Add Crime Record")
    print("2. Update Crime Status")
    print("3. Delete Crime Record")
    print("4. View All Crime Records")
    print("5. Search by Suspect Name and Crime Type")
    print("6. Filter by Excluding Crime Type and Location")
    print("7. Exit\n")


def print_records(records):
    print(f"\n{'ID':<5} {'Suspect':<15} {'Type':<15} {'Location':<20} {'Status':<15}")
    print("-" * 70)
    for r in records:
        print(f"{r.crime_id:<5} {r.suspect_name:<15} {r.crime_type:<15} {r.location:<20} {r.status:<15}")


def main():
    manager = CrimeRecordManagement()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- Add Crime Record ---\n")
            try:
                suspect_name = input("Enter Suspect Name: ").strip()
                crime_type = input("Enter Crime Type: ").strip()
                location = input("Enter Location: ").strip()
                status = input("Enter Status: ").strip()
                if manager.add_crime(suspect_name, crime_type, location, status):
                    print("\nCrime record added successfully!")
                else:
                    print("\nFailed to add crime record.")
            except Exception as e:
                print(f"\nError: {e}")

        elif choice == "2":
            print("\n--- Update Crime Status ---\n")
            try:
                crime_id = int(input("Enter Crime ID: ").strip())
                status = input("Enter new Status: ").strip()
                manager.update_status(crime_id, status)
                print("\nCrime status updated successfully!")
            except ValueError:
                print("\nInvalid input. Crime ID must be a number.")
            except CrimeNotFoundException as e:
                print(f"\n{e}")

        elif choice == "3":
            print("\n--- Delete Crime Record ---\n")
            try:
                crime_id = int(input("Enter Crime ID to delete: ").strip())
                manager.delete_crime(crime_id)
                print("\nCrime record deleted successfully!")
            except ValueError:
                print("\nInvalid input. Crime ID must be a number.")
            except CrimeNotFoundException as e:
                print(f"\n{e}")

        elif choice == "4":
            print("\n--- All Crime Records ---")
            records = manager.get_all_crimes()
            if records:
                print_records(records)
            else:
                print("\nNo crime records found.")

        elif choice == "5":
            print("\n--- Search by Suspect Name and Crime Type ---\n")
            try:
                suspect_name = input("Enter Suspect Name: ").strip()
                crime_type = input("Enter Crime Type: ").strip()
                records = manager.search_by_name_and_crime_type(suspect_name, crime_type)
                print(f"\nFound {len(records)} record(s):")
                print_records(records)
            except CrimeNotFoundException as e:
                print(f"\n{e}")

        elif choice == "6":
            print("\n--- Filter by Excluding Crime Type and Location ---\n")
            try:
                excluded_crime_type = input("Enter Crime Type to Exclude: ").strip()
                location = input("Enter Location to Filter: ").strip()
                records = manager.filter_exclude_crime_type_and_location(excluded_crime_type, location)
                if records:
                    print_records(records)
                else:
                    print("\nNo records match the filter criteria.")
            except Exception as e:
                print(f"\nError: {e}")

        elif choice == "7":
            manager.close_connection()
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice. Please select a valid option.")


if __name__ == "__main__":
    main()
