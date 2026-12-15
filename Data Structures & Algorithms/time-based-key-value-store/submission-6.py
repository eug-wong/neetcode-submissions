# alice: [[1, "happy"], [3, "sad"]]
from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.mapping = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mapping[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        arr = self.mapping[key]
        l, r = 0, len(arr) - 1
        res = -1
        while l <= r:
            mid = (l + r) // 2
            if arr[mid][0] > timestamp:
                r = mid - 1
            elif arr[mid][0] <= timestamp:
                res = mid
                l = mid + 1
        
        return arr[res][1] if res != -1 else ""