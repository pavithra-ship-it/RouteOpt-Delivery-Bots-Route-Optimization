import random
import math
import copy

# Simple GA for TSP-like routing using predicted times as edge weights

def fitness(route, time_matrix):
    total = 0
    for i in range(len(route)-1):
        total += time_matrix[route[i]][route[i+1]]
    # return to depot
    total += time_matrix[route[-1]][route[0]]
    return total


def initial_population(n_pop, n_nodes):
    pop = []
    base = list(range(n_nodes))
    for _ in range(n_pop):
        r = base[:]
        random.shuffle(r)
        pop.append(r)
    return pop


def crossover(a, b):
    n = len(a)
    start, end = sorted(random.sample(range(n), 2))
    child = [-1]*n
    child[start:end+1] = a[start:end+1]
    p = 0
    for i in range(n):
        if child[i] == -1:
            while b[p] in child:
                p+=1
            child[i] = b[p]
    return child


def mutate(route, prob=0.02):
    for i in range(len(route)):
        if random.random() < prob:
            j = random.randrange(len(route))
            route[i], route[j] = route[j], route[i]
    return route


def run_ga(time_matrix, n_pop=100, generations=300):
    n_nodes = len(time_matrix)
    pop = initial_population(n_pop, n_nodes)
    best = None
    for g in range(generations):
        scored = [(fitness(ind, time_matrix), ind) for ind in pop]
        scored.sort(key=lambda x: x[0])
        if best is None or scored[0][0] < best[0]:
            best = scored[0]
        # selection: top 20%
        selected = [ind for _, ind in scored[: max(2, n_pop//5)]]
        # reproduce
        children = selected[:]
        while len(children) < n_pop:
            a, b = random.sample(selected, 2)
            child = crossover(a, b)
            child = mutate(child)
            children.append(child)
        pop = children
    return best