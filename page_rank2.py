#!/usr/bin/env python3
"""page_rank2 - PageRank algorithm implementation."""
import sys
def pagerank(graph,damping=0.85,iterations=100):
    nodes=set();
    for u in graph:nodes.add(u);nodes.update(graph[u])
    n=len(nodes);rank={v:1/n for v in nodes}
    for _ in range(iterations):
        new_rank={}
        for v in nodes:
            s=sum(rank[u]/len(graph[u]) for u in graph if v in graph[u] and graph[u])
            new_rank[v]=(1-damping)/n+damping*s
        rank=new_rank
    return rank
if __name__=="__main__":
    graph={"A":["B","C"],"B":["C"],"C":["A"],"D":["C"]}
    rank=pagerank(graph)
    for v in sorted(rank,key=rank.get,reverse=True):print(f"  {v}: {rank[v]:.4f}")
