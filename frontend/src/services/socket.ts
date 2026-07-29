class SocketService {
    private socket: WebSocket | null = null;

    connect() {
        if (
            this.socket &&
            this.socket.readyState !== WebSocket.CLOSED
        ) {
            return;
        }

        this.socket = new WebSocket("ws://127.0.0.1:8000/ws");
    }

    disconnect() {
        if (this.socket) {
            this.socket.close();
            this.socket = null;
        }
    }

    onMessage(handler: (event: MessageEvent) => void) {
        if (!this.socket) return;

        this.socket.removeEventListener("message", handler);
        this.socket.addEventListener("message", handler);
    }

    offMessage(handler: (event: MessageEvent) => void) {
        if (!this.socket) return;

        this.socket.removeEventListener("message", handler);
    }

    send(data: unknown) {
        if (
            this.socket &&
            this.socket.readyState === WebSocket.OPEN
        ) {
            this.socket.send(JSON.stringify(data));
        }
    }
}

const socket = new SocketService();

export default socket;