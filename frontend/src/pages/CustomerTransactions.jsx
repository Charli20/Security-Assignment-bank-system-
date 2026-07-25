import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import CustomerNavbar from "../components/CustomerNavbar";

import {
  depositFunds,
  getTransactionHistory,
  transferFunds,
  withdrawFunds,
} from "../services/transactionService";


gsap.registerPlugin(ScrollTrigger);


function CustomerTransactions() {


  const cardsRef = useRef([]);


  const [transactions,setTransactions] = useState([]);
  const [message,setMessage] = useState("");


  const [forms,setForms] = useState({

    deposit:{
      account_number:"",
      amount:""
    },

    withdraw:{
      account_number:"",
      amount:""
    },

    transfer:{
      sender_account:"",
      receiver_account:"",
      amount:"",
      transfer_type:"internal",
      receiver_bank:""
    }

  });



  const inputClass =
  `
  mt-3
  w-full
  rounded-xl
  bg-slate-900/80
  border
  border-slate-700
  p-4
  outline-none
  focus:border-cyan-400
  `;



  const buttonClass =
  `
  mt-4
  w-full
  rounded-xl
  bg-cyan-600
  py-3
  font-semibold
  transition
  hover:bg-cyan-700
  hover:scale-[1.02]
  `;




  useEffect(()=>{


    gsap.fromTo(

      cardsRef.current,

      {
        y:80,
        opacity:0,
        scale:0.9
      },

      {
        y:0,
        opacity:1,
        scale:1,
        duration:1,
        stagger:0.15,
        ease:"power3.out",

        scrollTrigger:{
          trigger:cardsRef.current[0],
          start:"top 80%"
        }

      }

    );


  },[]);





  const loadTransactions = async()=>{


    try{


      const response = await getTransactionHistory();


      const data =
      Array.isArray(response.data)
      ?
      response.data
      :
      response.data?.transactions || [];


      setTransactions(data);


    }

    catch(error){

      console.log(error);

    }


  };





  useEffect(()=>{

    loadTransactions();

  },[]);







  const updateForm=(section,field,value)=>{


    setForms(prev=>({

      ...prev,

      [section]:{

        ...prev[section],

        [field]:value

      }

    }));


  };







  const handleDeposit=async(e)=>{


    e.preventDefault();


    try{


      const response =
      await depositFunds({

        account_number:
        forms.deposit.account_number,

        amount:
        Number(forms.deposit.amount)

      });



      setMessage(
        response.data?.message ||
        "Deposit completed"
      );


      loadTransactions();


    }

    catch(error){


      setMessage(
        error.response?.data?.detail ||
        "Deposit failed"
      );


    }


  };








  const handleWithdraw=async(e)=>{


    e.preventDefault();


    try{


      const response =
      await withdrawFunds({

        account_number:
        forms.withdraw.account_number,

        amount:
        Number(forms.withdraw.amount)

      });



      setMessage(
        response.data?.message ||
        "Withdrawal completed"
      );


      loadTransactions();


    }

    catch(error){


      setMessage(
        error.response?.data?.detail ||
        "Withdrawal failed"
      );


    }


  };









  const handleTransfer=async(e)=>{


    e.preventDefault();


    try{


      const transferData={


        sender_account:
        forms.transfer.sender_account,


        receiver_account:
        forms.transfer.receiver_account,


        amount:
        Number(forms.transfer.amount),



        transfer_type:

        forms.transfer.transfer_type==="internal"

        ?

        "INTERNAL_BANK"

        :

        "EXTERNAL_BANK",



        bank_code:

        forms.transfer.transfer_type==="external"

        ?

        forms.transfer.receiver_bank

        :

        null


      };



      const response =
      await transferFunds(transferData);



      setMessage(
        response.data?.message ||
        "Transfer completed"
      );


      loadTransactions();



    }

    catch(error){


      setMessage(
        error.response?.data?.detail ||
        "Transfer failed"
      );


    }


  };









  return (


<div className="min-h-screen bg-slate-950 text-white">


<CustomerNavbar />



{/* Background */}

<div className="relative overflow-hidden">


<div className="
absolute
inset-0
bg-gradient-to-br
from-cyan-900/30
via-slate-950
to-black
"/>





<div className="relative mx-auto max-w-7xl p-6">



<h1 className="
text-4xl
font-bold
">

Transactions

</h1>



<p className="
mt-3
text-slate-400
">

Deposit, withdraw, and transfer securely.

</p>





{
message &&

<p className="
mt-5
rounded-xl
bg-cyan-500/10
border
border-cyan-400/20
p-4
text-cyan-300
">

{message}

</p>

}





<div className="
mt-10
grid
gap-6
lg:grid-cols-3
">







{/* Deposit */}

<form

ref={el=>cardsRef.current[0]=el}

onSubmit={handleDeposit}

className="
rounded-3xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-8
shadow-2xl
"


>


<h2 className="
text-xl
font-semibold
">

Deposit

</h2>



<input

className={inputClass}

placeholder="Account Number"

value={forms.deposit.account_number}

onChange={(e)=>

updateForm(
"deposit",
"account_number",
e.target.value
)

}

/>



<input

className={inputClass}

type="number"

placeholder="Amount"

value={forms.deposit.amount}

onChange={(e)=>

updateForm(
"deposit",
"amount",
e.target.value
)

}

/>



<button className={buttonClass}>

Deposit

</button>


</form>









{/* Withdraw */}

<form

ref={el=>cardsRef.current[1]=el}

onSubmit={handleWithdraw}

className="
rounded-3xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-8
shadow-2xl
"

>


<h2 className="
text-xl
font-semibold
">

Withdraw

</h2>



<input

className={inputClass}

placeholder="Account Number"

value={forms.withdraw.account_number}

onChange={(e)=>

updateForm(
"withdraw",
"account_number",
e.target.value
)

}

/>



<input

className={inputClass}

type="number"

placeholder="Amount"

value={forms.withdraw.amount}

onChange={(e)=>

updateForm(
"withdraw",
"amount",
e.target.value
)

}

/>



<button className={buttonClass}>

Withdraw

</button>


</form>









{/* Transfer */}


<form

ref={el=>cardsRef.current[2]=el}

onSubmit={handleTransfer}

className="
rounded-3xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-8
shadow-2xl
"


>


<h2 className="
text-xl
font-semibold
">

Transfer

</h2>




<input

className={inputClass}

placeholder="Sender Account"

value={forms.transfer.sender_account}

onChange={(e)=>

updateForm(
"transfer",
"sender_account",
e.target.value
)

}

/>





<input

className={inputClass}

placeholder="Receiver Account"

value={forms.transfer.receiver_account}

onChange={(e)=>

updateForm(
"transfer",
"receiver_account",
e.target.value
)

}

/>




<input

className={inputClass}

type="number"

placeholder="Amount"

value={forms.transfer.amount}

onChange={(e)=>

updateForm(
"transfer",
"amount",
e.target.value
)

}

/>





<div className="mt-5">


<label className="block">

<input

type="radio"

checked={
forms.transfer.transfer_type==="internal"
}

onChange={()=>


setForms(prev=>({

...prev,

transfer:{

...prev.transfer,

transfer_type:"internal",

receiver_bank:""

}

}))


}

/>

{" "}Internal Bank


</label>





<label className="mt-3 block">

<input

type="radio"

checked={
forms.transfer.transfer_type==="external"
}

onChange={()=>


updateForm(
"transfer",
"transfer_type",
"external"
)


}

/>


{" "}External Bank


</label>


</div>







{

forms.transfer.transfer_type==="external"

&&


<input

className={inputClass}

placeholder="External Bank Name"

value={forms.transfer.receiver_bank}

onChange={(e)=>

updateForm(
"transfer",
"receiver_bank",
e.target.value
)

}

/>


}





<button className={buttonClass}>

Transfer

</button>



</form>



</div>









{/* History */}


<div className="mt-14">


<h2 className="
text-2xl
font-bold
">

Transaction History

</h2>





{

transactions.length===0

?

<p className="
mt-4
text-slate-400
">

No transactions yet.

</p>


:


transactions.map((item,index)=>(


<div

key={item.id || index}

className="
mt-4
rounded-2xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-6
"


>


<p className="font-semibold">

{item.transaction_type || "Transaction"}

</p>



<p className="
text-sm
text-slate-400
mt-2
">

{item.sender_account}

{" → "}

{item.receiver_account}

</p>




<p className="mt-2">

Amount:
{" "}
{item.amount}
{" "}
{item.currency || "LKR"}

</p>




<p className="
text-sm
mt-2
">

Bank:
{" "}
{item.receiver_bank || "-"}

</p>




<p className="
text-xs
text-slate-400
mt-2
">

{item.status}

</p>


</div>


))


}



</div>





</div>

</div>

</div>


  );


}



