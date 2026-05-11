
from collections import deque
from typing import List
from pprint import pprint

from Buildtree import tree
class TreeNode:
    def __init__(self,val,left=None,right=None):
        self.val = val
        self.right = right
        self.left = left
    def __str__(self):
        return f"{self.val}"
class Solution:
    def __init__(self):
        pass


    def printTree(self,node, prefix="", is_left=True):
        if node.right:
            self.printTree(node.right, prefix + ("│   " if is_left else "    "), False)
        print(prefix + ("└── " if is_left else "┌── ") + str(node.val))
        if node.left:
            self.printTree(node.left, prefix + ("    " if is_left else "│   "), True)
    def diameterPath(self,root):
        self.diameter = 0
        # diameter is the longest path between any 2 nodes
        def dfs(node:TreeNode):
            if not node:
                return 0
            
            leftHeight = dfs(node.left) #OPT(left)
            rightHeight = dfs(node.right) #OPT(right)

            # OPT(node) = 1 + max(OPT(left),OPT(right))
            # returning the height (in nodes) from this node down.
            # when we 
            node_diameter = 1 + max(leftHeight,rightHeight)
            # longest path through this node (in terms of edges)
            curr_diameter = leftHeight + rightHeight
            self.diameter = max(self.diameter,curr_diameter)
            # propagates the height up to the parent.
            return node_diameter
        dfs(root)
        return self.diameter
    def depth(self,root:TreeNode):
        # we path parent info to children
        # so preorder
        if not root:
            return 0
        # OPT(node,curr) = max of OPT(left,curr+1) and OPT(right, curr+1)
        left = self.depth(root.left)
        right = self.depth(root.right)
        # return the maximum 
        return 1 + max(left,right)

    def height(self,root):
        if not root:
            return 0
        left = self.height(root.left)
        right = self.height(root.right)
        return 1 + max(left,right)
    
    def countNodesValues(self,root:TreeNode):
        # post order
        # Time of O(V + E) if balanced
        if not root:
            return 0
        return self.countNodesValues(root.left) + self.countNodesValues(root.right) + root.val
    def countNodes(self,root:TreeNode):
        if not root:
            return 0
        # count left
        left = self.countNodes(root.left)
        # count nodes in the right
        right = self.countNodes(root.right)
        return 1 + (left + right)
    
    def countLeaves(self,root:TreeNode):
        if not root:
            return 0
        # use post order
        if not root.left and not root.right:
            return 1
        left = self.countLeaves(root.left)
        right = self.countLeaves(root.right)
        return left + right

    def countInternals(self,root:TreeNode):
        # if no root or it is a leaf, no internal count
        if not root or (not root.left and not root.right):
            return 0
        left = self.countInternals(root.left)
        right = self.countInternals(root.right)

        return 1 + right + left 
    
    def treeWidth(self,root:TreeNode):
        # width is max number of nodes on any level
        # so bfs is better
        if not root:
            return 0
        queue = deque([root])
        # visited = set([root])
        maxW = float('-inf')
        while queue:
            level_size = len(queue)
            for _ in range(level_size):
                node = queue.popleft()
                # enqueue neighbors
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            maxW = max(maxW,level_size)

        return maxW


    # paths operations

    def maxPathSum(self,root:TreeNode):
        self.maxSum = float('-inf')

        def dfs(node):
            if not node:
                return 0
            
            leftSum = max(0,dfs(node.left)) #OPT(left)
            rightSum = max(0,dfs(node.right)) #OPT(right)

            # OPT(node)
            nodeSum = node.val + max(leftSum,rightSum)
            # local 
            localMax = node.val + leftSum + rightSum

            self.maxSum = max(self.maxSum,localMax)
            return nodeSum
        
        dfs(root)
        return self.maxSum
    # List of all paths from root to leaf
    def allPathFromRoot(self,root:TreeNode):
        # use a helper method
        # up-bottom: pre order
        # we pass parent into fo child
        paths = []
        def getPath(root:TreeNode,localPath):
            if not root:
                return []
            
            # get parent value: pass it to left
            # add parent to path
            localPath.append(root.val)
            # if this not is leaf
            if not root.left and not root.right:
                # here we need to append a copy instead of a reference
                # paths.append(localPath) : this is a reference apprnding
                # we append a copy so that when we backtrack, we only remove from the current list not all lists
                paths.append(localPath.copy()) 
            # first traverse leff
            # pass parent to child
            getPath(root.left,localPath)
            getPath(root.right,localPath)
            # back track by removing last value
            localPath.pop()
            return localPath
        getPath(root,[])

        return paths
          
    # Path sum to target
    # this path start from the root
    # Whether any path sums to a given value
    # we can use preorder: top-bottom recursion
    # which is passing parent info to child
    # in the worse case, we check all paths
    def pathSum(self,root:TreeNode,target:int):

        def checkPath(root:TreeNode,path:list):
            if not root:
                return None
            # get the path
            path.append(root.val)
            # if leaf
            if not root.left and not root.right:
                if sum(path) == target:
                    return path
                path.pop()
                return None
            # check left
            left = checkPath(root.left,path)
            if left:
                return left
            right = checkPath(root.right,path)
            if right:
                return right
            path.pop()
        return checkPath(root,[])


        
    def LongestConsecutivePath(self,root:TreeNode):
        # Find the length of the longest path in a tree 
        # where each nide in the path has a value that is 
        # exactly one greater or less than parent
        # path must be downward: root to leaf path and can start anyway and end anyway
        self.paths = []
        def LSP(root:TreeNode,path:List):
            if not root:
                return 0
            # take parent
            path.append(root.val)
            
            # if node has no children save the path
            if not root.right and not root.left:
                self.paths.append(path.copy())
                return 
            # check if the sequence is broken
            # if root.val + 1 == root.child: we extend the path
            # else: we start a new path from the root.child and save the path
            extended = False
            # check left
            # if we have tge left node and left child is 1 higher the parent
            if root.left and root.val + 1 == root.left.val:
                LSP(root.left,path.copy()) # extend the left path
                extended = True
            # else:
            #     # we save the path
            #     self.paths.append(path.copy())
            # check right
            if root.right and root.val + 1 == root.right.val:
                # extend
                # path.append(right)
                LSP(root.right,path.copy()) #extend teh right path
                extended = True
            if not extended: #if we can't extend, we take the path so fat
                self.paths.append(path.copy())
        LSP(root,[])
        return self.paths
    def allPathSum(self,root:TreeNode):
        """sumary_line
        Sum of all path values:
            Sum over all root-to-leaf numbers (e.g., 123 + 145 from digits)
            This wants us to take all paths digits and use that for each path ans sum the nmbers togeter
            eg: 1 -> 3 -> 4 is 134 as a number and we do that for each path 
            at the end we return the sum
        """

        # base case: if no root
        # we need to use top down, as we want to pass parent info to child
        # so preorder
        def getPathValues(root:TreeNode,curr_sum):
            if not root:
                return 0
            
            # take the parent
            
            curr_sum = (curr_sum * 10 )+ root.val
            # check leaf
            if not root.left and not root.right:
                return curr_sum #we reached the path end
            leftValue = getPathValues(root.left,curr_sum)
            rightValue = getPathValues(root.right,curr_sum)

            print(leftValue,":",rightValue)

            # sum path together now
            return leftValue + rightValue
        return getPathValues(root,0)

    def subtreeSum(self,root:TreeNode):
        # Subtree Sum
        # For each node, compute the sum of all values in its subtree (including the node itself).
        # Then, compute the total of all these subtree sums across the entire tree.
        # Returns a single number: the sum of all subtree sums.

        """sumary_line
             1
            / \
           2   3

        For example here: sum(2) = 2, sum(3) = 3, sum(1) = sum(1) + sum(2) + sum(1) = 2 + 3 + 6 = 11
        """

        # use bottom up: children info passed to parent
        total = 0
        def getSum(node:TreeNode):
            nonlocal total
            if not node:
                return 0
            left = getSum(node.left)
            right = getSum(node.right)
            # each node returns its own subtree sum
            sub_tree_sum = left + right + node.val
            # total we add them together
            total += sub_tree_sum

            return  sub_tree_sum
        getSum(root)
        return total
    def SubtreeSumList(self,root:TreeNode):
        # List of Subtree Sums
        # For each node, compute the sum of all values in its subtree (including the node itself).
        # Collect these sums into a list.
        # Returns a list of subtree sums (one per node).
        res = []
        def getsubTreeSum(node:TreeNode):
            if not node:
                return 0
            left = getsubTreeSum(node.left)
            right = getsubTreeSum(node.right)
            sub_tree_sum = left + right + node.val
            res.append(sub_tree_sum)
            return sub_tree_sum
        getsubTreeSum(root)
        return res
        
    # 
    def isBalanced(self,root:TreeNode):
        # if the height difference between any two nodes is 1, then good
        # if not root:
        #     return True
        # left = self.isBalanced(root.left)
        # right = self.isBalanced(root.right)
        def getHeight(node:TreeNode):
            if not node:
                return 0
            left = getHeight(node.left)
            if left == -1:
                return - 1
            right = getHeight(node.right)
            if right == -1:
                return -1
            if abs(left - right) > 1:
                return -1 #current node 

            return 1 + max(left,right)
        
        return getHeight(root) != 1

    def lowestCommonAncestor(self,root:TreeNode,p:TreeNode,q:TreeNode):
        # Closest shared ancestor of two nodes
        """sumary_line
        Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.
        According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both p and q as descendants (where we allow a node to be a descendant of itself).”
        """

        # check if the root exist or if one of the p and q is root
        if not root or p == root or q == root:
            return root
        # left common ancestor
        left = self.lowestCommonAncestor(root.left,p,q)
        # right common ancestor
        right = self.lowestCommonAncestor(root.right,p,q)

        # if left and right exist, we return the root as their common
        if left and right:
            return root
        # we return the left since one of them exist
        return left if left else right

    # Distance between two nodes
    # Depth(A) + Depth(B) − 2×Depth(LCA)
    def distance(self,root:TreeNode,a:TreeNode,b:TreeNode):
        # get A depth
        depth_a = self.depth(a)
        depth_b = self.depth(b)
        # calculate the lca
        lca = self.lowestCommonAncestor(root,a,b)
        depth_lca = self.depth(lca)

        return depth_a + depth_b - 2*depth_lca

    def invertTree(self,root:TreeNode):
        if not root:
            return None
        # swap children
        root.left,root.right = root.right,root.left
        # recurse top
        self.invertTree(root.right)
        self.invertTree(root.left)
        return root



            

