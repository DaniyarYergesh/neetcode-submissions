class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        rows, cols = len(image), len(image[0])
        orig_color = image[sr][sc]
        if orig_color == color:
            return image

        def dfs(r, c):
            if 0 <= r < rows and 0 <= c < cols and image[r][c] == orig_color:
                image[r][c] = color
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    dfs(r + dr, c + dc)
        dfs(sr, sc)


        return image
        