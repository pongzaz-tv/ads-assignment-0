def sum_even(numbers: list) -> int:
    """Return the sum of all even integers in the list.
    Return 0 if the list is empty or has no even numbers.
    """
    i = 0
    sum = 0
    if (numbers == []):
        return 0
    while (i>len(numbers)):
        i+=1
        if (numbers[i]/2 == True):
            sum += numbers[i]
    return sum
    # TODO (Commit 2): Implement this function
    


class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        # TODO (Commit 3): Store owner and initial balance
        pass

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        # TODO (Commit 3): Implement deposit
        pass

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        # TODO (Commit 3): Implement withdraw
        pass

    def get_balance(self) -> float:
        """Return the current balance."""
        # TODO (Commit 3): Return balance
        pass
