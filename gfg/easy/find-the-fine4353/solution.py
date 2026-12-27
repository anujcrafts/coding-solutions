class Solution:
    def totalFine(self, date, car, fine):
        total = 0
        # On an even date, target odd cars (rem == 1)
        # On an odd date, target even cars (rem == 0)
        target_parity = 1 if date % 2 == 0 else 0

        for c, f in zip(car, fine):
            if c % 2 == target_parity:
                total += f

        return total