export default CustomerTransactions;

// import { useEffect, useState } from "react";
// import CustomerNavbar from "../components/CustomerNavbar";
// import {
//   depositFunds,
//   getTransactionHistory,
//   transferFunds,
//   withdrawFunds
// } from "../services/transactionService";

// function CustomerTransactions() {
//   const [transactions, setTransactions] = useState([]);

//   const [forms, setForms] = useState({
//     deposit: {
//       account_number: "",
//       amount: ""
//     },
//     withdraw: {
//       account_number: "",
//       amount: ""
//     },
//     transfer: {
//       sender_account: "",
//       receiver_account: "",
//       amount: "",
//       transfer_type: "internal",
//       receiver_bank: ""
//     }
//   });

//   const [message, setMessage] = useState("");

//   const loadTransactions = async () => {
//     try {
//       const response = await getTransactionHistory();
//       const payload =
//         Array.isArray(response.data)
//           ? response.data
//           : response.data?.transactions || [];
//       setTransactions(payload);
//     } catch (error) {
//       console.error(error);
//     }
//   };

//   useEffect(() => {
//     loadTransactions();
//   }, []);

//   const handleDeposit = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await depositFunds({
//         account_number: forms.deposit.account_number,
//         amount: Number(forms.deposit.amount)
//       });
//       setMessage(
//         response.data?.message ||
//         "Deposit completed"
//       );
//       await loadTransactions();
//     } catch (error) {
//       setMessage(
//         error.response?.data?.detail ||
//         "Deposit failed"
//       );
//     }
//   };

