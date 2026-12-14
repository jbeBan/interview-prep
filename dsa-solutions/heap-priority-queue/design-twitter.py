import heapq
from collections import defaultdict


class Twitter:
    def __init__(self):
        self.time: int = 0
        self.tweets: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)
        self.follows: defaultdict[int, set[int]] = defaultdict(set)

    # Space Complexity:
    #   time: O(1)
    #   tweets: O(u + t) [u: users count, t: tweets count]
    #   follows: O(u + e) [u: users count, e: followee edges count]

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time -= 1
    
    # Time Complexity: O(1)
    # Space Complexity: O(1)

    def getNewsFeed(self, userId: int) -> list[int]:
        r, h = [], []
        for followeeId in self.follows[userId] | {userId}:
            if followeeId in self.tweets:
                i = len(self.tweets[followeeId]) - 1
                t, tweetId = self.tweets[followeeId][i]
                h.append((t, tweetId, followeeId, i - 1))
        heapq.heapify(h)
        while h and len(r) < 10:
            t, tweetId, followeeId, i = heapq.heappop(h)
            r.append(tweetId)
            if i >= 0:
                t, tweetId = self.tweets[followeeId][i]
                heapq.heappush(h, (t, tweetId, followeeId, i - 1))
        return r

    # Time Complexity: O(f) [f: followees count]
    # Space Complexity: O(f) [f: followees count]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    # Time Complexity: O(1)
    # Space Complexity: O(1)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)

    # Time Complexity: O(1)
    # Space Complexity: O(1)
