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

        
        if not self.map[key]:
            return ""
        l = 0
        r = len(self.map[key]) - 1
        timestamp_prev = 0
        best_time = 0
        curr_time = 0
        pairs = self.map[key]
        while l <= r:
            mid = (l + r) // 2
            if curr_time == timestamp:
                return pairs[mid][0]
            elif curr_time > timestamp:
                r = mid - 1
            else:
                l = mid + 1
            if curr_time <= best_time:
                best_time = curr_time
        
        return pairs[best_time][1]
            
       