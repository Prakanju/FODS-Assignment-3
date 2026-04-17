
import csv
from datetime import datetime


def run_operations(nums):
    ops = {}
    ops['Addition']       = sum(nums)
    ops['Subtraction']    = nums[0] - sum(nums[1:]) if len(nums) > 1 else nums[0]
    ops['Multiplication'] = 1
    for n in nums:
        ops['Multiplication'] *= n
    ops['Division'] = round(nums[0] / nums[1], 4) if len(nums) > 1 and nums[1] != 0 else "N/A"
    return ops


def collect_numbers():
    num_list = []
    print("\nEnter integers one by one. Type -1 to stop.")
    while True:
        try:
            entry = int(input("Number: "))
            if entry == -1:
                break
            num_list.append(entry)
        except ValueError:
            print("Please enter a valid integer.")
    return num_list


# Generate a single timestamped filename for this session
stamp   = datetime.now().strftime("%Y%m%d_%H%M%S")
outfile = f"log_{stamp}.csv"

# Write header to the file once
with open(outfile, 'w', newline='') as f:
    csv.writer(f).writerow(['Round', 'Operation', 'Numbers Used', 'Result'])

round_no = 0

# Main loop — continues until the user chooses to exit
while True:
    print("\n--- Operations Logger ---")
    print("1. Perform operations on a list of numbers")
    print("2. Exit and view results")
    choice = input("Choice: ").strip()

    if choice == '1':
        num_list = collect_numbers()

        if not num_list:
            print("No numbers entered. Try again.")
            continue

        round_no += 1
        results = run_operations(num_list)
        nums_str = str(num_list)

        # Append this round's results to the CSV file
        with open(outfile, 'a', newline='') as f:
            writer = csv.writer(f)
            for op, val in results.items():
                writer.writerow([round_no, op, nums_str, val])

        print(f"\nRound {round_no} results saved.")

    elif choice == '2':
        # Display the full file contents on exit
        print(f"\nResults saved to: {outfile}")
        print("\nFile contents:")
        print("-" * 55)
        print(f"{'Round':<8} {'Operation':<18} {'Numbers':<18} {'Result'}")
        print("-" * 55)
        with open(outfile, 'r', newline='') as f:
            reader = csv.reader(f)
            next(reader)  # skip header
            for row in reader:
                print(f"{row[0]:<8} {row[1]:<18} {row[2]:<18} {row[3]}")
        print("-" * 55)
        print("Goodbye!")
        break

    else:
        print("Please enter 1 or 2.")
