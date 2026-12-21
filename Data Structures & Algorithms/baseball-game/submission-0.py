class Solution:
    # O(n) time and O(n) space (record[])
    def calPoints(self, operations: List[str]) -> int:
        record = []

        # Traverse operations[] and update record[]
        for op in operations:
            if op == "+":
                record.append(record[-2] + record[-1])
            elif op == "D":
                record.append(record[-1] * 2)
            elif op == "C":
                record.pop()
            else: # then the operation is a number 
                record.append(int(op))

        # Get the total of all elements in record[] and return
        total = 0
        for num in record:
            total += num
        return total

        # shorter `return sum(record)`