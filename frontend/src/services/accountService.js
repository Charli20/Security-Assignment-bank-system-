import api from "./api";

export const createAccount = async (payload) => api.post("/accounts/create", null, { params: payload });
export const getAccount = async (accountId) => api.get(`/accounts/${accountId}`);
export const closeAccount = async (accountId) => api.put(`/accounts/${accountId}/close`);
