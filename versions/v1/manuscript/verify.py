from math import comb, isqrt
import networkx as nx


def key(g):
    # Rooted trees modulo the dihedral cycle action, as in He, Theorem 2, p. 6.
    cycle, = nx.cycle_basis(g)
    def branch(i, parent):
        return tuple(sorted(branch(j, i) for j in g[i] if j != parent and j not in cycle))
    word = tuple(branch(i, None) for i in cycle)
    return min(v[j:] + v[:j] for v in (word, word[::-1]) for j in range(len(v)))


def direct(g):
    adj = [sum(1 << j for j in g[i]) for i in range(len(g))]
    count = 0
    for mask in range(1, 1 << len(g)):
        front = mask & -mask
        reached = front
        while front:
            v = front & -front
            front ^= v
            new = adj[v.bit_length()-1] & mask & ~reached
            reached |= new
            front |= new
        count += reached == mask
    return count


def formula(c,d,t):
    k = d+1-t
    return comb(c,2) + c*comb(k,2) + t + (c+comb(k,2)) * 2**t


def difference(c,d,t):
    k = d+1-t
    return 1-c*(k-1) + 2**t*(c+(k-1)*(k-4)//2)


def opt(c,d):
    for t in range(1,d-2):
        delta = difference(c,d,t)
        if delta >= 0:
            return [t] if delta else [t, t+1]
    return [d-2]


def graph(c,d,t):
    g = nx.cycle_graph(d+1-t)
    end = 0
    for _ in range(c-1):
        g.add_edge(end, len(g))
        end = len(g)-1
    for _ in range(t):
        g.add_edge(end, len(g))
    return g


def compare(n):
    seen, best = set(), {}
    for tree in nx.nonisomorphic_trees(n):
        for u,v in list(nx.non_edges(tree)):
            g = tree.copy()
            g.add_edge(u,v)
            code = key(g)
            if code in seen:
                continue
            seen.add(code)
            c = len(list(nx.articulation_points(g)))
            score = direct(g)
            if c not in best or best[c][0] > score:
                best[c] = score, set()
            if best[c][0] == score:
                best[c][1].add(code)
    assert set(best) == set(range(n-2))
    assert best[0] == (n*(n-1)+1,{key(nx.cycle_graph(n))})
    for c in range(1,n-2):
        d = n-c
        ts = opt(c,d)
        winners = {key(graph(c,d,t)) for t in ts}
        assert (formula(c,d,ts[0]),winners) == best[c]
    print(n,len(seen),[best[c][0] for c in sorted(best)])


def check_divisors(limit):
    generated = {}
    for u in range(1, limit.bit_length()):
        b = 1 << u
        A = 1 + b*b*(b-3)//2
        for v in range(1, isqrt(abs(A))+1):
            if A % v:
                continue
            for h in {v, abs(A)//v}:
                c = A//h + (b//2)*(2*b-3+h)
                n = c + b + h + u
                assert c > 0 and c % 2 and 1 <= u <= n-c-3
                assert difference(c, n-c, u) == 0
                if n <= limit:
                    assert (n,c) not in generated
                    generated[n,c] = [u,u+1]
    found = {}
    for n in range(4,limit+1):
        for c in range(1,n-2):
            values = [formula(c,n-c,t) for t in range(1,n-c-1)]
            low = min(values)
            win = [t for t,x in enumerate(values,1) if x == low]
            if len(win) > 1:
                found[n,c] = win
    assert found == generated
    print("All ties (order, cut count, smaller leaf count) through order",limit)
    print(sorted((n,c,w[0]) for (n,c),w in found.items()))


if __name__ == '__main__':
    if not __debug__:
        raise ValueError("Use Python with assertions enabled")
    print("order, isomorphism classes, minimum counts in increasing cut count")
    for n in range(3,13):
        compare(n)
    for c in range(1,101):
        for d in range(3,101):
            vals = [formula(c,d,t) for t in range(1,d-1)]
            low = min(vals)
            assert opt(c,d) == [i+1 for i,v in enumerate(vals) if v == low]
            assert all(b-a == difference(c,d,t)
                       for t,(a,b) in enumerate(zip(vals,vals[1:]),1))
    print("First differences and ties agree for 1 <= c <= 100, 3 <= d <= 100.")
    assert opt(21,7) == [2,3]
    print("For n = 28 and c = 21 the two minimum counts are",
          formula(21,7,2), formula(21,7,3))
    check_divisors(200)
