import { useEffect, useState } from "react";

import api from "../services/api";

interface Props {
    incidentId: number;
}

interface Note {
    id: number;
    author: string;
    note: string;
    created_at: string;
}

function NotesCard({ incidentId }: Props) {
    const [notes, setNotes] = useState<Note[]>([]);
    const [newNote, setNewNote] = useState("");
    const [loading, setLoading] = useState(false);

    const loadNotes = async () => {
        try {
            const response = await api.get(
                `/incident-notes/${incidentId}`
            );

            setNotes(response.data);
        } catch (error) {
            console.error(error);
        }
    };

    useEffect(() => {
        loadNotes();
    }, [incidentId]);

    const addNote = async () => {
        if (!newNote.trim()) return;

        setLoading(true);

        try {
            await api.post("/incident-notes/", {
                incident_id: incidentId,
                author: "Blessed",
                note: newNote,
            });

            setNewNote("");

            loadNotes();
        } catch (error) {
            console.error(error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                border: "1px solid #334155",
                padding: "25px",
                marginTop: "25px",
            }}
        >
            <h2>📝 Analyst Notes</h2>

            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: "15px",
                    marginTop: "20px",
                    maxHeight: "300px",
                    overflowY: "auto",
                }}
            >
                {notes.length === 0 && (
                    <p
                        style={{
                            color: "#94a3b8",
                        }}
                    >
                        No notes yet.
                    </p>
                )}

                {notes.map((note) => (
                    <div
                        key={note.id}
                        style={{
                            background: "#0f172a",
                            borderRadius: "10px",
                            padding: "15px",
                            borderLeft: "4px solid #38bdf8",
                        }}
                    >
                        <div
                            style={{
                                display: "flex",
                                justifyContent:
                                    "space-between",
                                marginBottom: "10px",
                            }}
                        >
                            <strong>{note.author}</strong>

                            <small
                                style={{
                                    color: "#94a3b8",
                                }}
                            >
                                {new Date(
                                    note.created_at
                                ).toLocaleString()}
                            </small>
                        </div>

                        <div
                            style={{
                                color: "#e2e8f0",
                                lineHeight: 1.6,
                            }}
                        >
                            {note.note}
                        </div>
                    </div>
                ))}
            </div>

            <div
                style={{
                    display: "flex",
                    gap: "10px",
                    marginTop: "20px",
                }}
            >
                <input
                    value={newNote}
                    onChange={(e) =>
                        setNewNote(e.target.value)
                    }
                    placeholder="Add investigation note..."
                    style={{
                        flex: 1,
                        padding: "12px",
                        borderRadius: "10px",
                        border: "1px solid #334155",
                        background: "#0f172a",
                        color: "white",
                    }}
                />

                <button
                    onClick={addNote}
                    disabled={loading}
                    style={{
                        padding: "12px 20px",
                        border: "none",
                        borderRadius: "10px",
                        cursor: "pointer",
                        background: "#22c55e",
                        color: "white",
                        fontWeight: "bold",
                    }}
                >
                    Save
                </button>
            </div>
        </div>
    );
}

export default NotesCard;