# Advanced Payment Simplifier - CLI Version

A command-line Python program that takes a matrix of payments among a group of friends and simplifies the payments by minimizing the number of transactions needed.

> **Note**: This is the CLI branch. For the web application version, see the `main` branch or visit the [live web app](https://split-payments.onrender.com).

## Features

- **Efficient Algorithm**: Uses `heapq` for optimal debt resolution with O(n log n) complexity
- **NumPy Integration**: Leverages NumPy for fast matrix operations
- **Solution Validation**: Automatically validates that simplified transactions settle all debts correctly  
- **Comprehensive Statistics**: Provides detailed statistics about the simplification
- **Interactive Mode**: User-friendly interactive input mode
- **Robust Testing**: Includes comprehensive test suite with various scenarios

## Installation

This project uses `uv` for dependency management. Make sure you have `uv` installed.

```bash
# Clone or create the project directory
mkdir Debt && cd Debt

# Initialize with uv (if starting fresh)
uv init

# Add dependencies
uv add numpy

# The project is ready to use!
```

## Usage

### Basic Usage (Example Mode)

```bash
uv run python debt/payment_simplifier.py
```

This runs a predefined example with 5 friends showing complex debt relationships.

### Interactive Mode

```bash
uv run python debt/payment_simplifier.py --interactive
```

This mode allows you to input your own payment matrix interactively.

### Running Tests

```bash
uv run python test_payment_simplifier.py
```

## How It Works

### Input Format

The program takes a payment matrix where `matrix[i][j]` represents the amount that person `i` owes to person `j`.

For example, with friends Alice, Bob, Charlie:
```
        Alice   Bob   Charlie
Alice     0    20      15     # Alice owes Bob $20, Charlie $15  
Bob       0     0      25     # Bob owes Charlie $25
Charlie   5     0       0     # Charlie owes Alice $5
```

### Algorithm

1. **Calculate Net Balances**: Compute how much each person should pay or receive overall
2. **Create Priority Queues**: Use heapq to efficiently manage creditors and debtors
3. **Greedy Matching**: Match largest creditors with largest debtors to minimize transactions
4. **Validation**: Verify the solution maintains all original debt relationships

### Example Output

```
Original Payment Matrix:
Rows = Payer, Columns = Payee

             Alice       Bob   Charlie     Diana       Eve
Alice          ---     25.00     15.00      0.00     30.00
Bob           0.00       ---     35.00     20.00      0.00
Charlie      10.00      0.00       ---     40.00     15.00
Diana         5.00      0.00      0.00       ---     25.00
Eve           0.00     15.00      0.00     10.00       ---

Net Balances:
Alice: Should pay $55.00
Bob: Should pay $15.00
Charlie: Should pay $15.00
Diana: Should receive $40.00
Eve: Should receive $45.00

Simplified Transactions:
1. Alice pays Eve: $45.00
2. Bob pays Diana: $15.00  
3. Charlie pays Diana: $15.00
4. Alice pays Diana: $10.00

Transaction Statistics:
Number of transactions: 4
Total amount: $85.00
Reduction ratio: 33.33%

✓ Solution validated successfully!
```

## Key Benefits

- **Minimizes Transactions**: Reduces complex webs of payments to the minimum number needed
- **Handles Edge Cases**: Properly handles circular debts, balanced accounts, and floating-point precision
- **Scalable**: Efficiently handles large groups of people
- **Validated Results**: Every solution is mathematically verified

## Algorithm Complexity

- **Time Complexity**: O(n log n) where n is the number of people
- **Space Complexity**: O(n) for storing balances and heap structures

## Test Cases Included

1. **Simple Case**: Basic 3-person scenario
2. **Circular Debt**: Perfect circular debt that cancels out
3. **Balanced Case**: Already balanced accounts
4. **Complex Case**: Uneven debts with multiple creditors/debtors
5. **Large Group**: 6+ people with random debt patterns
6. **Precision Handling**: Floating-point precision edge cases

## Project Structure

```
Debt/
├── debt/
│   └── payment_simplifier.py    # Main implementation
├── test_payment_simplifier.py   # Comprehensive test suite
├── README.md                    # This file
├── pyproject.toml              # uv configuration
└── .venv/                      # Virtual environment
```

## Contributing

Feel free to add more test cases, improve the algorithm, or enhance the user interface. The code is well-documented and modular for easy extension.