class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        res = []
        
        for r1 in range(rows):
            for c1 in range(cols):
                # Since we scan top-to-bottom, left-to-right, 
                # the first 1 we hit is guaranteed to be the top-left corner (r1, c1)
                if land[r1][c1] == 1:
                    r2, c2 = r1, c1
                    
                    # Walk right to find the rightmost column
                    while c2 + 1 < cols and land[r1][c2 + 1] == 1:
                        c2 += 1
                        
                    # Walk down to find the bottommost row
                    while r2 + 1 < rows and land[r2 + 1][c1] == 1:
                        r2 += 1
                        
                    # Mark the entire rectangle as visited (0)
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            land[r][c] = 0
                            
                    res.append([r1, c1, r2, c2])
                    
        return res

# class Solution:
#     def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
#         rows, cols = len(land), len(land[0])
#         directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
#         res = []
        
#         def dfs(r, c):
#             nonlocal p1, p2
#             # Mark cell as visited directly on the grid
#             land[r][c] = 0
            
#             p1 = min(p1, (r, c))
#             p2 = max(p2, (r, c))
            
#             for dr, dc in directions:
#                 nr, nc = r + dr, c + dc
#                 if 0 <= nr < rows and 0 <= nc < cols and land[nr][nc] == 1:
#                     dfs(nr, nc)
                    
#         for r in range(rows):
#             for c in range(cols):
#                 if land[r][c] == 1:
#                     p1 = (r, c)
#                     p2 = (r, c)
#                     dfs(r, c)
#                     res.append([p1[0], p1[1], p2[0], p2[1]])
                    
#         return res

# class Solution:
#     def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
#         # First build adj lis only for 1's 

#         rows,cols=len(land), len(land[0])
#         adj=defaultdict(list)

#         directions=[(-1,0),(1,0),(0,-1),(0,1)]

#         for r in range(rows) : 
#             for c in range(cols) : 
#                 if land[r][c]==1 : 
#                     adj[(r,c)] # ensures isolated 1s exist as keys 
#                     for dr,dc in directions : 
#                         nr,nc=r+dr,c+dc

#                         if 0<=nr<rows and 0<=nc<cols and land[nr][nc]==1 : 
#                             adj[(r,c)].append((nr,nc))

#         # DFS 
#         visited=set()

#         ans=[]
#         res=[]
#         def dfs(node) :
            
#             nonlocal visited,p1,p2
#             visited.add(node)
            
#             p1=min(p1,node)
#             p2=max(p2,node)

#             for neighbour in adj[node] : 
#                 if neighbour not in visited :  
#                     dfs(neighbour)
         

            

#         # Run DFS across all components of 1s
        
#         for node in adj:
#             if node not in visited:
#                 p1 = node
#                 p2 = node
#                 dfs(node)

#                 ans = []
#                 ans.extend(p1)
#                 ans.extend(p2)
#                 res.append(ans)
        
#         return res
