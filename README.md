# Advanced Payment Simplifier - Web App

🌐 **[Live Web Application](https://split-payments.onrender.com)** | 💻 [CLI Version (cli branch)](../../tree/cli)

A modern web application that takes a matrix of payments among a group of friends and simplifies the payments by minimizing the number of transactions needed.

![Payment Simplifier Screenshot](https://img.shields.io/badge/Web%20App-Live-brightgreen)

## Features

### Web Application
- **📱 Responsive Design**: Modern Bootstrap 5 interface that works on all devices
- **🎯 Dynamic Input**: Interactive payment matrix that updates as you type
- **📊 Beautiful Results**: Visual display of net balances and simplified transactions
- **📋 Copy Results**: One-click copy to clipboard functionality
- **🔗 API Endpoint**: RESTful API for programmatic access
- **⚡ Real-time Validation**: Instant feedback and error handling

### Algorithm
- **🚀 Efficient Algorithm**: Uses `heapq` for optimal debt resolution with O(n log n) complexity
- **🧮 NumPy Integration**: Leverages NumPy for fast matrix operations
- **✅ Solution Validation**: Automatically validates that simplified transactions settle all debts correctly  
- **📈 Comprehensive Statistics**: Provides detailed statistics about the simplification

## 🌐 Live Demo

Try the live web application: **[https://split-payments.onrender.com](https://split-payments.onrender.com)**

## 🚀 Quick Start

### Option 1: Use the Web App (Recommended)
Simply visit [https://split-payments.onrender.com](https://split-payments.onrender.com) - no installation required!

### Option 2: Run Locally

```bash
# Clone the repository
git clone https://github.com/yasheshshroff/split_payments.git
cd split_payments

# Install dependencies
uv sync

# Run the web application
PORT=8080 uv run python app.py

# Visit http://localhost:8080
```

### Option 3: Deploy Your Own

Deploy to your preferred platform:

#### Deploy to Railway
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/your-template)

#### Deploy to Render  
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

#### Deploy to Heroku
```bash
heroku create your-app-name
git push heroku main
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

## 🏗️ Project Structure

```
split_payments/
├── app.py                       # Flask web application
├── debt/
│   └── payment_simplifier.py   # Core algorithm implementation
├── templates/                   # HTML templates
│   ├── base.html               # Base template with styling
│   ├── index.html              # Main input form
│   ├── results.html            # Results display
│   └── error.html              # Error page
├── gunicorn.conf.py            # Production server config
├── Procfile                    # Heroku deployment
├── render.yaml                 # Render deployment
├── railway.toml               # Railway deployment
├── pyproject.toml             # Dependencies
└── README.md                  # This file
```

## 🔌 API Usage

The web application also provides a REST API endpoint:

```bash
# POST /api/simplify
curl -X POST https://split-payments.onrender.com/api/simplify \
  -H "Content-Type: application/json" \
  -d '{
    "friends": ["Alice", "Bob", "Charlie"],
    "payments": [
      [0, 20, 10],
      [0, 0, 15],
      [0, 0, 0]
    ]
  }'
```

**Response:**
```json
{
  "transactions": [
    {"payer": "Alice", "payee": "Charlie", "amount": 25.0},
    {"payer": "Alice", "payee": "Bob", "amount": 5.0}
  ],
  "statistics": {
    "num_transactions": 2,
    "total_amount": 30.0,
    "avg_transaction": 15.0,
    "reduction_ratio": 0.67
  },
  "validation_passed": true
}
```

## 🌟 Screenshots

### Input Form
Clean, intuitive interface for entering friend names and payment amounts.

### Results Display
Beautiful visualization of net balances and simplified transactions with statistics.

### Mobile Responsive
Fully responsive design that works perfectly on phones and tablets.

## 🤝 Contributing

We welcome contributions! Here are some ways to help:

- 🐛 **Report bugs** by opening an issue
- 💡 **Suggest features** for the web interface
- 🎨 **Improve the UI/UX** with better styling
- ⚡ **Optimize the algorithm** for better performance
- 📖 **Improve documentation** and examples
- 🧪 **Add more test cases** for edge scenarios

### Development Setup

```bash
# Clone the repo
git clone https://github.com/yasheshshroff/split_payments.git
cd split_payments

# Create virtual environment
uv sync

# Run in development mode
FLASK_ENV=development PORT=8080 uv run python app.py
```

## 📄 License

MIT License - feel free to use this project for any purpose.

## ❤️ Author

Made with love by [Yashesh Shroff](https://github.com/yasheshshroff)

---

⭐ **Star this repo** if you found it helpful!

🔗 **Share it** with friends who need to split payments!
