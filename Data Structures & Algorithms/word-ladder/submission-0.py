from collections import defaultdict
from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        adj_list = defaultdict(list)
        visited = set()
        for i, word in enumerate(wordList):
            for j in range(i+1,len(wordList)):
                diff = 0
                second = wordList[j]
                for c in range(len(word)):
                    if word[c] != second[c]:
                        diff+=1
                if diff == 1:
                    adj_list[word].append(second)
                    adj_list[second].append(word)

        for word in wordList:
            diff = 0
            for i in range(len(word)):
                if word[i] != beginWord[i]:
                    diff+=1
                
            if diff == 1:
                adj_list[beginWord].append(word)
                
        q = deque()
        q.append(beginWord)
        visited.add(beginWord)
        counter = 1
        
        word = beginWord
        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return counter
                
                for words in adj_list[word]:
                    if words not in visited:
                        visited.add(words)
                        q.append(words) 
            counter+=1
        
        return 0


