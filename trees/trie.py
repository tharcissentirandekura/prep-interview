class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False
    # def __str__(self):
    #     return f"{self.children}"
    
class Trie:
    def __init__(self):
        self.root = TrieNode()
    # def __str__(self):
    #     return f'{self.root.children}'
    def insert(self,word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.word = True
    
    def search(self,word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return curr.word #whether we reached end or not
    
    def searchWild(self,word):
        # if word if not .: normal searcg
        # if . recursive search: dfs
        def dfs(j,root:TrieNode,path):
            curr = root
            if j == len(word):
                if curr.word:
                    return [path]
                return []
            c = word[j]
            res = []
            if c == ".":
                for char,child in curr.children.items():
                    # recurse on this 
                    res.extend(dfs(j + 1,child,path+char))
            else:
                # normal search
                if c not in curr.children:
                    return []
                res.extend(dfs(j + 1,curr.children[c],path+c))
            return res
        # search
        return dfs(0,self.root, "")

    def startsWith(self,prefix):
        # to check if the trie has a word starts with prefix
        
        def dfs(node:TrieNode,path,result):
            if node.word:
                result.append(path)
            for char,child in node.children.items():
                dfs(child,path+char,result)
        # go to the start
        curr = self.root
        for p in prefix:
            if p not in curr.children:
                return []
            curr = curr.children[p]
        
        # search all words starting with prefix
        res = []
        dfs(curr,prefix,res)
        return res

words = ['bay',"day",'may','say','bayesian','bond']
trie = Trie()

for word in words:
    trie.insert(word)

# print(trie.startsWith(''))
print(trie.searchWild('.a.'))