//   const handleWithdraw = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await withdrawFunds({
//         account_number: forms.withdraw.account_number,
//         amount: Number(forms.withdraw.amount)
//       });
//       setMessage(
//         response.data?.message ||
//         "Withdrawal completed"
//       );
//       await loadTransactions();
//     } catch (error) {
//       setMessage(
//         error.response?.data?.detail ||
//         "Withdrawal failed"
//       );
//     }
//   };

//   const handleTransfer = async (e) => {
//     e.preventDefault();
//     try {
//       const transferData = {
//         sender_account: forms.transfer.sender_account,
//         receiver_account: forms.transfer.receiver_account,
//         amount: Number(forms.transfer.amount),
//         transfer_type: 
//          forms.transfer.transfer_type ==='internal'
//          ? "INTERNAL_BANK"
//          : "EXTERNAL_BANK",

//         bank_code:
//           forms.transfer.transfer_type === "internal"
//           ? null
//           : forms.transfer.receiver_bank
//       };

//       console.log("TRANSFER DATA:",tran)

//       const response = await transferFunds(transferData);
//       setMessage(
//         response.data?.message ||
//         "Transfer completed"
//       );
//       await loadTransactions();
//     } catch (error) {
//       setMessage(
//         error.response?.data?.detail ||
//         "Transfer failed"
//       );
//     }
//   };

//   return (
//     <div className="min-h-screen bg-slate-950 text-slate-100">
//       <CustomerNavbar />
//       <div className="mx-auto max-w-6xl px-6 py-10">
//         <h1 className="text-3xl font-bold">
//           Transactions
//         </h1>
//         <p className="mt-2 text-slate-400">
//           Deposit, withdraw, and transfer securely.
//         </p>

//         {message && (
//           <p className="mt-4 text-cyan-300">
//             {message}
//           </p>
//         )}

