// import { useState } from "react";
// import CustomerNavbar from "../components/CustomerNavbar";
// import { createAccount } from "../services/accountService";

// function CustomerAccountForm() {
//   const [form, setForm] = useState({ account_type: "CHECKING", balance: "0" });
//   const [message, setMessage] = useState("");

//   const handleSubmit = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await createAccount({
//         account_type: form.account_type,
//         balance: Number(form.balance)
//       });
//       setMessage(response.data?.message || "Account created");
//     } catch (error) {
//       setMessage(error.response?.data?.detail || "Unable to create account");
//     }
//   };

//   return (
//     <div className="min-h-screen bg-slate-950 text-slate-100">
//       <CustomerNavbar />
//       <div className="mx-auto max-w-4xl px-6 py-10">
//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">
//           <h1 className="text-2xl font-semibold">Create Bank Account</h1>
//           <p className="mt-2 text-slate-400">This request is handled by the backend and stored in PostgreSQL.</p>
//           <form onSubmit={handleSubmit} className="mt-6 space-y-4">
//             <select className="w-full rounded-lg bg-slate-800 p-3" value={form.account_type} onChange={(e) => setForm({ ...form, account_type: e.target.value })}>
//               <option value="CHECKING">Checking</option>
//               <option value="SAVINGS">Savings</option>
//             </select>
//             <input className="w-full rounded-lg bg-slate-800 p-3" type="number" step="0.01" value={form.balance} onChange={(e) => setForm({ ...form, balance: e.target.value })} />
//             <button className="rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Create Account</button>
//           </form>
//           {message && <p className="mt-4 text-cyan-300">{message}</p>}
//         </div>
//       </div>
//     </div>
//   );
// }

// export default CustomerAccountForm;

import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import CustomerNavbar from "../components/CustomerNavbar";
import { createAccount } from "../services/accountService";


gsap.registerPlugin(ScrollTrigger);


function CustomerAccountForm() {


  const cardRef = useRef();


  const [form, setForm] = useState({
    account_type: "CHECKING",
    balance: "0"
  });


  const [message, setMessage] = useState("");



  useEffect(() => {


    gsap.fromTo(
      cardRef.current,

      {
        y: 100,
        opacity: 0,
        scale: 0.8
      },

      {
        y:0,
        opacity:1,
        scale:1,
        duration:1,
        ease:"power3.out",

        scrollTrigger:{
          trigger:cardRef.current,
          start:"top 80%"
        }
      }

    );


  },[]);




  const handleSubmit = async (e)=>{


    e.preventDefault();


    try{


      const response = await createAccount({

        account_type:form.account_type,

        balance:Number(form.balance)

      });


      setMessage(
        response.data?.message ||
        "Account created successfully"
      );


    }
    catch(error){


      setMessage(
        error.response?.data?.detail ||
        "Unable to create account"
      );

    }


  };




return (

<div className="relative min-h-screen overflow-hidden text-white">


{/* BACKGROUND VIDEO */}

<video
src="/video2.mp4"
autoPlay
loop
muted
playsInline
className="absolute inset-0 h-full w-full object-cover"
/>



{/* OVERLAY */}

<div className="absolute inset-0 bg-slate-950/80"></div>





<div className="relative z-10">


<CustomerNavbar />



<div className="mx-auto max-w-4xl px-6 py-16">



<div

ref={cardRef}

className="
rounded-3xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-10
shadow-2xl
"


>



<h1 className="text-4xl font-bold">

Create Bank Account

</h1>



<p className="mt-3 text-slate-300">

Open a secure account connected with your banking profile.

</p>





<form

onSubmit={handleSubmit}

className="mt-10 space-y-6"

>




<div>


<label className="text-sm text-slate-300">

Account Type

</label>


<select

className="
mt-2
w-full
rounded-xl
bg-slate-900/80
border
border-slate-700
p-4
outline-none
focus:border-cyan-400
"

value={form.account_type}

onChange={(e)=>
setForm({
...form,
account_type:e.target.value
})
}

>


<option value="CHECKING">

Checking

</option>


<option value="SAVINGS">

Savings

</option>


</select>


</div>





<div>


<label className="text-sm text-slate-300">

Initial Deposit

</label>


<input


type="number"

step="0.01"


className="
mt-2
w-full
rounded-xl
bg-slate-900/80
border
border-slate-700
p-4
outline-none
focus:border-cyan-400
"


value={form.balance}


onChange={(e)=>

setForm({

...form,

balance:e.target.value

})

}


/>


</div>







<button


className="
w-full
rounded-xl
bg-cyan-600
py-4
font-bold
transition
hover:bg-cyan-700
hover:scale-[1.02]
"


type="submit"

>


Create Account


</button>




</form>





{

message &&

<p className="
mt-6
rounded-xl
bg-cyan-500/20
border
border-cyan-400/30
p-4
text-cyan-300
">

{message}

</p>

}



</div>




</div>


</div>


</div>

);


}


export default CustomerAccountForm;