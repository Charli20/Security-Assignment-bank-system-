import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import AdminNavbar from "../components/AdminNavbar";

import {
  getAdminTransactions,
  updateAdminTransaction,
  deleteAdminTransaction,
} from "../services/adminService";

import backgroundVideo from "../assets/video1.mp4";

gsap.registerPlugin(ScrollTrigger);


function AdminTransactions() {

  const transactionRefs = useRef([]);

  const [transactions, setTransactions] = useState([]);
  const [loading, setLoading] = useState(false);



  const loadTransactions = async () => {
    try {
      setLoading(true);

      const response = await getAdminTransactions();

      const data = Array.isArray(response.data)
        ? response.data
        : response.data?.transactions || [];

      setTransactions(data);

    } catch (error) {
      console.error("Failed to load transactions:", error);
      setTransactions([]);

    } finally {
      setLoading(false);
    }
  };



  useEffect(() => {
    loadTransactions();
  }, []);




  useEffect(() => {

    gsap.fromTo(
      transactionRefs.current,
      {
        opacity: 0,
        y: 40,
        scale: 0.95,
      },
      {
        opacity: 1,
        y: 0,
        scale: 1,
        duration: 0.7,
        stagger: 0.12,
        ease: "power3.out",
        scrollTrigger: {
          trigger: transactionRefs.current[0],
          start: "top 80%",
        },
      }
    );

  }, [transactions]);







  const handleUpdate = async (transaction) => {

    try {

      const status = prompt(
        "Enter new status:",
        transaction.status
      );

      const amount = prompt(
        "Enter new amount:",
        transaction.amount
      );


      if (status === null && amount === null) return;


      await updateAdminTransaction(
        transaction.id,
        {
          status,
          amount:
            amount !== null
              ? Number(amount)
              : undefined,
        }
      );


      alert("Transaction updated successfully");

      loadTransactions();


    } catch (error) {

      console.error(
        "Update failed:",
        error
      );

      alert(
        "Failed to update transaction"
      );

    }

  };







  const handleDelete = async (id) => {

    const confirmDelete = window.confirm(
      "Are you sure you want to delete this transaction?"
    );


    if (!confirmDelete) return;



    try {

      await deleteAdminTransaction(id);

      alert(
        "Transaction deleted"
      );

      loadTransactions();


    } catch(error) {

      console.error(
        "Delete failed:",
        error
      );

      alert(
        "Failed to delete transaction"
      );

    }

  };







  return (

<div className="
relative
min-h-screen
overflow-hidden
text-white
">


<video
autoPlay
muted
loop
className="
absolute
inset-0
h-full
w-full
object-cover
"
>

<source
src={backgroundVideo}
type="video/mp4"
/>

</video>



<div className="
absolute
inset-0
bg-black/70
"/>




<div className="
relative
z-10
">


<AdminNavbar />





<div className="
mx-auto
max-w-7xl
px-6
py-12
">



<div className="
rounded-3xl
border
border-white/10
bg-white/10
p-6
backdrop-blur-xl
shadow-2xl
">



<h1 className="
text-3xl
font-bold
">

Admin Transactions

</h1>



<p className="
mt-2
text-sm
text-slate-400
">

Inspect and manage banking transactions.

</p>







{
loading ? (

<p className="
mt-6
text-slate-400
">

Loading transactions...

</p>


) : transactions.length === 0 ? (


<p className="
mt-6
text-slate-400
">

No transactions available.

</p>


) : (



<div className="
mt-6
grid
gap-4
md:grid-cols-3
lg:grid-cols-4
">


{

transactions.map((item,index)=>(


<div

key={item.id || index}

ref={(el)=>
transactionRefs.current[index]=el
}

className="
rounded-2xl
border
border-white/20
bg-white/10
p-4
backdrop-blur-xl
transition
hover:-translate-y-1
hover:bg-white/20
"


>


<div className="
flex
items-center
justify-between
gap-2
">


<h2 className="
text-sm
font-semibold
">

Transaction

</h2>


<span className="
rounded-full
bg-cyan-500/20
px-2
py-1
text-[10px]
text-cyan-300
uppercase
">

{item.status || "N/A"}

</span>


</div>





<p className="
mt-3
text-xs
text-slate-300
">

ID:
{" "}
{item.transaction_id || item.id}

</p>




<p className="
mt-2
text-xs
text-slate-400
">

Sender:
{" "}
{item.sender_account || "N/A"}

</p>




<p className="
mt-1
text-xs
text-slate-400
">

Receiver:
{" "}
{item.receiver_account || "N/A"}

</p>





<p className="
mt-3
text-lg
font-bold
text-cyan-300
">

LKR {item.amount ?? 0}

</p>







<div className="
mt-4
flex
gap-2
">


<button

onClick={() =>
handleUpdate(item)
}

className="
rounded-lg
bg-blue-600
px-3
py-1.5
text-xs
font-semibold
hover:bg-blue-700
"

>

Update

</button>





<button

onClick={() =>
handleDelete(item.id)
}

className="
rounded-lg
bg-red-600
px-3
py-1.5
text-xs
font-semibold
hover:bg-red-700
"

>

Delete

</button>



</div>




</div>


))


}



</div>



)



}





</div>



</div>



</div>



</div>


  );

}



export default AdminTransactions;