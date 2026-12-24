class Node:
    def __init__(self):
        self.nodes = []
        self.idx = 0
        self.leafSum = [0, 0]
    def push(self, i):
        self.nodes.append(i)
    def selectNode(self):
        if self.nodes:
            val = self.nodes[self.idx]
            self.idx = (self.idx + 1) % len(self.nodes)
            return val
        return False
    def plusLeaf(self):
        self.leafSum[0] += 1
        self.leafSum[1] += 3
        return self.leafSum
    def __repr__(self):
        return str(self.nodes)
def solution(edges, target):
    rlt = []
    nodes = [Node() for _ in range(len(target)+1)]
    edges.sort(key=lambda x : x[1])
    curValues = [0 for _ in range(len(target)+1)]
    target = [0] + target
    for x, y in edges:
        nodes[x].push(y)
    temp = []
    while True:
        w = nodes[1].selectNode()
        while w:
            leaf = w
            w = nodes[w].selectNode()
        curValues[leaf] = nodes[leaf].plusLeaf()
        temp.append(leaf)
        for i in range(len(target)):
            if curValues[i] and curValues[i][0] > target[i]:
                return [-1]
            elif not curValues[i] and target[i]:
                break
            elif curValues[i] and not curValues[i][0] <= target[i] <= curValues[i][1]:
                break
        else:
            for t in temp:
                curValues[t][0] -= 1
                curValues[t][1] -= 3
                for j in range(1, 4):
                    if curValues[t][0] <= target[t]-j <= curValues[t][1]:
                        rlt.append(j)
                        target[t] -= j
                        break
            return rlt
    return 0