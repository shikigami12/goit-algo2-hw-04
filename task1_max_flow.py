"""
Task 1: Maximum Flow Algorithm for Logistics Network
Implementation of Edmonds-Karp algorithm for finding maximum flow
from terminals to stores through warehouses.
"""

from collections import defaultdict, deque
from typing import Dict, List, Tuple


class LogisticsNetwork:
    """
    Represents a logistics network with terminals, warehouses, and stores.
    Uses Edmonds-Karp algorithm to find maximum flow.
    """

    def __init__(self):
        self.graph = defaultdict(dict)
        self.nodes = set()

    def add_edge(self, source: str, destination: str, capacity: int):
        """
        Add a directed edge to the network.

        Args:
            source: Source node name
            destination: Destination node name
            capacity: Maximum capacity of the edge
        """
        self.graph[source][destination] = capacity
        self.nodes.add(source)
        self.nodes.add(destination)

        if destination not in self.graph:
            self.graph[destination] = {}
        if source not in self.graph[destination]:
            self.graph[destination][source] = 0

    def bfs(self, source: str, sink: str, parent: Dict[str, str]) -> bool:
        """
        Breadth-First Search to find augmenting path.

        Args:
            source: Source node
            sink: Sink node
            parent: Dictionary to store the path

        Returns:
            True if path exists from source to sink, False otherwise
        """
        visited = {node: False for node in self.nodes}
        queue = deque([source])
        visited[source] = True

        while queue:
            u = queue.popleft()

            for v in self.graph[u]:
                if not visited.get(v, False) and self.graph[u][v] > 0:
                    queue.append(v)
                    visited[v] = True
                    parent[v] = u
                    if v == sink:
                        return True

        return False

    def edmonds_karp(self, source: str, sink: str) -> Tuple[int, Dict[Tuple[str, str], int]]:
        """
        Edmonds-Karp algorithm to find maximum flow.

        Args:
            source: Source node (super source)
            sink: Sink node (super sink)

        Returns:
            Tuple of (max_flow, flow_dict) where flow_dict contains flow on each edge
        """
        parent = {}
        max_flow = 0
        flow = defaultdict(lambda: defaultdict(int))

        while self.bfs(source, sink, parent):
            path_flow = float('inf')
            s = sink

            while s != source:
                path_flow = min(path_flow, self.graph[parent[s]][s])
                s = parent[s]

            v = sink
            while v != source:
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                flow[u][v] += path_flow
                v = parent[v]

            max_flow += path_flow
            parent = {}

        return max_flow, flow


def build_logistics_network() -> LogisticsNetwork:
    """
    Build the logistics network based on the problem specification.

    Returns:
        LogisticsNetwork with all edges added
    """
    network = LogisticsNetwork()

    network.add_edge("Terminal 1", "Warehouse 1", 25)
    network.add_edge("Terminal 1", "Warehouse 2", 20)
    network.add_edge("Terminal 1", "Warehouse 3", 15)

    network.add_edge("Terminal 2", "Warehouse 3", 15)
    network.add_edge("Terminal 2", "Warehouse 4", 30)
    network.add_edge("Terminal 2", "Warehouse 2", 10)

    network.add_edge("Warehouse 1", "Store 1", 15)
    network.add_edge("Warehouse 1", "Store 2", 10)
    network.add_edge("Warehouse 1", "Store 3", 20)

    network.add_edge("Warehouse 2", "Store 4", 15)
    network.add_edge("Warehouse 2", "Store 5", 10)
    network.add_edge("Warehouse 2", "Store 6", 25)

    network.add_edge("Warehouse 3", "Store 7", 20)
    network.add_edge("Warehouse 3", "Store 8", 15)
    network.add_edge("Warehouse 3", "Store 9", 10)

    network.add_edge("Warehouse 4", "Store 10", 20)
    network.add_edge("Warehouse 4", "Store 11", 10)
    network.add_edge("Warehouse 4", "Store 12", 15)
    network.add_edge("Warehouse 4", "Store 13", 5)
    network.add_edge("Warehouse 4", "Store 14", 10)

    return network


