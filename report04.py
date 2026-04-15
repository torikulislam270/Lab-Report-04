import math
import random

def minimax(curDepth, nodeIndex, maxTurn, scores, targetDepth, counter):
    counter["minimax"] += 1

    if curDepth == targetDepth:
        return scores[nodeIndex]

    if maxTurn:
        return max(
            minimax(curDepth + 1, nodeIndex * 2, False, scores, targetDepth, counter),
            minimax(curDepth + 1, nodeIndex * 2 + 1, False, scores, targetDepth, counter)
        )
    else:
        return min(
            minimax(curDepth + 1, nodeIndex * 2, True, scores, targetDepth, counter),
            minimax(curDepth + 1, nodeIndex * 2 + 1, True, scores, targetDepth, counter)
        )


def alphabeta(curDepth, nodeIndex, maxTurn, scores, targetDepth, alpha, beta, counter):
    counter["alpha"] += 1

    if curDepth == targetDepth:
        return scores[nodeIndex]

    if maxTurn:
        value = float("-inf")

        value = max(value, alphabeta(curDepth + 1, nodeIndex * 2, False, scores, targetDepth, alpha, beta, counter))
        alpha = max(alpha, value)

        if beta <= alpha:
            counter["pruned"] += 1
            return value

        value = max(value, alphabeta(curDepth + 1, nodeIndex * 2 + 1, False, scores, targetDepth, alpha, beta, counter))
        return value

    else:
        value = float("inf")

        value = min(value, alphabeta(curDepth + 1, nodeIndex * 2, True, scores, targetDepth, alpha, beta, counter))
        beta = min(beta, value)

        if beta <= alpha:
            counter["pruned"] += 1
            return value

        value = min(value, alphabeta(curDepth + 1, nodeIndex * 2 + 1, True, scores, targetDepth, alpha, beta, counter))
        return value


# ---------------- Driver Code ----------------
n = 8  # fixed leaf nodes (you can change to 16)

scores = [random.randint(1, 25) for _ in range(n)]

treeDepth = int(math.log2(len(scores)))

counter = {
    "minimax": 0,
    "alpha": 0,
    "pruned": 0
}

mm_result = minimax(0, 0, True, scores, treeDepth, counter)
ab_result = alphabeta(0, 0, True, scores, treeDepth, float("-inf"), float("inf"), counter)

total_nodes = counter["minimax"]
alpha_nodes = counter["alpha"]

improvement = ((total_nodes - alpha_nodes) / total_nodes) * 100

print("Generated Leaf Nodes:", scores)

print("\nMinimax:")
print("Nodes Evaluated:", counter["minimax"])
print("Optimal Value:", mm_result)

print("\nAlpha-Beta Pruning:")
print("Nodes Evaluated:", counter["alpha"])
print("Nodes Pruned:", counter["pruned"])

print("Optimal Value:", ab_result)

print("\nEfficiency Improvement:", round(improvement, 2), "%")