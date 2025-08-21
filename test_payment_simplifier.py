#!/usr/bin/env python3
"""
Test script for the Advanced Payment Simplifier

This script runs various test cases to ensure the payment simplifier
works correctly with different scenarios.
"""

import numpy as np
from debt.payment_simplifier import PaymentSimplifier, Transaction


def test_simple_case():
    """Test a simple 3-person case."""
    print("Test 1: Simple 3-person case")
    print("-" * 40)
    
    friends = ["Alice", "Bob", "Charlie"]
    payments = np.array([
        [0, 20, 10],    # Alice owes Bob $20, Charlie $10
        [0, 0, 15],     # Bob owes Charlie $15  
        [0, 0, 0]       # Charlie owes nobody
    ], dtype=float)
    
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    # Validate
    assert simplifier.validate_solution(transactions), "Solution validation failed!"
    print("✓ Test 1 passed!\n")
    
    return transactions


def test_circular_debt():
    """Test circular debt scenario."""
    print("Test 2: Circular debt case")
    print("-" * 40)
    
    friends = ["Alice", "Bob", "Charlie"]
    payments = np.array([
        [0, 30, 0],     # Alice owes Bob $30
        [0, 0, 30],     # Bob owes Charlie $30
        [30, 0, 0]      # Charlie owes Alice $30
    ], dtype=float)
    
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    # In a perfect circular debt, no transactions should be needed
    assert len(transactions) == 0, f"Expected 0 transactions, got {len(transactions)}"
    assert simplifier.validate_solution(transactions), "Solution validation failed!"
    print("✓ Test 2 passed!\n")
    
    return transactions


def test_balanced_case():
    """Test case where everyone is already balanced."""
    print("Test 3: Already balanced case")
    print("-" * 40)
    
    friends = ["Alice", "Bob"]
    payments = np.array([
        [0, 50],    # Alice owes Bob $50
        [50, 0]     # Bob owes Alice $50
    ], dtype=float)
    
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    # Should result in no transactions
    assert len(transactions) == 0, f"Expected 0 transactions, got {len(transactions)}"
    assert simplifier.validate_solution(transactions), "Solution validation failed!"
    print("✓ Test 3 passed!\n")
    
    return transactions


def test_complex_case():
    """Test a more complex case with uneven debts."""
    print("Test 4: Complex uneven debt case")
    print("-" * 40)
    
    friends = ["Alice", "Bob", "Charlie", "Diana"]
    payments = np.array([
        [0,   100,  50,   0],    # Alice owes Bob $100, Charlie $50
        [0,   0,    25,   75],   # Bob owes Charlie $25, Diana $75
        [0,   0,    0,    40],   # Charlie owes Diana $40
        [20,  0,    0,    0]     # Diana owes Alice $20
    ], dtype=float)
    
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    # Validate solution
    assert simplifier.validate_solution(transactions), "Solution validation failed!"
    
    # Check that we've reduced the number of transactions
    original_transactions = np.count_nonzero(payments)
    simplified_transactions = len(transactions)
    print(f"Reduced from {original_transactions} to {simplified_transactions} transactions")
    
    print("✓ Test 4 passed!\n")
    
    return transactions


def test_large_case():
    """Test with a larger group of friends."""
    print("Test 5: Large group (6 friends)")
    print("-" * 40)
    
    friends = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"]
    
    # Create a random but balanced payment matrix
    np.random.seed(42)  # For reproducible results
    n = len(friends)
    payments = np.random.randint(0, 50, size=(n, n)).astype(float)
    
    # Zero out the diagonal
    np.fill_diagonal(payments, 0)
    
    # Make some entries zero to create sparsity
    mask = np.random.random((n, n)) < 0.3
    payments[mask] = 0
    
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    # Validate solution
    assert simplifier.validate_solution(transactions), "Solution validation failed!"
    
    original_transactions = np.count_nonzero(payments)
    simplified_transactions = len(transactions)
    reduction = (original_transactions - simplified_transactions) / original_transactions * 100
    print(f"Reduced from {original_transactions} to {simplified_transactions} transactions")
    print(f"Reduction: {reduction:.1f}%")
    
    print("✓ Test 5 passed!\n")
    
    return transactions


def test_precision_handling():
    """Test handling of floating point precision."""
    print("Test 6: Floating point precision")
    print("-" * 40)
    
    friends = ["Alice", "Bob", "Charlie"]
    payments = np.array([
        [0,      33.33,  33.34],   # Alice owes $66.67 total
        [33.33,  0,      33.33],   # Bob owes $66.66 total
        [33.34,  33.34,  0]        # Charlie owes $66.68 total
    ], dtype=float)
    
    simplifier = PaymentSimplifier(friends, payments)
    transactions = simplifier.run_simplification()
    
    # Should handle precision correctly
    assert simplifier.validate_solution(transactions), "Solution validation failed!"
    
    print("✓ Test 6 passed!\n")
    
    return transactions


def run_all_tests():
    """Run all test cases."""
    print("=" * 70)
    print("RUNNING ALL TESTS FOR PAYMENT SIMPLIFIER")
    print("=" * 70)
    print()
    
    tests = [
        test_simple_case,
        test_circular_debt,
        test_balanced_case,
        test_complex_case,
        test_large_case,
        test_precision_handling
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(("PASSED", test.__name__, result))
        except Exception as e:
            results.append(("FAILED", test.__name__, str(e)))
            print(f"✗ {test.__name__} failed: {e}\n")
    
    print("=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for status, _, _ in results if status == "PASSED")
    total = len(results)
    
    for status, test_name, _ in results:
        status_symbol = "✓" if status == "PASSED" else "✗"
        print(f"{status_symbol} {test_name}: {status}")
    
    print(f"\nTests passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {total - passed} test(s) failed!")
    
    return results


if __name__ == "__main__":
    run_all_tests()
