from transaction_manager import TransactionManager

def main():
    manager = TransactionManager("transactions.csv", initial_balance=1000)

    manager.generate_transactions(20)

    summary = manager.transaction_summary()

    print("\nTransaction Summary")
    print("-------------------")
    print(f"Total Transactions : {summary['total_transactions']}")
    print(f"Total Credit       : {summary['total_credit']}")
    print(f"Total Debit        : {summary['total_debit']}")
    print(f"Final Balance      : {summary['final_balance']}")

if __name__ == "__main__":
    main()