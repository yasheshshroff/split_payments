#!/usr/bin/env python3
"""
Flask Web Application for Advanced Payment Simplifier

A web interface for the payment simplification algorithm that allows users
to input payment matrices and get simplified transaction results.
"""

from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import numpy as np
import json
from typing import List, Dict, Any
from debt.payment_simplifier import PaymentSimplifier, Transaction
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

def format_currency(amount: float) -> str:
    """Format currency for display."""
    return f"${amount:.2f}"

def parse_payment_data(form_data: Dict[str, Any]) -> tuple[List[str], np.ndarray]:
    """Parse form data into names and payment matrix."""
    # Get number of friends
    num_friends = int(form_data.get('num_friends', 0))
    
    # Get friend names
    names = []
    for i in range(num_friends):
        name = form_data.get(f'name_{i}', '').strip()
        if not name:
            name = f"Person {i+1}"
        names.append(name)
    
    # Get payment matrix
    matrix = np.zeros((num_friends, num_friends))
    for i in range(num_friends):
        for j in range(num_friends):
            if i != j:  # Skip diagonal
                amount_str = form_data.get(f'payment_{i}_{j}', '0')
                try:
                    amount = float(amount_str) if amount_str else 0.0
                    matrix[i][j] = max(0, amount)  # Ensure non-negative
                except ValueError:
                    matrix[i][j] = 0.0
    
    return names, matrix

def format_transaction_for_web(transaction: Transaction) -> Dict[str, Any]:
    """Format transaction for web display."""
    return {
        'payer': transaction.payer,
        'payee': transaction.payee,
        'amount': transaction.amount,
        'amount_formatted': format_currency(transaction.amount)
    }

@app.route('/')
def index():
    """Home page with input form."""
    return render_template('index.html')

@app.route('/example')
def example():
    """Show pre-filled example."""
    # Create example data
    friends = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
    payments = np.array([
        [0,    25,   15,   0,    30],   # Alice owes
        [0,    0,    35,   20,   0],    # Bob owes  
        [10,   0,    0,    40,   15],   # Charlie owes
        [5,    0,    0,    0,    25],   # Diana owes
        [0,    15,   0,    10,   0]     # Eve owes
    ], dtype=float)
    
    try:
        simplifier = PaymentSimplifier(friends, payments)
        transactions = simplifier.simplify_payments_heapq()
        
        # Format data for template
        net_balances = simplifier.calculate_net_balances()
        balance_info = []
        for i, (name, balance) in enumerate(zip(friends, net_balances)):
            if balance > 1e-6:
                balance_info.append({
                    'name': name,
                    'type': 'receive',
                    'amount': balance,
                    'amount_formatted': format_currency(balance)
                })
            elif balance < -1e-6:
                balance_info.append({
                    'name': name,
                    'type': 'pay',
                    'amount': -balance,
                    'amount_formatted': format_currency(-balance)
                })
            else:
                balance_info.append({
                    'name': name,
                    'type': 'balanced',
                    'amount': 0,
                    'amount_formatted': format_currency(0)
                })
        
        # Format transactions
        formatted_transactions = [format_transaction_for_web(t) for t in transactions]
        
        # Get statistics
        stats = simplifier.get_statistics(transactions)
        
        return render_template('results.html',
                             friends=friends,
                             payment_matrix=payments.tolist(),
                             balance_info=balance_info,
                             transactions=formatted_transactions,
                             stats=stats,
                             num_friends=len(friends),
                             is_example=True)
    
    except Exception as e:
        flash(f'Error processing example: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/simplify', methods=['POST'])
def simplify():
    """Process payment simplification."""
    try:
        # Parse form data
        names, matrix = parse_payment_data(request.form)
        
        if len(names) < 2:
            flash('Please enter at least 2 friends.', 'error')
            return redirect(url_for('index'))
        
        # Create simplifier and process
        simplifier = PaymentSimplifier(names, matrix)
        transactions = simplifier.simplify_payments_heapq()
        
        # Validate solution
        if not simplifier.validate_solution(transactions):
            flash('Solution validation failed. Please check your input.', 'error')
            return redirect(url_for('index'))
        
        # Format data for template
        net_balances = simplifier.calculate_net_balances()
        balance_info = []
        for i, (name, balance) in enumerate(zip(names, net_balances)):
            if balance > 1e-6:
                balance_info.append({
                    'name': name,
                    'type': 'receive',
                    'amount': balance,
                    'amount_formatted': format_currency(balance)
                })
            elif balance < -1e-6:
                balance_info.append({
                    'name': name,
                    'type': 'pay',
                    'amount': -balance,
                    'amount_formatted': format_currency(-balance)
                })
            else:
                balance_info.append({
                    'name': name,
                    'type': 'balanced',
                    'amount': 0,
                    'amount_formatted': format_currency(0)
                })
        
        # Format transactions
        formatted_transactions = [format_transaction_for_web(t) for t in transactions]
        
        # Get statistics
        stats = simplifier.get_statistics(transactions)
        
        return render_template('results.html',
                             friends=names,
                             payment_matrix=matrix.tolist(),
                             balance_info=balance_info,
                             transactions=formatted_transactions,
                             stats=stats,
                             num_friends=len(names),
                             is_example=False)
    
    except Exception as e:
        flash(f'Error processing payments: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/api/simplify', methods=['POST'])
def api_simplify():
    """API endpoint for payment simplification."""
    try:
        data = request.json
        
        if not data or 'friends' not in data or 'payments' not in data:
            return jsonify({'error': 'Missing required data: friends and payments'}), 400
        
        friends = data['friends']
        payments_list = data['payments']
        
        if len(friends) != len(payments_list) or any(len(row) != len(friends) for row in payments_list):
            return jsonify({'error': 'Payment matrix must be square and match number of friends'}), 400
        
        # Convert to numpy array
        payments = np.array(payments_list, dtype=float)
        
        # Create simplifier and process
        simplifier = PaymentSimplifier(friends, payments)
        transactions = simplifier.simplify_payments_heapq()
        
        # Format response
        response = {
            'transactions': [
                {
                    'payer': t.payer,
                    'payee': t.payee,
                    'amount': t.amount
                } for t in transactions
            ],
            'statistics': simplifier.get_statistics(transactions),
            'validation_passed': simplifier.validate_solution(transactions)
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'service': 'payment-simplifier'})

@app.errorhandler(404)
def not_found(error):
    return render_template('error.html', 
                         error_code=404, 
                         error_message="Page not found"), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('error.html', 
                         error_code=500, 
                         error_message="Internal server error"), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
