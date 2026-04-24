from ..models.grid import Grid
from ..models.frontier import PriorityQueueFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class UniformCostSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using Uniform Cost Search

        Args:
            grid (Grid): Grid of points

        Returns:
            Solution: Solution found
        """
        # Initialize root node
        root = Node("", state=grid.initial, cost=0, parent=None, action=None)

        # Initialize reached with the initial state
        reached = {}
        reached[root.state] = root.cost

        # Initialize frontier with the root node
        frontera = PriorityQueueFrontier()
        frontera.add(root, priority=root.cost)

        # Itero
        while not frontera.is_empty():
            dondemeparo = frontera.pop()
            # dondemeparo toma el nodo de menor costo acumulado
            # el nodo sale de la priority queue cuando lo tomamos

            # si el costo actual es peor que el ya registrado, lo descarto
            if dondemeparo.cost > reached[dondemeparo.state]:
                continue

            for a in grid.actions(dondemeparo.state):
                pegadito = grid.result(dondemeparo.state, a)
                # para todas acciones del nodo actual calculo el estado resultado

                nuevo_costo = dondemeparo.cost + grid.individual_cost(dondemeparo.state, a)
                # acumulo el costo de camino

                # tengo en cuenta el nodo si no fue visitado o es el menos costoso
                if pegadito not in reached or nuevo_costo < reached[pegadito]:
                    elproximo = Node(
                        "",
                        pegadito,
                        cost=nuevo_costo,
                        parent=dondemeparo,
                        action=a
                    )
                    # el proximo es el nodo alcanzado con menor costo

                    reached[pegadito] = nuevo_costo

                    # aplico test obj
                    if grid.objective_test(pegadito):
                        return Solution(elproximo, reached)
                    
                    # agrego a la frontera con prioridad = costo acumulado
                    frontera.add(elproximo, priority=nuevo_costo)

        return NoSolution(reached)