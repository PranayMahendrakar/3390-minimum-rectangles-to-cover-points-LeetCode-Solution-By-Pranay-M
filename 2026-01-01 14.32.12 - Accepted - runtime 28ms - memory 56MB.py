class Solution:
    def minRectanglesToCoverPoints(self, points: List[List[int]], w: int) -> int:
        # Sort points by x-coordinate
        x_coords = sorted(set(p[0] for p in points))
        
        count = 0
        i = 0
        n = len(x_coords)
        
        while i < n:
            # Start a new rectangle at x_coords[i]
            start = x_coords[i]
            count += 1
            # Include all points with x <= start + w
            while i < n and x_coords[i] <= start + w:
                i += 1
        
        return count