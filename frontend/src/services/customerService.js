import api from "./api";

export const getCustomerProfile = async () => api.get("/customer/profile");
export const getCustomerAccounts = async () => api.get("/customer/accounts");
export const getCustomerTransactions = async () => api.get("/customer/transactions");
