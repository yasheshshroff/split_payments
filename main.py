#!/usr/bin/env python3
"""
Main entry point for the Advanced Payment Simplifier
"""

from debt.payment_simplifier import example_usage, interactive_mode
import sys


def main():
    """Main entry point for the payment simplifier."""
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    elif len(sys.argv) > 1 and sys.argv[1] == "--help":
        print("Advanced Payment Simplifier")
        print("=" * 30)
        print("")
        print("Usage:")
        print("  python main.py                 # Run example")
        print("  python main.py --interactive   # Interactive mode")
        print("  python main.py --help          # Show this help")
        print("")
        print("Alternative:")
        print("  python debt/payment_simplifier.py [--interactive]")
    else:
        print("Advanced Payment Simplifier - Running Example")
        print("=" * 50)
        example_usage()
        print("\nUse 'python main.py --interactive' for interactive mode")
        print("Use 'python main.py --help' for more options")


if __name__ == "__main__":
    main()
