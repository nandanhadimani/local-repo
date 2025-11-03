def spirit_festival(matrix, n, site_guardians, m):
    from collections import defaultdict

    tree = defaultdict(list)
    for u, v in matrix:
        tree[u].append(v)
        tree[v].append(u)

    visited = [False] * n
    inorder_sequence = []

    def dfs(node):
        visited[node] = True
        children = sorted(tree[node])
        if len(children) >= 1:
            left = [c for c in children if not visited[c]]
            if len(left) > 0:
                dfs(left[0])
        inorder_sequence.append(node)
        children = sorted(tree[node])
        if len(children) >= 2:
            right = [c for c in children if not visited[c]]
            if len(right) > 0:
                dfs(right[0])

    dfs(0)

    chosen_site = inorder_sequence[m - 1]
    return site_guardians[chosen_site]
