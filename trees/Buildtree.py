def tree(TreeNode):
    r"""

 
            1
        /    \
        2       3
    /   \     /  \
    3     4   4    5
    /           \
    5              5
                    \
                    6

    """
    head1 = TreeNode(1,
                     TreeNode(2,
                              TreeNode(3,
                                       TreeNode(5)),
                              TreeNode(4)),
                     TreeNode(3,
                              TreeNode(4,
                                       None,
                                       TreeNode(5,
                                                None,
                                                TreeNode(6))),
                              TreeNode(5)))


    head2 = TreeNode(1,
                     TreeNode(2),
                     TreeNode(3))
        
    return head1