//         <div className="mt-6 grid gap-4 lg:grid-cols-3">
//           {/* Deposit */}
//           <form
//             onSubmit={handleDeposit}
//             className="rounded-xl border border-slate-800 bg-slate-950/70 p-4"
//           >
//             <h2 className="font-semibold">
//               Deposit
//             </h2>

//             <input
//               className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//               placeholder="Account Number"
//               value={forms.deposit.account_number}
//               onChange={(e)=>
//                 setForms({
//                   ...forms,
//                   deposit:{
//                     ...forms.deposit,
//                     account_number:e.target.value
//                   }
//                 })
//               }
//             />

//             <input
//               className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//               type="number"
//               placeholder="Amount"
//               value={forms.deposit.amount}
//               onChange={(e)=>
//                 setForms({
//                   ...forms,
//                   deposit:{
//                     ...forms.deposit,
//                     amount:e.target.value
//                   }
//                 })
//               }
//             />

//             <button className="mt-3 w-full rounded-lg bg-cyan-600 p-3">
//               Deposit
//             </button>
//           </form>

//           {/* Withdraw */}
//           <form
//             onSubmit={handleWithdraw}
//             className="rounded-xl border border-slate-800 bg-slate-950/70 p-4"
//           >
//             <h2 className="font-semibold">
//               Withdraw
//             </h2>

//             <input
//               className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//               placeholder="Account Number"
//               value={forms.withdraw.account_number}
//               onChange={(e)=>
//                 setForms({
//                   ...forms,
//                   withdraw:{
//                     ...forms.withdraw,
//                     account_number:e.target.value
//                   }
//                 })
//               }
//             />

//             <input
//               className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//               type="number"
//               placeholder="Amount"
//               value={forms.withdraw.amount}
//               onChange={(e)=>
//                 setForms({
//                   ...forms,
//                   withdraw:{
//                     ...forms.withdraw,
//                     amount:e.target.value
//                   }
//                 })
//               }
//             />

//             <button className="mt-3 w-full rounded-lg bg-cyan-600 p-3">
//               Withdraw
//             </button>
//           </form>

//           {/* Transfer */}
//           <form
//             onSubmit={handleTransfer}
//             className="rounded-xl border border-slate-800 bg-slate-950/70 p-4"
//           >
//             <h2 className="font-semibold">
//               Transfer
//             </h2>

//             <input
//               className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//               placeholder="Sender Account"
//               value={forms.transfer.sender_account}
//               onChange={(e)=>
//                 setForms({
//                   ...forms,
//                   transfer:{
//                     ...forms.transfer,
//                     sender_account:e.target.value
//                   }
//                 })
//               }
//             />

//             <input
//               className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//               placeholder="Receiver Account"
//               value={forms.transfer.receiver_account}
//               onChange={(e)=>
//                 setForms({
//                   ...forms,
//                   transfer:{
//                     ...forms.transfer,
//                     receiver_account:e.target.value
//                   }
//                 })
//               }
//             />

//             <input
//               className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//               type="number"
//               placeholder="Amount"
//               value={forms.transfer.amount}
//               onChange={(e)=>
//                 setForms({
//                   ...forms,
//                   transfer:{
//                     ...forms.transfer,
//                     amount:e.target.value
//                   }
//                 })
//               }
//             />

//             <div className="mt-4">
//               <label className="block">
//                 <input
//                   type="radio"
//                   value="internal"
//                   checked={
//                     forms.transfer.transfer_type === "internal"
//                   }
//                   onChange={(e)=>
//                     setForms({
//                       ...forms,
//                       transfer:{
//                         ...forms.transfer,
//                         transfer_type:e.target.value,
//                         receiver_bank:""
//                       }
//                     })
//                   }
//                 />
//                 {" "}Internal Bank
//               </label>

//               <label className="block mt-2">
//                 <input
//                   type="radio"
//                   value="external"
//                   checked={
//                     forms.transfer.transfer_type === "external"
//                   }
//                   onChange={(e)=>
//                     setForms({
//                       ...forms,
//                       transfer:{
//                         ...forms.transfer,
//                         transfer_type:e.target.value
//                       }
//                     })
//                   }
//                 />
//                 {" "}External Bank
//               </label>
//             </div>

