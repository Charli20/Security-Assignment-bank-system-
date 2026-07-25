import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import CustomerNavbar from "../components/CustomerNavbar";

import {
  createCard,
  getCards,
} from "../services/cardService";

import {
  getCustomerAccounts,
} from "../services/customerService";


gsap.registerPlugin(ScrollTrigger);



function CustomerCards() {


  const cardRefs = useRef([]);



  const [cards,setCards] = useState([]);
  const [accounts,setAccounts] = useState([]);

  const [message,setMessage] = useState("");



  const [form,setForm] = useState({

    account_id:"",
    pin:"",
    expiry:""

  });





  const inputClass = `
    rounded-xl
    bg-slate-900/80
    border
    border-slate-700
    p-4
    outline-none
    focus:border-cyan-400
  `;



  const buttonClass = `
    rounded-xl
    bg-cyan-600
    px-6
    py-4
    font-semibold
    transition
    hover:bg-cyan-700
    hover:scale-[1.02]
  `;






  useEffect(()=>{


    gsap.fromTo(

      cardRefs.current,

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
          trigger:cardRefs.current[0],
          start:"top 80%"
        }

      }

    );


  },[]);








  const loadCards = async()=>{


    try{


      const [
        cardsResponse,
        accountsResponse

      ] = await Promise.all([

        getCards(),

        getCustomerAccounts()

      ]);





      const cardData =

      Array.isArray(cardsResponse.data)

      ?

      cardsResponse.data

      :

      cardsResponse.data?.cards || [];






      const accountData =

      Array.isArray(accountsResponse.data)

      ?

      accountsResponse.data

      :

      accountsResponse.data?.accounts || [];





      setCards(cardData);

      setAccounts(accountData);



    }

    catch(error){

      console.error(
        "Loading cards failed:",
        error
      );

    }


  };







  useEffect(()=>{


    loadCards();


  },[]);









  const updateForm=(field,value)=>{


    setForm(prev=>({

      ...prev,

      [field]:value

    }));


  };









  const handleCreateCard = async(e)=>{


    e.preventDefault();



    try{


      const response = await createCard({

        account_id:Number(form.account_id),

        pin:form.pin,

        expiry:form.expiry

      });





      setMessage(

        response.data?.message ||

        "Card created successfully"

      );



      await loadCards();


    }


    catch(error){


      setMessage(

        error.response?.data?.detail ||

        "Unable to create card"

      );


    }


  };









  return (

<div className="
min-h-screen
bg-slate-950
text-white
">


<CustomerNavbar />





<div className="
relative
overflow-hidden
">


<div className="
absolute
inset-0
bg-gradient-to-br
from-cyan-900/30
via-slate-950
to-black
"/>





<div className="
relative
mx-auto
max-w-7xl
p-6
">






<h1 className="
text-4xl
font-bold
">

Cards

</h1>





<p className="
mt-3
text-slate-400
">

Create and manage your debit cards securely.

</p>








{/* CREATE CARD */}


<form

onSubmit={handleCreateCard}

className="
mt-10
rounded-3xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-8
shadow-2xl
grid
gap-5
md:grid-cols-4
"


>



<select

className={inputClass}

value={form.account_id}

onChange={(e)=>

updateForm(
"account_id",
e.target.value
)

}

>


<option value="">

Select Account

</option>



{

accounts.map(account=>(


<option

key={account.id}

value={account.id}

>


{account.account_number}

{" - "}

{account.account_type}


</option>


))


}



</select>







<input

className={inputClass}

placeholder="PIN"

type="password"

value={form.pin}

onChange={(e)=>

updateForm(
"pin",
e.target.value
)

}

/>







<input

className={inputClass}

placeholder="Expiry (MM/YY)"

value={form.expiry}

onChange={(e)=>

updateForm(
"expiry",
e.target.value
)

}

/>







<button

className={buttonClass}

type="submit"

>

Create Card

</button>




</form>








{

message &&


<p className="
mt-5
rounded-xl
border
border-cyan-400/20
bg-cyan-500/10
p-4
text-cyan-300
">

{message}

</p>


}









{/* CARDS LIST */}



<div className="
mt-12
grid
gap-6
md:grid-cols-2
lg:grid-cols-3
">







{

cards.length===0 ?


(

<p className="
text-slate-400
">

No cards available yet.

</p>


)


:


cards.map((card,index)=>(


<div

key={card.id || index}

ref={el=>cardRefs.current[index]=el}

className="
rounded-3xl
border
border-white/10
bg-white/10
backdrop-blur-xl
p-6
shadow-xl
"


>





{/* CARD DESIGN */}



<div className="
rounded-2xl
bg-gradient-to-br
from-cyan-700
to-slate-900
p-6
shadow-xl
">


<div className="
flex
justify-between
items-center
">


<p className="
text-xs
uppercase
tracking-widest
text-cyan-100
">

BANK CARD

</p>



<span className="
rounded-full
bg-white/20
px-3
py-1
text-xs
">

{

card.status ||

"ACTIVE"

}

</span>


</div>





<p className="
mt-8
text-xl
font-bold
tracking-widest
">

{

card.card_number ||

`CARD ${index+1}`

}


</p>





<div className="
mt-8
flex
justify-between
text-sm
">


<div>

<p className="text-cyan-100">

Expiry

</p>

<p>

{

card.expiry ||

card.expiry_date ||

"N/A"

}

</p>


</div>





<div>

<p className="text-cyan-100">

Type

</p>


<p>

{

card.card_type ||

card.type ||

"DEBIT"

}


</p>


</div>



</div>



</div>




</div>


))


}




</div>






</div>


</div>


</div>


  );

}



