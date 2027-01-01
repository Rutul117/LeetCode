class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        # The center node must be either edges[0][0] or edges[0][1]
        # We can check the next edge to determine the correct node
        if edges[1][0] == edges[0][0] or edges[1][0] == edges[0][1]:
            return edges[1][0]
        else:
            return edges[1][1]