nodes = [-15,10,20,9,8,15,5,-5]


head = tree(TreeNode)

sol = Solution()

# print(f"The tree max path sum: {sol.maxPathSum(head)}")
# print(f"The tree's height: {sol.height(head)}")
# print(f"The tree's depth: {sol.depth(head)}")
# print(f"Tree has {sol.countNodes(head)} nodes")
# print(f"Tree has {sol.countNodesValues(head)} nodes value sum")
# print(f"Tree has {sol.countInternals(head)} internal nodes")
# print(f"Tree is of width {sol.treeWidth(head)} ")
# print(f"Tree paths {sol.allPathFromRoot(head)} ")
# print(f"Tree has {sol.countLeaves(head)} leaves")
# print(f"path summ to -1 is {sol.pathSum(head,3)} ")

# print(f"Consecutive: {sol.LongestConsecutivePath(head)} ")
# print(f"path values sum: {sol.allPathSum(head)} ")
# print(f"all Subtrees sum: {sol.subtreeSum(head)}")
# print(f"all Subtrees sum list: {sol.SubtreeSumList(head)} with total subtree sum: {sum(sol.SubtreeSumList(head))}")
# print(f"Is balanced: {sol.isBalanced(head)}")
print(f"Orinal: {sol.printTree(head)}")
# inverted = sol.invertTree(head)
# print(f"Inverted tree: {sol.printTree(inverted)}")
# flat = sol.flattenToLinkedlist(head)

# print(f"Flatten:{sol.printTree(flat)}")
