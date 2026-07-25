import { useEffect, useRef, useState } from "react";

import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import CustomerNavbar from "../components/CustomerNavbar";

import {
createAccount,
} from "../services/accountService";


import {
getCustomerAccounts
} from "../services/customerService";



gsap.registerPlugin(ScrollTrigger);




function CustomerAccounts(){


const containerRef = useRef();



const [accounts,setAccounts]=useState([]);

const [form,setForm]=useState({

account_type:"CHECKING",

balance:"0"

});


const [message,setMessage]=useState("");






useEffect(()=>{


gsap.fromTo(

containerRef.current,

{
y:100,
opacity:0
},

{
y:0,
opacity:1,
duration:1,
ease:"power3.out"
}


);


loadAccounts();


},[]);






const loadAccounts=async()=>{


try{


const response =
await getCustomerAccounts();



const data =
Array.isArray(response.data)

?

response.data

:

response.data?.accounts || [];



setAccounts(data);



}

catch(error){

console.error(error);

}



};







const handleCreateAccount=async(e)=>{


e.preventDefault();



try{


const response=

await createAccount({

account_type:form.account_type,

balance:Number(form.balance)

});



setMessage(

response.data?.message ||

"Account created"

);



await loadAccounts();



}

catch(error){


setMessage(

error.response?.data?.detail ||

"Unable to create account"

);


}



};







return(


<div className="relative min-h-screen overflow-hidden text-white">


<video

src="/video2.mp4"

autoPlay
loop
muted
playsInline

className="
absolute
inset-0
h-full
w-full
object-cover
"

/>



<div className="absolute inset-0 bg-slate-950/80"></div>





<div className="relative z-10">


<CustomerNavbar />



<div

ref={containerRef}

className="mx-auto max-w-6xl px-6 py-16"

>




<div className="
rounded-3xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-10
shadow-2xl
">


<h1 className="text-5xl font-bold">

My Accounts

</h1>


<p className="mt-3 text-slate-300">

View and manage your protected bank accounts.

</p>







<form

onSubmit={handleCreateAccount}

className="
mt-10
grid
gap-4
md:grid-cols-3
"


>



<select

className="
rounded-xl
bg-slate-900/80
border
border-slate-700
p-4
"

value={form.account_type}

onChange={(e)=>

setForm({

...form,

account_type:e.target.value

})

}

>


<option>

CHECKING

</option>


<option>

SAVINGS

</option>


</select>




<input

type="number"

step="0.01"

className="
rounded-xl
bg-slate-900/80
border
border-slate-700
p-4
"


value={form.balance}


onChange={(e)=>

setForm({

...form,

balance:e.target.value

})

}


/>




<button

className="
rounded-xl
bg-cyan-600
font-bold
hover:bg-cyan-700
transition
"


>

Create Account

</button>



</form>





{

message &&

<p className="
mt-5
text-cyan-300
">

{message}

</p>

}









<div className="
mt-10
grid
gap-6
md:grid-cols-2
">


{


accounts.length===0

?


<p className="text-slate-400">

No accounts available.

</p>


:


accounts.map((account,index)=>(


<div


key={account.id || index}


className="
rounded-2xl
border
border-white/10
bg-slate-900/70
p-6
transition
hover:-translate-y-2
hover:border-cyan-400
"


>


<div className="flex justify-between">


<div>


<h2 className="text-xl font-bold">

{
account.account_number ||

`Account ${index+1}`
}

</h2>


<p className="text-slate-400">

{
account.account_type
}

</p>


</div>



<span className="
rounded-full
bg-cyan-500/20
px-4
py-2
text-xs
text-cyan-300
">


{
account.status || "ACTIVE"
}


</span>


</div>





<p className="
mt-5
text-3xl
font-bold
">


LKR {

Number(account.balance || 0)

.toLocaleString(
"en-US",
{
minimumFractionDigits:2
}
)

}


</p>



</div>


))


}




</div>







</div>


</div>


</div>


</div>


);


}



export default CustomerAccounts;

// import { useEffect, useState } from "react";
// import CustomerNavbar from "../components/CustomerNavbar";
// import { createAccount } from "../services/accountService";
// import { getCustomerAccounts } from "../services/customerService";

// function CustomerAccounts() {
//   const [accounts, setAccounts] = useState([]);
//   const [form, setForm] = useState({ account_type: "CHECKING", balance: "0" });
//   const [message, setMessage] = useState("");

//   const loadAccounts = async () => {
//     try {
//       const response = await getCustomerAccounts();
//       const payload = Array.isArray(response.data) ? response.data : response.data?.accounts || [];
//       setAccounts(payload);
//     } catch (error) {
//       console.error(error);
//     }
//   };

//   useEffect(() => {
//     loadAccounts();
//   }, []);

//   const handleCreateAccount = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await createAccount({ account_type: form.account_type, balance: Number(form.balance) });
//       setMessage(response.data?.message || "Account created successfully");
//       await loadAccounts();
//     } catch (error) {
//       setMessage(error.response?.data?.detail || "Unable to create account");
//     }
//   };

//   return (
//     <div className="min-h-screen bg-slate-950 text-slate-100">
//       <CustomerNavbar />
//       <div className="mx-auto max-w-6xl px-6 py-10">
//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">
//           <h1 className="text-2xl font-semibold">Accounts</h1>
//           <p className="mt-2 text-slate-400">View and manage your protected bank accounts.</p>

//           <form onSubmit={handleCreateAccount} className="mt-6 grid gap-4 rounded-xl border border-slate-800 bg-slate-950/70 p-4 md:grid-cols-[1fr_1fr_auto]">
//             <select className="rounded-lg bg-slate-800 p-3" value={form.account_type} onChange={(e) => setForm({ ...form, account_type: e.target.value })}>
//               <option value="CHECKING">Checking</option>
//               <option value="SAVINGS">Savings</option>
//             </select>
//             <input className="rounded-lg bg-slate-800 p-3" type="number" step="0.01" value={form.balance} onChange={(e) => setForm({ ...form, balance: e.target.value })} />
//             <button className="rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Create</button>
//           </form>
//           {message && <p className="mt-3 text-cyan-300">{message}</p>}

//           <div className="mt-6 space-y-3">
//             {accounts.length === 0 ? (
//               <p className="text-slate-400">No accounts available yet.</p>
//             ) : (
//               accounts.map((account, index) => (
//                 <div key={account.id || index} className="rounded-xl border border-slate-700 bg-slate-800 p-4">
//                   <div className="flex items-center justify-between gap-3">
//                     <div>
//                       <p className="font-semibold">{account.account_number || `Account ${index + 1}`}</p>
//                       <p className="text-sm text-slate-400">{account.account_type || account.type || "Account"}</p>
//                     </div>
//                     <span className="rounded-full bg-slate-700 px-3 py-1 text-xs uppercase">{account.status || "ACTIVE"}</span>
//                   </div>
//                   <p className="mt-2 text-sm text-slate-400">Balance: {account.balance ?? 0}</p>
//                 </div>
//               ))
//             )}
//           </div>
//         </div>
//       </div>
//     </div>
//   );
// }

// export default CustomerAccounts;