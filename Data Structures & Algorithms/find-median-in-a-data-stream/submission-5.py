class MedianFinder:

    def __init__(self):
        self.median_list = []

    def addNum(self, num: int) -> None:
        # rest of the list is sorted already
        # we can just binary search for the correct index to insert at
        if len(self.median_list) == 0 or num >= self.median_list[-1]:
            self.median_list.append(num)
            return
        if num <= self.median_list[0]:
            self.median_list.insert(0, num)
            return
        

        def binary(start: int, end: int):
            nonlocal num
            index = start + (end - start) // 2

            comp = self.median_list[index]
            if num < comp:
                if end - start == 1:
                    return self.median_list.insert(start, num)
                return binary(start, index)
            if num > comp:
                if end - start == 1:
                    return self.median_list.insert(end, num)
                return binary(index, end)
            self.median_list.insert(index, num)

            
        binary(0, len(self.median_list) - 1)
            

            
        

    def findMedian(self) -> float:
        if len(self.median_list) == 1:
            return float(self.median_list[0])
        elif len(self.median_list) % 2 != 0:
            median_index = (len(self.median_list) // 2)
            return float(self.median_list[median_index])
        else:
            index_one = len(self.median_list) // 2
            index_two = index_one - 1
            return (self.median_list[index_two] + self.median_list[index_one]) / 2
        