//             {
//               forms.transfer.transfer_type === "external" &&
//               (
//                 <input
//                   className="mt-3 w-full rounded-lg bg-slate-800 p-3"
//                   placeholder="External Bank Name"
//                   value={
//                     forms.transfer.receiver_bank
//                   }
//                   onChange={(e)=>
//                     setForms({
//                       ...forms,
//                       transfer:{
//                         ...forms.transfer,
//                         receiver_bank:e.target.value
//                       }
//                     })
//                   }
//                 />
//               )
//             }

//             <button className="mt-3 w-full rounded-lg bg-cyan-600 p-3">
//               Transfer
//             </button>
//           </form>
//         </div>

//         <div className="mt-8">
//           <h2 className="text-xl font-semibold">
//             Your transaction history
//           </h2>

//           {
//             transactions.length === 0
//             ?
//             <p className="mt-3 text-slate-400">
//               No transactions yet.
//             </p>
//             :
//             transactions.map((item,index)=>(
//               <div
//                 key={item.id || index}
//                 className="mt-3 rounded-xl border border-slate-700 bg-slate-800 p-4"
//               >
//                 <p>
//                   {item.transaction_type || "Transaction"}
//                 </p>

//                 <p className="text-sm text-slate-400">
//                   {item.sender_account}
//                   {" → "}
//                   {item.receiver_account}
//                 </p>

//                 <p>
//                   Amount:
//                   {" "}
//                   {item.amount}
//                   {" "}
//                   {item.currency || "LKR"}
//                 </p>

//                 <p className="text-sm">
//                   Bank:
//                   {" "}
//                   {item.receiver_bank || "-"}
//                 </p>

//                 <p className="text-xs text-slate-400">
//                   {item.status}
//                 </p>
//               </div>
//             ))
//           }
//         </div>
//       </div>
//     </div>
//   );
// }

// export default CustomerTransactions;

// import { useEffect, useState } from "react";
// import CustomerNavbar from "../components/CustomerNavbar";
// import { depositFunds, getTransactionHistory, transferFunds, withdrawFunds } from "../services/transactionService";

// function CustomerTransactions() {
//   const [transactions, setTransactions] = useState([]);
//   const [forms, setForms] = useState({ deposit: { account_number: "", amount: "" }, withdraw: { account_number: "", amount: "" }, transfer: { sender_account: "", receiver_account: "", amount: "" } });
//   const [message, setMessage] = useState("");

//   const loadTransactions = async () => {
//     try {
//       const response = await getTransactionHistory();
//       const payload = Array.isArray(response.data) ? response.data : response.data?.transactions || [];
//       setTransactions(payload);
//     } catch (error) {
//       console.error(error);
//     }
//   };

//   useEffect(() => {
//     loadTransactions();
//   }, []);

//   const handleDeposit = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await depositFunds({ account_number: forms.deposit.account_number, amount: Number(forms.deposit.amount) });
//       setMessage(response.data?.message || response.data?.reason || "Deposit completed");
//       await loadTransactions();
//     } catch (error) {
//       setMessage(error.response?.data?.detail || error.response?.data?.reason || "Deposit failed");
//     }
//   };

//   const handleWithdraw = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await withdrawFunds({ account_number: forms.withdraw.account_number, amount: Number(forms.withdraw.amount) });
//       setMessage(response.data?.message || response.data?.reason || "Withdrawal completed");
//       await loadTransactions();
//     } catch (error) {
//       setMessage(error.response?.data?.detail || error.response?.data?.reason || "Withdrawal failed");
//     }
//   };

//   const handleTransfer = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await transferFunds({ from_account_id: forms.transfer.sender_account, to_account_id: forms.transfer.receiver_account, amount: Number(forms.transfer.amount) });
//       setMessage(response.data?.message || response.data?.reason || "Transfer completed");
//       await loadTransactions();
//     } catch (error) {
//       setMessage(error.response?.data?.detail || error.response?.data?.reason || "Transfer failed");
//     }
//   };

//   return (
//     <div className="min-h-screen bg-slate-950 text-slate-100">
//       <CustomerNavbar />
//       <div className="mx-auto max-w-6xl px-6 py-10">
//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">
//           <h1 className="text-2xl font-semibold">Transactions</h1>
//           <p className="mt-2 text-slate-400">Deposit, withdraw, and transfer through the secure transaction backend.</p>

