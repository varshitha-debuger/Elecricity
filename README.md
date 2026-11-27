# Elecricity
Progressive Electricity Billing
1. Project Description
This Python program calculates household electricity bills for multiple months. It uses progressive consumption slabs, a fixed charge, a surcharge, and a rebate. It then compares consecutive monthly bills and flags unusually large increases.

2. Problem Statement
Electricity charges may change as household consumption moves into higher usage slabs. Manually calculating each bill and comparing bills across months can be time-consuming. The objective is to create a Python program that calculates monthly bills accurately and identifies unusual increases.

3. Objectives
Calculate energy charges using progressive electricity slabs.
Add a fixed monthly charge.
Calculate a percentage surcharge.
Apply a rebate when consumption meets the configured condition.
Display a detailed bill summary for multiple months.
Compare consecutive monthly bills and identify unusual increases.
4. Assumptions
The tariff values below are sample values for demonstrating the program. They are not an official electricity tariff. Edit the constants near the top of electricity_billing.py to use the rates applicable to your area.

Component	Assumption
First 100 units	Rs. 1.50 per unit
Next 100 units	Rs. 2.50 per unit
Next 300 units	Rs. 4.00 per unit
Above 500 units	Rs. 6.00 per unit
Fixed charge	Rs. 75 per month
Surcharge	5% of energy charge + fixed charge
Rebate	Rs. 25 when consumption is 100 units or less
Unusual increase	At least 30% and at least Rs. 100 more than the previous bill
Additional assumptions:

Slabs are progressive: each rate applies only to the units within that slab.
The surcharge is calculated before subtracting the rebate.
The rebate is subtracted from the final amount; the bill cannot be less than zero.
Month names are entered in chronological order.
An unusual increase is checked against the immediately preceding month.
A percentage increase is not calculated when the previous bill is zero.
5. Algorithm
Start.
Read the number of months (at least two).
For each month, read the month name and units consumed.
Calculate energy charge slab by slab.
Add the fixed charge.
Calculate the surcharge.
Check rebate eligibility and subtract the rebate.
Store the month's units and bill details.
Display the bill summary for all months.
Compare each month's total with the previous month's total.
If the increase is at least 30% and at least Rs. 100, display an unusual-increase alert.
Display the highest and lowest bills and the conclusion.
Stop.
6. Pseudocode
START
    READ number_of_months

    WHILE number_of_months < 2
        DISPLAY "Enter at least 2 months"
        READ number_of_months
    END WHILE

    FOR each month
        READ month_name
        READ units

        remaining_units = units
        energy_charge = 0

        FOR each slab
            FIND units applicable to slab
            energy_charge = energy_charge + units_in_slab * slab_rate
            remaining_units = remaining_units - units_in_slab
        END FOR

        fixed_charge = configured fixed charge
        surcharge = (energy_charge + fixed_charge) * surcharge_rate / 100

        IF units <= rebate_limit
            rebate = rebate_amount
        ELSE
            rebate = 0
        END IF

        total_bill = energy_charge + fixed_charge + surcharge - rebate
        STORE month and bill details
    END FOR

    DISPLAY all monthly bills

    FOR each month after the first month
        difference = current_bill - previous_bill
        percentage_change = difference / previous_bill * 100

        IF difference >= minimum_increase AND
           percentage_change >= unusual_increase_percent
            DISPLAY unusual increase alert
        END IF
    END FOR

    DISPLAY highest bill and lowest bill
STOP
7. Python Source Code
The complete source code is in electricity_billing.py.

Python concepts used
Variables and constants
Data types
Input and output
Arithmetic operators
if, else, and while
for loops
Lists and dictionaries
Functions
Exception handling (try / except)
Formatted strings
8. How to Run
Install Python 3.
Download or clone this repository.
Open a terminal in the project folder.
Run:
python electricity_billing.py
Enter at least two months, their names, and the electricity units consumed.
No external Python packages are required.

9. Sample Test Cases
The following expected values use the sample tariff settings in the program.

Test	Units	Energy charge (Rs.)	Total bill (Rs.)
1	50	75.00	128.75
2	100	150.00	207.50
3	150	275.00	442.50
4	250	675.00	862.50
5	600	2,250.00	2,441.25
Example monthly comparison
For 100 units followed by 250 units:

100 units: Rs. 207.50
250 units: Rs. 862.50
Increase: Rs. 655.00 (315.7%)
Expected result: ALERT: Unusual bill increase detected.
10. Conclusion
The Progressive Electricity Billing program calculates household electricity bills using progressive slabs, fixed charges, surcharges, and rebates. It compares bills across multiple months and identifies increases that cross the configured percentage and rupee thresholds. The tariff values and alert thresholds can be modified to suit the required electricity provider.

11. Repository Structure
Progressive-Electricity-Billing/
│
├── electricity_billing.py
└── README.md
12. Student Details
Update these details before submitting:

Name: Juturi varshitha
Roll Number: N26V01A0407
Branch: CSE
Section: Section-5
Case Study: Progressive Electricity Billing
