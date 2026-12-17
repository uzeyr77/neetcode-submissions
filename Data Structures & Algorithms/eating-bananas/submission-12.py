class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # all the piles need to be done in less than <= h
        # need to find the rate k to eat the bananas in
        # the minimum eating rate is desired

        # binary search is not clear because the piles are not sorted
        # but what am I supposed to do binary search on?
        
        # hint 1: h is always greater than the length of the pile
        # that means that upperbound on the time is h
        # can do binary search on 1 to h!

        # algorithm:
        # assume we are using the range [1...h] as the list to do binary search on
        # while l <= r:
        # pick a number m such that m = l + r // 2
        # loop from 0 to pile.length
        # for each ith pile:
        # time_taken = time_taken + pile[i] // m
        # if pile[i] % m != 0 and pile[i] > m
        # add another m hours! 
        # add another unit of m to the pile time because there are left overs


# bugs in my code:
# 1) left pointer l should start at 1, not 0 because I can end up
# having m = 0 and then dividing by 0
# 2) the upper bound (aka right pointer) is not the hour h but it is the biggest pile, because that rate I eat that pile at dictates the fastest time - so no matter what at my biggest rate it needs to be minimum max(piles)
# e.i [1,2,3,4,77] - if I was to set an upper bound what would the tightest be ? 100 no it would be 77

        l = 1
        r = max(piles)
        m = 0
        best_rate = h
        while l <= r:
            m = (l + r) // 2
            curr_time = 0
            for i in range(len(piles)):
                curr_time = curr_time + (piles[i] // m)
                if piles[i] % m != 0:
                    curr_time = curr_time + 1
            if curr_time <= h: # yes the time was < h but it needs to be min
                best_rate = m
                r = m - 1
            elif curr_time > h: # the time is too much, need to up the rate
                l = m + 1
            

        return best_rate