export default CustomerCards;


// import { useEffect, useState } from "react";
// import CustomerNavbar from "../components/CustomerNavbar";
// import { createCard, getCards } from "../services/cardService";
// import { getCustomerAccounts } from "../services/customerService";

// function CustomerCards() {
//   const [cards, setCards] = useState([]);
//   const [accounts, setAccounts] = useState([]);
//   const [form, setForm] = useState({ account_id: "", pin: "", expiry: "" });
//   const [message, setMessage] = useState("");

//   const loadCards = async () => {
//     try {
//       const [cardsResponse, accountsResponse] = await Promise.all([getCards(), getCustomerAccounts()]);
//       const cardPayload = Array.isArray(cardsResponse.data) ? cardsResponse.data : cardsResponse.data?.cards || [];
//       const accountPayload = Array.isArray(accountsResponse.data) ? accountsResponse.data : accountsResponse.data?.accounts || [];
//       setCards(cardPayload);
//       setAccounts(accountPayload);
//     } catch (error) {
//       console.error(error);
//     }
//   };

//   useEffect(() => {
//     loadCards();
//   }, []);

//   const handleCreateCard = async (e) => {
//     e.preventDefault();
//     try {
//       const response = await createCard({ account_id: Number(form.account_id), pin: form.pin, expiry: form.expiry });
//       setMessage(response.data?.message || "Card created successfully");
//       await loadCards();
//     } catch (error) {
//       setMessage(error.response?.data?.detail || "Unable to create card");
//     }
//   };

//   return (
//     <div className="min-h-screen bg-slate-950 text-slate-100">
//       <CustomerNavbar />
//       <div className="mx-auto max-w-6xl px-6 py-10">
//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">
//           <h1 className="text-2xl font-semibold">Cards</h1>
//           <p className="mt-2 text-slate-400">Create and view debit cards tied to your PostgreSQL account records.</p>

//           <form onSubmit={handleCreateCard} className="mt-6 grid gap-4 rounded-xl border border-slate-800 bg-slate-950/70 p-4 md:grid-cols-[1fr_1fr_1fr_auto]">
//             <select className="rounded-lg bg-slate-800 p-3" value={form.account_id} onChange={(e) => setForm({ ...form, account_id: e.target.value })}>
//               <option value="">Select account</option>
//               {accounts.map((account) => (
//                 <option key={account.id} value={account.id}>{account.account_number} ({account.account_type})</option>
//               ))}
//             </select>
//             <input className="rounded-lg bg-slate-800 p-3" placeholder="PIN" value={form.pin} onChange={(e) => setForm({ ...form, pin: e.target.value })} />
//             <input className="rounded-lg bg-slate-800 p-3" placeholder="Expiry (MM/YY)" value={form.expiry} onChange={(e) => setForm({ ...form, expiry: e.target.value })} />
//             <button className="rounded-lg bg-cyan-600 px-4 py-3 font-semibold hover:bg-cyan-700" type="submit">Create</button>
//           </form>
//           {message && <p className="mt-3 text-cyan-300">{message}</p>}

//           <div className="mt-6 space-y-3">
//             {cards.length === 0 ? (
//               <p className="text-slate-400">No cards available yet.</p>
//             ) : (
//               cards.map((card, index) => (
//                 <div key={card.id || index} className="rounded-xl border border-slate-700 bg-slate-800 p-4">
//                   <div className="flex items-center justify-between gap-3">
//                     <div>
//                       <p className="font-semibold">{card.card_number || `Card ${index + 1}`}</p>
//                       <p className="text-sm text-slate-400">Expiry: {card.expiry || card.expiry_date || "N/A"}</p>
//                     </div>
//                     <span className="rounded-full bg-slate-700 px-3 py-1 text-xs uppercase">{card.status || "ACTIVE"}</span>
//                   </div>
//                   <p className="mt-2 text-sm text-slate-400">Type: {card.card_type || card.type || "DEBIT"}</p>
//                 </div>
//               ))
//             )}
//           </div>
//         </div>
//       </div>
//     </div>
//   );
// }

// export default CustomerCards;