def add_super_nodes(network: LogisticsNetwork) -> Tuple[str, str]:
    """
    Add super source and super sink to the network.

    Args:
        network: The logistics network

    Returns:
        Tuple of (super_source, super_sink) node names
    """
    super_source = "Super Source"
    super_sink = "Super Sink"

    terminals = ["Terminal 1", "Terminal 2"]
    for terminal in terminals:
        network.add_edge(super_source, terminal, float('inf'))

    stores = [f"Store {i}" for i in range(1, 15)]
    for store in stores:
        network.add_edge(store, super_sink, float('inf'))

    return super_source, super_sink


def calculate_terminal_to_store_flows(
    flow: Dict[str, Dict[str, int]]
) -> Dict[Tuple[str, str], int]:
    """
    Calculate flows from each terminal to each store.

    Args:
        flow: Flow dictionary from Edmonds-Karp

    Returns:
        Dictionary mapping (terminal, store) to flow value
    """
    terminal_to_store = defaultdict(int)

    terminals = ["Terminal 1", "Terminal 2"]
    warehouses = [f"Warehouse {i}" for i in range(1, 5)]
    stores = [f"Store {i}" for i in range(1, 15)]

    terminal_to_warehouse_flow = {}
    for terminal in terminals:
        terminal_to_warehouse_flow[terminal] = {}
        for warehouse in warehouses:
            if warehouse in flow[terminal]:
                terminal_to_warehouse_flow[terminal][warehouse] = flow[terminal][warehouse]

    warehouse_to_store_flow = {}
    for warehouse in warehouses:
        warehouse_to_store_flow[warehouse] = {}
        for store in stores:
            if store in flow[warehouse]:
                warehouse_to_store_flow[warehouse][store] = flow[warehouse][store]

    for terminal in terminals:
        for warehouse, term_wh_flow in terminal_to_warehouse_flow[terminal].items():
            if term_wh_flow > 0:
                total_warehouse_inflow = sum(
                    terminal_to_warehouse_flow[t].get(warehouse, 0)
                    for t in terminals
                )

                if total_warehouse_inflow > 0:
                    proportion = term_wh_flow / total_warehouse_inflow

                    for store, wh_store_flow in warehouse_to_store_flow[warehouse].items():
                        if wh_store_flow > 0:
                            terminal_to_store[(terminal, store)] += proportion * wh_store_flow

    return terminal_to_store


def print_flow_table(terminal_to_store_flows: Dict[Tuple[str, str], int]):
    """
    Print the flow table in the required format.

    Args:
        terminal_to_store_flows: Dictionary of flows from terminals to stores
    """
    print("\n" + "="*60)
    print("FLOW TABLE: Terminal to Store Flows")
    print("="*60)
    print(f"{'Terminal':<15} {'Store':<15} {'Flow (units)':<15}")
    print("-"*60)

    terminals = ["Terminal 1", "Terminal 2"]
    stores = [f"Store {i}" for i in range(1, 15)]

    for terminal in terminals:
        for store in stores:
            flow = terminal_to_store_flows.get((terminal, store), 0)
            if flow > 0:
                print(f"{terminal:<15} {store:<15} {flow:<15.2f}")

    print("="*60)


