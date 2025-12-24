import random
import logging
from datetime import datetime

logging.basicConfig(
    filename="logs.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        logging.info(f'File Opened: {self.filename}')
        return self.file
    
    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()
            logging.info(f"File closed: {self.filename}")

class TransactionManager:
    def __init__(self, filename, initial_balance=1000):
        self.filename = filename
        self.balance = initial_balance

    def generate_transactions(self, count=10):
        with FileManager(self.filename, "a") as file:
            for _ in range(count):
                txn_id = f"TXN{datetime.now().strftime('%H%M%S%f')}"
                txn_type = random.choice(["CREDIT", "DEBIT"])

                if txn_type == "CREDIT":
                    amount = random.randint(100, 500)
                    self.balance += amount

                else:  # DEBIT
                    if self.balance == 0:
                        continue
                    amount = random.randint(1, self.balance)
                    self.balance -= amount

                record = f"{txn_id},{txn_type},{amount},{self.balance}\n"
                file.write(record)

    def read_transactions(self):
        with FileManager(self.filename, "r") as file:
            for line in file:
                try:
                    parts = line.strip().split(",")

                    if len(parts) != 4:
                        raise ValueError("Invalid transaction format")

                    txn_id, txn_type, amount, balance = parts

                    yield {
                        "transaction_id": txn_id,
                        "type": txn_type,
                        "amount": int(amount),
                        "balance": int(balance)
                    }

                except Exception as e:
                    logging.error(
                        f"Invalid record skipped: {line.strip()} | Error: {e}"
                    )

    def transaction_summary(self):
        total_transactions = 0
        total_credit = 0
        total_debit = 0
        final_balance = 0

        for txn in self.read_transactions():
            total_transactions += 1
            final_balance = txn["balance"]

            if txn["type"] == "CREDIT":
                total_credit += txn["amount"]
            elif txn["type"] == "DEBIT":
                total_debit += txn["amount"]

        return {
            "total_transactions": total_transactions,
            "total_credit": total_credit,
            "total_debit": total_debit,
            "final_balance": final_balance
        }