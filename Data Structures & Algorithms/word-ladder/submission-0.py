from collections import defaultdict, deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        patterns = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                key = word[:i] + "*" + word[i+1:]
                patterns[key].append(word)
        
        queue = deque([(beginWord, 1)])  # (word, words in path so far)    
        visited = {beginWord}

        while queue:
            word, count = queue.popleft() # oldest first
            if word == endWord:
                return count

            for i in range(len(word)):
                key = word[:i] + "*" + word[i+1:] 
                for nei in patterns[key]:
                    if nei not in visited:
                        visited.add(nei)
                        queue.append((nei, count+1))
        return 0
