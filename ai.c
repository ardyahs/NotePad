#include <stdio.h>
#include <stdlib.h>

#define MAX 100

int adj[MAX][MAX];     // adjacency matrix
int visited[MAX];      // penanda node sudah dikunjungi
int queue[MAX];        // queue untuk BFS
int front = -1, rear = -1;

// fungsi enqueue
void enqueue(int v) {
    if (rear == MAX - 1) return;
    if (front == -1) front = 0;
    queue[++rear] = v;
}

// fungsi dequeue
int dequeue() {
    if (front == -1 || front > rear) return -1;
    return queue[front++];
}

// cek apakah queue kosong
int isEmpty() {
    return (front == -1 || front > rear);
}

// algoritma BFS
void bfs(int startNode, int n) {
    for (int i = 1; i <= n; i++) visited[i] = 0;

    front = rear = -1;
    enqueue(startNode);
    visited[startNode] = 1;

    printf("Hasil BFS mulai dari node %d: ", startNode);

    while (!isEmpty()) {
        int current = dequeue();
        printf("%d ", current);

        for (int i = 1; i <= n; i++) {
            if (adj[current][i] == 1 && !visited[i]) {
                enqueue(i);
                visited[i] = 1;
            }
        }
    }
    printf("\n");
}

int main() {
    int n, e;
    printf("Masukkan jumlah node: ");
    scanf("%d", &n);

    printf("Masukkan jumlah edge: ");
    scanf("%d", &e);

    // inisialisasi adjacency matrix
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            adj[i][j] = 0;
        }
    }

    printf("Masukkan edge (format: u v)\n");
    for (int i = 0; i < e; i++) {
        int u, v;
        scanf("%d %d", &u, &v);
        adj[u][v] = 1;
        adj[v][u] = 1; // graph tidak berarah
    }

    // soal nomor 3: BFS mulai dari node 1
    bfs(1, n);

    return 0;
}
