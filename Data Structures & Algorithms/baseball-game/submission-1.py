class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        point = 0
        for i in range(len(operations)):
            if operations[i] == "+":
                record.append(record[point - 1] + record[point - 2])
                point += 1
            elif operations[i] =="C":
                record.pop()
                point -= 1
            elif operations[i] == "D":
                record.append(record[point - 1] * 2)
                point += 1
            else:
                record.append(int(operations[i]))
                point += 1
            
        return sum(record)