#!/usr/bin/env python3
"""A* pathfinding — grid and weighted graph search."""
import heapq,math
def astar_grid(grid,start,goal):
    rows,cols=len(grid),len(grid[0])
    def h(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])
    open_set=[(h(start,goal),0,start)];came_from={};g_score={start:0}
    while open_set:
        _,g,current=heapq.heappop(open_set)
        if current==goal:
            path=[];n=goal
            while n in came_from:path.append(n);n=came_from[n]
            path.append(start);return path[::-1]
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr,nc=current[0]+dr,current[1]+dc
            if 0<=nr<rows and 0<=nc<cols and grid[nr][nc]==0:
                ng=g+1
                if (nr,nc) not in g_score or ng<g_score[(nr,nc)]:
                    g_score[(nr,nc)]=ng;came_from[(nr,nc)]=current
                    heapq.heappush(open_set,(ng+h((nr,nc),goal),ng,(nr,nc)))
    return None
def main():
    grid=[[0,0,0,0],[0,1,1,0],[0,0,0,0],[0,1,0,0]]
    path=astar_grid(grid,(0,0),(3,3))
    print(f"Path: {path}")
if __name__=="__main__":main()
