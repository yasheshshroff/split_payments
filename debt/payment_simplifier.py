#!/usr/bin/env python3
"""
Advanced Payment Simplifier for Friends

This program takes a matrix of payments among a group of friends and simplifies
the payments by minimizing the number of transactions needed.

Uses heapq for efficient priority queue operations and numpy for matrix calculations.
The algorithm finds the optimal way to settle all debts with minimum transactions.

The input is a square matrix where matrix[i][j] represents the amount that
person i owes to person j.
"""

import heapq
import numpy as np
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class Transaction:
    """Represents a simplified transaction between two people."""
    payer: str
    payee: str
    amount: float
    
    def __str__(self) -> str:
        return f"{self.payer} pays {self.payee}: ${self.amount:.2f}"


class PaymentSimplifier:
    """
    Efficient payment simplification using heapq for optimal debt resolution.
    
    This implementation uses min-heaps to efficiently match debtors with creditors,
    minimizing the total number of transactions needed to settle all debts.
    """
    
    def __init__(self, names: List[str], payment_matrix: np.ndarray):
        """
        Initialize the payment simplifier.
        
        Args:
            names: List of friend names
            payment_matrix: Square numpy array where matrix[i][j] is amount person i owes person j
        """
        self.names = names
        self.n = len(names)
        self.payment_matrix = payment_matrix.copy()
        
        if self.payment_matrix.shape != (self.n, self.n):
            raise ValueError("Payment matrix must be square and match number of names")
        
        # Validate that diagonal is zeros (nobody owes themselves)
        if not np.allclose(np.diag(self.payment_matrix), 0):
            raise ValueError("Diagonal elements must be zero (people can't owe themselves)")
    
    def calculate_net_balances(self) -> np.ndarray:
        """
        Calculate net balance for each person using numpy operations.
        
        Returns:
            Array where positive values indicate money owed to person,
            negative values indicate money person owes
        """
        # Amount each person is owed (sum of each column)
        owed_amounts = np.sum(self.payment_matrix, axis=0)
        # Amount each person owes (sum of each row)
        owes_amounts = np.sum(self.payment_matrix, axis=1)
        # Net balance = what they're owed - what they owe
        return owed_amounts - owes_amounts
    
    def simplify_payments_heapq(self) -> List[Transaction]:
        """
        Simplify payments using heapq for efficient matching.
        
        Uses two heaps:
        - Max heap for creditors (people owed money)
        - Max heap for debtors (people who owe money)
        
        Returns:
            List of Transaction objects representing simplified payments
        """
        net_balances = self.calculate_net_balances()
        transactions = []
        
        # Create max heaps using negative values (since heapq is min-heap)
        # Creditors: people who are owed money (positive balance)
        creditors = []  # Will store (-amount, person_index)
        # Debtors: people who owe money (negative balance)  
        debtors = []    # Will store (-amount, person_index)
        
        for i, balance in enumerate(net_balances):
            if balance > 1e-6:  # Small threshold for floating point precision
                heapq.heappush(creditors, (-balance, i))  # Negative for max heap
            elif balance < -1e-6:
                heapq.heappush(debtors, (balance, i))     # Already negative, so min heap = max debt
        
        # Process transactions using heap operations
        while creditors and debtors:
            # Get the largest creditor and largest debtor
            neg_credit_amount, creditor_idx = heapq.heappop(creditors)
            debt_amount, debtor_idx = heapq.heappop(debtors)
            
            credit_amount = -neg_credit_amount  # Convert back to positive
            debt_amount = -debt_amount          # Convert back to positive
            
            # Calculate transaction amount (minimum of what's owed and available)
            transaction_amount = min(credit_amount, debt_amount)
            
            if transaction_amount > 1e-6:  # Only record meaningful transactions
                transactions.append(Transaction(
                    payer=self.names[debtor_idx],
                    payee=self.names[creditor_idx],
                    amount=round(transaction_amount, 2)
                ))
            
            # Update remaining balances
            remaining_credit = credit_amount - transaction_amount
            remaining_debt = debt_amount - transaction_amount
            
            # Push back to heaps if there's remaining balance
            if remaining_credit > 1e-6:
                heapq.heappush(creditors, (-remaining_credit, creditor_idx))
            if remaining_debt > 1e-6:
                heapq.heappush(debtors, (-remaining_debt, debtor_idx))
        
        return transactions
    
    def validate_solution(self, transactions: List[Transaction]) -> bool:
        """
        Validate that the simplified transactions settle all debts correctly.
        
        Args:
            transactions: List of simplified transactions
            
        Returns:
            True if the solution is valid, False otherwise
        """
        # Calculate net effect of simplified transactions
        net_effects = np.zeros(self.n)
        
        for transaction in transactions:
            payer_idx = self.names.index(transaction.payer)
            payee_idx = self.names.index(transaction.payee)
            
            net_effects[payer_idx] -= transaction.amount  # Payer loses money
            net_effects[payee_idx] += transaction.amount  # Payee gains money
        
        # Compare with original net balances
        original_balances = self.calculate_net_balances()
        
        # Check if they match within tolerance
        return np.allclose(net_effects, original_balances, atol=1e-6)
    
    def get_statistics(self, transactions: List[Transaction]) -> Dict[str, float]:
        """
        Calculate statistics about the simplification.
        
        Args:
            transactions: List of simplified transactions
            
        Returns:
            Dictionary with statistics
        """
        if not transactions:
            return {
                "num_transactions": 0,
                "total_amount": 0.0,
                "avg_transaction": 0.0,
                "max_transaction": 0.0,
                "min_transaction": 0.0
            }
        
        amounts = [t.amount for t in transactions]
        total_original = np.sum(self.payment_matrix[self.payment_matrix > 0])
        
        return {
            "num_transactions": len(transactions),
            "total_amount": sum(amounts),
            "avg_transaction": np.mean(amounts),
            "max_transaction": max(amounts),
            "min_transaction": min(amounts),
            "reduction_ratio": len(transactions) / np.count_nonzero(self.payment_matrix) if np.count_nonzero(self.payment_matrix) > 0 else 0
        }
    
    def print_original_matrix(self):
        """Print the original payment matrix in a readable format."""
        print("Original Payment Matrix:")
        print("Rows = Payer, Columns = Payee")
        print()
        
        # Header
        print("        ", end="")
        for name in self.names:
            print(f"{name:>10}", end="")
        print()
        
        # Matrix rows
        for i, name in enumerate(self.names):
            print(f"{name:<8}", end="")
            for j in range(self.n):
                if i == j:
                    print(f"{'---':>10}", end="")
                else:
                    print(f"{self.payment_matrix[i][j]:>10.2f}", end="")
            print()
        print()
    
    def print_net_balances(self):
        """Print net balances for each person."""
        net_balances = self.calculate_net_balances()
        print("Net Balances:")
        total_positive = 0
        total_negative = 0
        
        for name, balance in zip(self.names, net_balances):
            if balance > 1e-6:
                print(f"{name}: Should receive ${balance:.2f}")
                total_positive += balance
            elif balance < -1e-6:
                print(f"{name}: Should pay ${-balance:.2f}")
                total_negative += -balance
            else:
                print(f"{name}: Balanced")
        
        print(f"\nTotal to be paid out: ${total_positive:.2f}")
        print(f"Total to be paid in: ${total_negative:.2f}")
        print(f"Balance check: ${abs(total_positive - total_negative):.2f} (should be ~0)")
        print()
    
    def print_simplified_transactions(self, transactions: List[Transaction]):
        """Print the simplified transactions with statistics."""
        if not transactions:
            print("No transactions needed - everyone is already balanced!")
            return
        
        print(f"Simplified Transactions:")
        print("=" * 50)
        
        for i, transaction in enumerate(transactions, 1):
            print(f"{i:2d}. {transaction}")
        
        # Print statistics
        stats = self.get_statistics(transactions)
        print("\nTransaction Statistics:")
        print("=" * 50)
        print(f"Number of transactions: {stats['num_transactions']}")
        print(f"Total amount: ${stats['total_amount']:.2f}")
        print(f"Average transaction: ${stats['avg_transaction']:.2f}")
        print(f"Largest transaction: ${stats['max_transaction']:.2f}")
        print(f"Smallest transaction: ${stats['min_transaction']:.2f}")
        print(f"Reduction ratio: {stats['reduction_ratio']:.2%}")
        print()
    
    def run_simplification(self) -> List[Transaction]:
        """Run the complete simplification process and display results."""
        print("=" * 70)
        print("ADVANCED PAYMENT SIMPLIFIER")
        print("Using heapq for optimal debt resolution")
        print("=" * 70)
        print()
        
        self.print_original_matrix()
        self.print_net_balances()
        
        transactions = self.simplify_payments_heapq()
        self.print_simplified_transactions(transactions)
        
        # Validate the solution
        if self.validate_solution(transactions):
            print("✓ Solution validated successfully!")
        else:
            print("✗ Solution validation failed!")
        
        return transactions


