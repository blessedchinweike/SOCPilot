import { useEffect } from "react";

interface Props {
    onMessage: (message: any) => void;
}

export default function useWebSocket({
    onMessage,
}: Props) {
    useEffect(() => {
        const socket = new WebSocket(
            "ws://127.0.0.1:8000/ws"
        );

        socket.onopen = () => {
            console.log("🟢 WebSocket Connected");

            socket.send("Hello from React!");
        };

        socket.onmessage = (event) => {
            const data = JSON.parse(event.data);

            console.log("📨", data);

            onMessage(data);
        };

        socket.onclose = () => {
            console.log("🔴 WebSocket Closed");
        };

        socket.onerror = (error) => {
            console.error(error);
        };

        return () => {
            socket.close();
        };
    }, []);
}