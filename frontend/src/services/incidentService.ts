import api from "./api";

export const IncidentService = {
    async getAll() {
        const response = await api.get("/incidents");
        return response.data;
    },

    async get(id: number) {
        const response = await api.get(`/incidents/${id}`);
        return response.data;
    },
};