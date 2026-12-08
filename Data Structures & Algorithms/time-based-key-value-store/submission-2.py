class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        entry = (timestamp,value)
        self.map[key] = list()
        self.map[key].append(entry)
        # alice: [ {1: happy}}, {3: sad} } ]

    def get(self, key: str, timestamp: int) -> str:
        # return the value of timestamp that is <= timestamp
        # look at every timestamp and remember best one 
        # equality is not enough
        res = ""
        values = self.map[key]

        l = 0
        r = len(values) - 1
        best_time = 0
        while l <= r:
            m = (l + r) // 2
            if values[m][0] <= timestamp:
                resu = values[m][1]
                l = m + 1
            else:
                r = m - 1
                best_time = max(best_time, values[m][0])
        
        return resu
            
       