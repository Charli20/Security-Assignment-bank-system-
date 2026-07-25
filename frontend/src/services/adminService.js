import api from "./api";


// ==========================================================
// USERS
// ==========================================================

export const getAdminUsers = async () =>
    api.get("/admin/users");


export const createAdminUser = async (data) =>
    api.post(
        "/admin/users",
        data
    );


export const updateAdminUser = async (id, data) =>
    api.put(`/admin/users/${id}`, data);


export const deleteAdminUser = async (id) =>
    api.delete(`/admin/users/${id}`);



// ==========================================================
// ACCOUNTS
// ==========================================================

export const getAdminAccounts = async () =>
    api.get("/admin/accounts");


export const blockAccountAdmin = async (
    accountNumber
) =>
    api.put(
        `/admin/accounts/block/${accountNumber}`
    );


export const activateAccountAdmin = async (
    accountNumber
) =>
    api.put(
        `/admin/accounts/activate/${accountNumber}`
    );



// ==========================================================
// TRANSACTIONS
// ==========================================================

export const getAdminTransactions = async () =>
    api.get("/admin/transactions");


export const createAdminTransaction = async (
    data
) =>
    api.post(
        "/admin/transactions",
        data
    );


export const updateAdminTransaction = async (
    id,
    data
) =>
    api.put(
        `/admin/transactions/${id}`,
        data
    );


export const updateAdminTransactionFull = async (
    id,
    data
) =>
    api.put(
        `/admin/transactions/${id}/full`,
        data
    );


export const deleteAdminTransaction = async (
    id
) =>
    api.delete(
        `/admin/transactions/${id}`
    );



// ==========================================================
// FRAUD ALERTS
// ==========================================================

export const getAdminFraudAlerts = async () =>
    api.get("/admin/fraud-alerts");


export const createAdminFraudAlert = async (
    data
) =>
    api.post(
        "/admin/fraud-alerts",
        data
    );


export const updateAdminFraudAlert = async (
    id,
    data
) =>
    api.put(
        `/admin/fraud-alerts/${id}`,
        data
    );


export const deleteAdminFraudAlert = async (
    id
) =>
    api.delete(
        `/admin/fraud-alerts/${id}`
    );



// ==========================================================
// SECURITY LOGS
// ==========================================================

export const getAdminLoginHistory = async () =>
    api.get("/admin/login-history");


export const getAdminAuditLogs = async () =>
    api.get("/admin/audit-logs");


export const getAdminSecurityLogs = async () =>
    api.get("/admin/security-logs");

export const getAdminDashboardStats = async () =>
    api.get("/admin/dashboard");