//           {message && <p className="mt-4 text-cyan-300">{message}</p>}

//           <div className="mt-6 grid gap-4 lg:grid-cols-3">
//             <form onSubmit={handleDeposit} className="rounded-xl border border-slate-800 bg-slate-950/70 p-4">
//               <h2 className="font-semibold">Deposit</h2>
//               <input className="mt-3 w-full rounded-lg bg-slate-800 p-3" placeholder="Account Number" value={forms.deposit.account_number} onChange={(e) => setForms({ ...forms, deposit: { ...forms.deposit, account_number: e.target.value } })} />
//               <input className="mt-3 w-full rounded-lg bg-slate-800 p-3" type="number" step="0.01" placeholder="Amount" value={forms.deposit.amount} onChange={(e) => setForms({ ...forms, deposit: { ...forms.deposit, amount: e.target.value } })} />
//               <button className="mt-3 w-full rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Deposit</button>
//             </form>

//             <form onSubmit={handleWithdraw} className="rounded-xl border border-slate-800 bg-slate-950/70 p-4">
//               <h2 className="font-semibold">Withdraw</h2>
//               <input className="mt-3 w-full rounded-lg bg-slate-800 p-3" placeholder="Account Number" value={forms.withdraw.account_number} onChange={(e) => setForms({ ...forms, withdraw: { ...forms.withdraw, account_number: e.target.value } })} />
//               <input className="mt-3 w-full rounded-lg bg-slate-800 p-3" type="number" step="0.01" placeholder="Amount" value={forms.withdraw.amount} onChange={(e) => setForms({ ...forms, withdraw: { ...forms.withdraw, amount: e.target.value } })} />
//               <button className="mt-3 w-full rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Withdraw</button>
//             </form>

//             <form onSubmit={handleTransfer} className="rounded-xl border border-slate-800 bg-slate-950/70 p-4">
//               <h2 className="font-semibold">Transfer</h2>
//               <input className="mt-3 w-full rounded-lg bg-slate-800 p-3" placeholder="Sender Account" value={forms.transfer.sender_account} onChange={(e) => setForms({ ...forms, transfer: { ...forms.transfer, sender_account: e.target.value } })} />
//               <input className="mt-3 w-full rounded-lg bg-slate-800 p-3" placeholder="Receiver Account" value={forms.transfer.receiver_account} onChange={(e) => setForms({ ...forms, transfer: { ...forms.transfer, receiver_account: e.target.value } })} />
//               <input className="mt-3 w-full rounded-lg bg-slate-800 p-3" type="number" step="0.01" placeholder="Amount" value={forms.transfer.amount} onChange={(e) => setForms({ ...forms, transfer: { ...forms.transfer, amount: e.target.value } })} />
//               <button className="mt-3 w-full rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Transfer</button>
//             </form>
//           </div>

//           <div className="mt-6 space-y-3">
//             <h2 className="text-xl font-semibold">Your transaction history</h2>
//             {transactions.length === 0 ? (
//               <p className="text-slate-400">No transaction history yet.</p>
//             ) : (
//               transactions.map((item, index) => (
//                 <div key={item.id || index} className="rounded-xl border border-slate-700 bg-slate-800 p-4">
//                   <div className="flex items-center justify-between gap-3">
//                     <div>
//                       <p className="font-semibold">{item.type || "Transaction"}</p>
//                       <p className="text-sm text-slate-400">{item.sender_account || "-"} → {item.receiver_account || "-"}</p>
//                     </div>
//                     <span className="rounded-full bg-slate-700 px-3 py-1 text-xs uppercase">{item.status || "SUCCESS"}</span>
//                   </div>
//                   <p className="mt-2 text-sm text-slate-400">Amount: {item.amount ?? 0} {item.currency || "LKR"}</p>
//                   <p className="text-sm text-slate-500">{item.transaction_time || ""}</p>
//                 </div>
//               ))
//             )}
//           </div>
//         </div>
//       </div>
//     </div>
//   );
// }

// export default CustomerTransactions;