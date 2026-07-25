import api from "./api";


export const depositFunds = async (payload) => {
  return api.post(
    "/transactions/deposit",
    null,
    {
      params: payload
    }
  );
};


export const withdrawFunds = async (payload) => {
  return api.post(
    "/transactions/withdraw",
    null,
    {
      params: payload
    }
  );
};



export const transferFunds = async (payload) => {

  return api.post(
    "/transactions/transfer",
    null,
    {
      params: {

        sender_account:
          payload.from_account_id || payload.sender_account,


        receiver_account:
          payload.to_account_id || payload.receiver_account,


        amount:
          payload.amount,


        currency:
          payload.currency || "LKR",


        transfer_type:
          payload.transfer_type || "INTERNAL_BANK",


        bank_code:
          payload.bank_code || null

      }
    }
  );

};



export const getTransactionHistory = async () => {

  return api.get(
    "/transactions/history"
  );

};


// import api from "./api";

// export const depositFunds = async (payload) => api.post("/transactions/deposit", null, { params: payload });
// export const withdrawFunds = async (payload) => api.post("/transactions/withdraw", null, { params: payload });
// export const transferFunds = async (payload) => {
//   const { from_account_id, to_account_id, amount, currency = "LKR", ...rest } = payload;
//   return api.post(
//     "/transactions/transfer",
//     null,
//     {
//       params: {
//         sender_account: from_account_id,
//         receiver_account: to_account_id,
//         amount,
//         currency,
//         ...rest
//       }
//     }
//   );
// };
// export const getTransactionHistory = async () => api.get("/transactions/history");
