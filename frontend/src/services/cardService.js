import api from "./api";

export const createCard = async (payload) => api.post("/cards/create", null, { params: payload });
export const getCards = async () => api.get("/cards/");
export const activateCard = async (cardId) => api.put(`/cards/${cardId}/activate`);
export const blockCard = async (cardId) => api.put(`/cards/${cardId}/block`);
