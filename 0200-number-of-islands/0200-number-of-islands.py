class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        lacks = []


        count = 0
        rows = len(grid)
        columns = len(grid[0])
        for i in range(rows):
            lacks.append([])
            for j in range(columns):
                lacks[i].append("0")

        count = 0
        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == "1" and lacks[i][j] == "0":
                    count += 1
                    self.dfs(grid, lacks, (i, j), rows, columns)

        return count

    def dfs(self, island, lacks, start, rows, columns):
        stack = [start]
        visited = list()

        movements = [(0, 1), # left
                    (0, -1), # right
                    (-1, 0), # up
                    (1, 0)] # down
        
        while stack:
            node = stack.pop()
            rw, cl = node
            lacks[rw][cl] = "1"
            if node not in visited:
                visited.append(node)

                for mrw, mcl in movements:
                    nrw = mrw + rw
                    ncl = mcl + cl
                    neighbor = (nrw, ncl)

                    if rows > nrw >= 0 and columns > ncl >= 0 and island[nrw][ncl] != "0":
                        lacks[nrw][ncl] = "1"
                        stack.append(neighbor)