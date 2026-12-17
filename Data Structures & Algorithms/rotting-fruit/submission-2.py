class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        minutes = 0
        queue = deque()
        marked = set()

        total_oranges = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r, c))
                    marked.add((r,c))
                if grid[r][c] != 0:
                    total_oranges += 1

        
        while queue:

            if total_oranges == len(marked):
                return minutes
            minutes += 1
            for i in range(len(queue)):
                r, c = queue.popleft()

                neighbors = [[-1,0],[1,0],[0,-1],[0,1]]
                for dr, dc in neighbors:
                    cur_r = dr + r
                    cur_c = dc + c

                    if(cur_r not in range(ROWS) or cur_c not in range(COLS) or (cur_r, cur_c) in marked or grid[cur_r][cur_c]==0):
                        continue

                    grid[cur_r][cur_c] = 2
                    queue.append((cur_r, cur_c))
                    marked.add((cur_r, cur_c))


        if len(marked) == total_oranges:
            return minutes
            
        return -1