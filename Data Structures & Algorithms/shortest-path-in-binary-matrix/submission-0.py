class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        if grid[0][0] == 1 or grid[-1][-1] == 1:
            return -1 
        
        queue = deque()
        visit = set()
        queue.append((0,0))
        visit.add((0,0))

        length = 1
        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return length
                
                directions = [[1,0], [-1,0], [0, 1], [0, -1],[1,1],[-1,-1],[1, -1], [-1, 1]]

                for dr, dc in directions:
                    current_row = dr + r
                    current_col = dc + c

                    if(current_row not in range(0, ROWS) or current_col not in range(0, COLS) or (current_row, current_col) in visit or grid[current_row][current_col] == 1):
                        continue
                    queue.append((current_row, current_col))
                    visit.add((current_row, current_col))
            length += 1

        return -1







