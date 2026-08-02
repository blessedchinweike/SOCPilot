import api from "./api";

export const AnalysisService = {

    async getByIncident(id: number) {

        const response = await api.get(`/analysis/${id}`);

        return response.data;

    },

};