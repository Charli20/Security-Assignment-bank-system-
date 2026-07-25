import { useState } from "react";
import CustomerNavbar from "../components/CustomerNavbar";
import { transferFunds } from "../services/transactionService";


function CustomerTransferForm() {


  const [form, setForm] = useState({

    sender_account: "",

    receiver_account: "",

    amount: "",

    transfer_type: "internal",

    receiver_bank: ""

  });



  const [message, setMessage] = useState("");



  const handleSubmit = async (e) => {

    e.preventDefault();


    try {


      const transferData = {


        sender_account:
          form.sender_account,


        receiver_account:
          form.receiver_account,


        amount:
          Number(form.amount),


        transfer_type:
          form.transfer_type === "internal"
           ? "INTERNAL_BANK"
           : "EXTERNAL_BANK",

        bank_code:
          form.transfer_type ==="internal"
          ? null
          : form.receiver_bank


      };



      const response = await transferFunds(
        transferData
      );



      setMessage(

        response.data?.message ||

        "Transfer initiated"

      );



    } catch(error) {


      setMessage(

        error.response?.data?.detail ||

        "Unable to complete transfer"

      );


    }


  };





  return (

    <div className="min-h-screen bg-slate-950 text-slate-100">


      <CustomerNavbar />


      <div className="mx-auto max-w-4xl px-6 py-10">


        <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">


          <h1 className="text-2xl font-semibold">

            Transfer Funds

          </h1>



          <p className="mt-2 text-slate-400">

            Transfer money internally or to another bank.

          </p>




          <form

            onSubmit={handleSubmit}

            className="mt-6 space-y-4"

          >



            <input

              className="w-full rounded-lg bg-slate-800 p-3"

              placeholder="Sender Account"

              value={form.sender_account}

              onChange={(e)=>

                setForm({

                  ...form,

                  sender_account:e.target.value

                })

              }

            />





            <input

              className="w-full rounded-lg bg-slate-800 p-3"

              placeholder="Receiver Account"

              value={form.receiver_account}

              onChange={(e)=>

                setForm({

                  ...form,

                  receiver_account:e.target.value

                })

              }

            />





            <input

              className="w-full rounded-lg bg-slate-800 p-3"

              type="number"

              step="0.01"

              placeholder="Amount"

              value={form.amount}

              onChange={(e)=>

                setForm({

                  ...form,

                  amount:e.target.value

                })

              }

            />







            <div className="space-y-2">


              <label className="block">

                <input

                  type="radio"

                  value="internal"

                  checked={
                    form.transfer_type === "internal"
                  }

                  onChange={(e)=>

                    setForm({

                      ...form,

                      transfer_type:e.target.value,

                      receiver_bank:""

                    })

                  }

                />

                {" "}Internal Bank

              </label>





              <label className="block">

                <input

                  type="radio"

                  value="external"

                  checked={
                    form.transfer_type === "external"
                  }

                  onChange={(e)=>

                    setForm({

                      ...form,

                      transfer_type:e.target.value

                    })

                  }

                />

                {" "}External Bank

              </label>



            </div>







            {

              form.transfer_type === "external"

              &&

              (

                <input


                  className="w-full rounded-lg bg-slate-800 p-3"


                  placeholder="External Bank Name"


                  value={form.receiver_bank}


                  onChange={(e)=>

                    setForm({

                      ...form,

                      receiver_bank:e.target.value

                    })

                  }


                />

              )

            }







            <button

              className="rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700"

              type="submit"

            >

              Transfer

            </button>



          </form>






          {

            message &&

            (

              <p className="mt-4 text-cyan-300">

                {message}

              </p>

            )

          }




        </div>


      </div>


    </div>

  );

}



export default CustomerTransferForm;


// import { useState } from "react";
// import CustomerNavbar from "../components/CustomerNavbar";
// import { transferFunds } from "../services/transactionService";

// function CustomerTransferForm() {
//   const [form, setForm] = useState({ from_account_id: "", to_account_id: "", amount: "" });
//   const [message, setMessage] = useState("");

//   const handleSubmit = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await transferFunds({
//         from_account_id: Number(form.from_account_id),
//         to_account_id: Number(form.to_account_id),
//         amount: Number(form.amount)
//       });
//       setMessage(response.message || "Transfer initiated");
//     } catch (error) {
//       setMessage(error.response?.data?.detail || "Unable to complete transfer");
//     }
//   };

//   return (
//     <div className="min-h-screen bg-slate-950 text-slate-100">
//       <CustomerNavbar />
//       <div className="mx-auto max-w-4xl px-6 py-10">
//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">
//           <h1 className="text-2xl font-semibold">Transfer Funds</h1>
//           <p className="mt-2 text-slate-400">This performs a money transfer through the transaction service.</p>
//           <form onSubmit={handleSubmit} className="mt-6 space-y-4">
//             <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="From Account ID" value={form.from_account_id} onChange={(e) => setForm({ ...form, from_account_id: e.target.value })} />
//             <input className="w-full rounded-lg bg-slate-800 p-3" placeholder="To Account ID" value={form.to_account_id} onChange={(e) => setForm({ ...form, to_account_id: e.target.value })} />
//             <input className="w-full rounded-lg bg-slate-800 p-3" type="number" step="0.01" placeholder="Amount" value={form.amount} onChange={(e) => setForm({ ...form, amount: e.target.value })} />
//             <button className="rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Transfer</button>
//           </form>
//           {message && <p className="mt-4 text-cyan-300">{message}</p>}
//         </div>
//       </div>
//     </div>
//   );
// }

// export default CustomerTransferForm;