def create_example_matrix() -> Tuple[List[str], np.ndarray]:
    """Create an example payment matrix for demonstration."""
    friends = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
    
    # More complex example with 5 friends
    payments = np.array([
        [0,    25,   15,   0,    30],   # Alice owes
        [0,    0,    35,   20,   0],    # Bob owes  
        [10,   0,    0,    40,   15],   # Charlie owes
        [5,    0,    0,    0,    25],   # Diana owes
        [0,    15,   0,    10,   0]     # Eve owes
    ], dtype=float)
    
    return friends, payments


def example_usage():
    """Demonstrate the payment simplifier with a complex example."""
    print("Running advanced example with 5 friends...")
    print()
    
    friends, payments = create_example_matrix()
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    return transactions


def interactive_mode():
    """Interactive mode for user input."""
    print("Welcome to Advanced Payment Simplifier!")
    print("=" * 50)
    
    # Get number of friends
    while True:
        try:
            n = int(input("How many friends are in the group? "))
            if n > 1:
                break
            else:
                print("Please enter a number greater than 1.")
        except ValueError:
            print("Please enter a valid number.")
    
    # Get friend names
    print(f"\nEnter the names of {n} friends:")
    friends = []
    for i in range(n):
        name = input(f"Friend {i+1}: ").strip()
        friends.append(name)
    
    # Initialize payment matrix
    payments = np.zeros((n, n))
    
    print(f"\nNow enter the payment amounts.")
    print("For each pair, enter how much the first person owes the second person.")
    print("Enter 0 if no money is owed.")
    print()
    
    # Get payment amounts
    for i in range(n):
        for j in range(n):
            if i != j:
                while True:
                    try:
                        prompt = f"How much does {friends[i]} owe {friends[j]}? $"
                        amount = float(input(prompt))
                        if amount >= 0:
                            payments[i][j] = amount
                            break
                        else:
                            print("Please enter a non-negative amount.")
                    except ValueError:
                        print("Please enter a valid number.")
    
    print("\n" + "=" * 70)
    
    # Run simplification
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    return transactions


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        example_usage()
        print("\nTo run in interactive mode, use:")
        print("python debt/payment_simplifier.py --interactive")
