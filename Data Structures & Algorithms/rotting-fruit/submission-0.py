class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        queue = deque()
        minute = 0
        fresh = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        directions = [
            [-1,0],
            [1,0],
            [0,-1],
            [0,1]
        ]

        while queue and fresh:
            n = len(queue)
            for _ in range(n):
                r,c = queue.popleft()


                for dr,dc in directions:
                    nr,nc = r+dr,c+dc
                    if nr >= 0 and nr < row and nc>=0 and nc<col and grid[nr][nc] == 1:
                        fresh -= 1
                        grid[nr][nc] = 2
                        queue.append((nr,nc))
            minute += 1


        return minute if fresh ==0 else -1