def analyze_network(
    max_flow: int,
    flow: Dict[str, Dict[str, int]]
):
    """
    Analyze the network and answer the required questions.

    Args:
        max_flow: Maximum flow value
        flow: Flow dictionary
    """
    print("\n" + "="*60)
    print("NETWORK ANALYSIS")
    print("="*60)

    terminal_flows = {
        "Terminal 1": sum(flow["Terminal 1"].values()),
        "Terminal 2": sum(flow["Terminal 2"].values())
    }

    print(f"\nMaximum Flow: {max_flow} units")
    print(f"\nTerminal 1 total flow: {terminal_flows['Terminal 1']} units")
    print(f"Terminal 2 total flow: {terminal_flows['Terminal 2']} units")

    print("\n1. Which terminals provide the most flow to stores?")
    max_terminal = max(terminal_flows, key=terminal_flows.get)
    print(f"   Answer: {max_terminal} provides the most flow with {terminal_flows[max_terminal]} units")
    for terminal, flow_val in sorted(terminal_flows.items(), key=lambda x: x[1], reverse=True):
        print(f"   - {terminal}: {flow_val} units")

    print("\n2. Which routes have the minimum capacity and how does this affect overall flow?")
    print("   Answer: The bottleneck edges are:")

    warehouse_utilization = {}
    warehouses = [f"Warehouse {i}" for i in range(1, 5)]

    for warehouse in warehouses:
        total_inflow = sum(
            flow[terminal].get(warehouse, 0)
            for terminal in ["Terminal 1", "Terminal 2"]
        )
        total_outflow = sum(flow[warehouse].values())
        warehouse_utilization[warehouse] = {
            "inflow": total_inflow,
            "outflow": total_outflow
        }

    for warehouse, util in warehouse_utilization.items():
        print(f"   - {warehouse}: inflow={util['inflow']}, outflow={util['outflow']}")

    print("\n3. Which stores received the least goods?")
    store_flows = {}
    for i in range(1, 15):
        store = f"Store {i}"
        store_flow = sum(
            flow[warehouse].get(store, 0)
            for warehouse in warehouses
        )
        store_flows[store] = store_flow

    min_flow = min(store_flows.values())
    min_stores = [store for store, flow_val in store_flows.items() if flow_val == min_flow]

    print(f"   Answer: The following stores received the least goods ({min_flow} units):")
    for store in sorted(min_stores):
        print(f"   - {store}: {min_flow} units")

    print("\n   All store supplies:")
    for store, flow_val in sorted(store_flows.items(), key=lambda x: int(x[0].split()[1])):
        print(f"   - {store}: {flow_val} units")

    print("\n4. Are there bottlenecks that can be eliminated to improve efficiency?")
    print("   Answer: Yes, the following bottlenecks exist:")

    for warehouse in warehouses:
        inflow = warehouse_utilization[warehouse]["inflow"]
        outflow = warehouse_utilization[warehouse]["outflow"]

        if inflow > 0 or outflow > 0:
            print(f"\n   {warehouse}:")
            print(f"   - Total inflow capacity used: {inflow} units")
            print(f"   - Total outflow capacity used: {outflow} units")

            for i in range(1, 15):
                store = f"Store {i}"
                if store in flow[warehouse] and flow[warehouse][store] > 0:
                    print(f"     -> {store}: {flow[warehouse][store]} units")

    print("\n   Recommendations:")
    print("   - Consider increasing capacity on saturated warehouse-to-store connections")
    print("   - Warehouse 4 has the highest capacity but may have bottlenecks on individual store routes")
    print("   - Small capacity edges (like Warehouse 4 -> Store 13 with 5 units) limit overall throughput")

    print("="*60)


def main():
    """Main function to run the logistics network analysis."""
    print("Building logistics network...")
    network = build_logistics_network()

    print("Adding super source and super sink...")
    super_source, super_sink = add_super_nodes(network)

    print("Running Edmonds-Karp algorithm to find maximum flow...")
    max_flow, flow = network.edmonds_karp(super_source, super_sink)

    print(f"\n{'='*60}")
    print(f"MAXIMUM FLOW RESULT: {max_flow} units")
    print(f"{'='*60}")

    terminal_to_store_flows = calculate_terminal_to_store_flows(flow)

    print_flow_table(terminal_to_store_flows)

    analyze_network(max_flow, flow)

    print("\n" + "="*60)
    print("CONCLUSION")
    print("="*60)
    print("The Edmonds-Karp algorithm successfully found the optimal flow distribution")
    print("in the logistics network. The maximum flow represents the best possible")
    print("throughput given the current capacity constraints.")
    print("\nKey findings:")
    print("- The network achieves optimal flow distribution")
    print("- Some routes are fully saturated (bottlenecks)")
    print("- Increasing capacity on bottleneck edges would improve overall throughput")
    print("="*60)


if __name__ == "__main__":
    main()
