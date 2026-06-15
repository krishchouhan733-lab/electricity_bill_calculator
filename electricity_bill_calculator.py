def electricity_bill_calculate():
    print("========== Electricity Bill Calculate System ==========\n")
    
    try:
        # Ask the user how many flats they want to process
        total_flats = int(input("How many flats do you want to calculate the bill for? "))
    except ValueError:
        print("Invalid input! Please enter a whole number (e.g., 10, 15).")
        return
        
    print("\n=======================================================")
    
    # This loop will repeat the process for the number of flats you entered
    for i in range(total_flats):
        print(f"\n--- Entering details for Flat {i + 1} of {total_flats} ---")
        
        flat_number = input("Enter Flat Number: ")
        
        try:
            first_reading = float(input("Enter 1st month (previous) reading: "))
            second_reading = float(input("Enter 2nd month (current) reading: "))
            
            units_consumed = second_reading - first_reading
            
            if units_consumed < 0:
                print("\nError: 2nd month reading must be higher than the 1st. Skipping this flat...")
                continue # This skips the rest of the code and moves to the next flat
                
            bill_amount = units_consumed * 12
            
            # Print the result for this specific flat
            print("\n---------------- Result ----------------")
            print(f"Flat Number    : {flat_number}")
            print(f"Units Consumed : {units_consumed} units")
            print(f"Total Bill     : ₹{bill_amount:.2f}")
            print("----------------------------------------")
            
        except ValueError:
            print("\nInvalid input! Please enter numbers for the meter readings. Skipping this flat...")

    # Final message when all flats are done
    print("\n========== All Calculations Complete ==========")

# Run the program
if __name__ == "__main__":
    electricity_bill_calculate()