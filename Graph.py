import java.util.*;

public class Graph {
    private int V;
    private List<List<Integer>> adj;

    public Graph(int V) {
        this.V = V;
        adj = new ArrayList<>();

        for (int i = 0; i < V; i++) {
            adj.add(new ArrayList<>());
        }
    }

    public void addEdge(int u, int v) {
        adj.get(u).add(v);
        adj.get(v).add(u);
    }

    public List<Integer> neighbors(int u) {
        return adj.get(u);
    }

    public void printGraph() {
        System.out.println("Adjacency List:");

        for (int i = 0; i < V; i++) {
            System.out.println(i + " -> " + adj.get(i));
        }
    }

    // Recursive DFS
    public void dfsFrom(int start) {
        boolean[] visited = new boolean[V];

        System.out.print("Recursive DFS: ");
        dfsHelper(start, visited);
        System.out.println();
    }

    private void dfsHelper(int u, boolean[] visited) {
        visited[u] = true;
        System.out.print(u + " ");

        for (int v : neighbors(u)) {
            if (!visited[v]) {
                dfsHelper(v, visited);
            }
        }
    }

    // Iterative DFS
    public void iterativeDFS(int start) {
        boolean[] visited = new boolean[V];
        Stack<Integer> stack = new Stack<>();

        stack.push(start);

        System.out.print("Iterative DFS: ");

        while (!stack.isEmpty()) {
            int u = stack.pop();

            if (visited[u]) {
                continue;
            }

            visited[u] = true;
            System.out.print(u + " ");

            List<Integer> list = neighbors(u);

            for (int i = list.size() - 1; i >= 0; i--) {
                int v = list.get(i);

                if (!visited[v]) {
                    stack.push(v);
                }
            }
        }

        System.out.println();
    }

    // BFS
    public void bfs(int start) {
        boolean[] visited = new boolean[V];
        int[] distance = new int[V];
        int[] parent = new int[V];

        Arrays.fill(distance, -1);
        Arrays.fill(parent, -1);

        Queue<Integer> queue = new LinkedList<>();

        visited[start] = true;
        distance[start] = 0;
        queue.add(start);

        System.out.print("BFS: ");

        while (!queue.isEmpty()) {
            int u = queue.remove();
            System.out.print(u + " ");

            for (int v : neighbors(u)) {
                if (!visited[v]) {
                    visited[v] = true;
                    distance[v] = distance[u] + 1;
                    parent[v] = u;
                    queue.add(v);
                }
            }
        }

        System.out.println();
        System.out.println("Distances: " + Arrays.toString(distance));
        System.out.println("Parents: " + Arrays.toString(parent));
    }

    public static void main(String[] args) {
        Graph g = new Graph(6);

        g.addEdge(0, 1);
        g.addEdge(0, 2);
        g.addEdge(1, 3);
        g.addEdge(1, 4);
        g.addEdge(2, 4);
        g.addEdge(3, 5);
        g.addEdge(4, 5);

        g.printGraph();

        System.out.println();
        g.dfsFrom(0);
        g.iterativeDFS(0);
        g.bfs(0);
    }
}
