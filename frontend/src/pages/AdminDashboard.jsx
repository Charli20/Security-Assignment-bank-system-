import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import AdminNavbar from "../components/AdminNavbar";

import {
  getAdminAccounts,
  getAdminFraudAlerts,
  getAdminTransactions,
  getAdminUsers,
} from "../services/adminService";

import backgroundVideo from "../assets/video1.mp4";


gsap.registerPlugin(ScrollTrigger);



function AdminDashboard() {


  const dashboardRef = useRef();



  const [stats,setStats] = useState({

    users:0,
    accounts:0,
    transactions:0,
    fraudAlerts:0

  });





  useEffect(()=>{


    const loadStats = async()=>{


      try{


        const [

          usersRes,
          accountsRes,
          transactionsRes,
          fraudRes

        ] = await Promise.all([

          getAdminUsers(),

          getAdminAccounts(),

          getAdminTransactions(),

          getAdminFraudAlerts()

        ]);





        setStats({

          users:
          usersRes.data?.users?.length || 0,


          accounts:
          accountsRes.data?.accounts?.length || 0,


          transactions:
          transactionsRes.data?.transactions?.length || 0,


          fraudAlerts:
          fraudRes.data?.fraud_alerts?.length || 0,


        });



      }

      catch(error){

        console.error(
          "Dashboard loading failed:",
          error
        );

      }


    };



    loadStats();


  },[]);









  useEffect(()=>{


    gsap.fromTo(

      dashboardRef.current,


      {

        opacity:0,

        y:80,

        scale:0.95

      },


      {


        opacity:1,

        y:0,

        scale:1,

        duration:1.2,

        ease:"power3.out",


        scrollTrigger:{

          trigger:dashboardRef.current,

          start:"top 80%"

        }


      }


    );


  },[]);








  const cards = [

    {
      title:"Total Users",
      value:stats.users,
      description:"Registered customers in the banking system"
    },


    {
      title:"Total Accounts",
      value:stats.accounts,
      description:"Active bank accounts managed"
    },


    {
      title:"Transactions",
      value:stats.transactions,
      description:"Completed banking operations"
    },


    {
      title:"Fraud Alerts",
      value:stats.fraudAlerts,
      description:"Security alerts requiring attention"
    }


  ];









  return (


<div
className="
relative
min-h-screen
overflow-hidden
text-white
"
>



{/* BACKGROUND VIDEO */}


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







{/* OVERLAY */}


<div

className="
absolute
inset-0
bg-black/70
"

/>







<div

className="
relative
z-10
"

>


<AdminNavbar />








<section

ref={dashboardRef}

className="
mx-auto
flex
min-h-[90vh]
max-w-7xl
items-center
px-6
py-16
"

>



<div

className="
grid
w-full
gap-12
lg:grid-cols-2
"

>







{/* LEFT SIDE */}



<div

className="
flex
flex-col
justify-center
"

>


<h1

className="
text-6xl
font-bold
tracking-tight
"

>


Welcome,

<span

className="
ml-3
text-cyan-400
"

>

Admin

</span>


</h1>






<p

className="
mt-6
max-w-xl
text-lg
text-slate-300
"

>


Monitor customers, accounts, transactions,
and security activities from one powerful
administration dashboard.


</p>








<div

className="
mt-8
rounded-3xl
border
border-white/20
bg-white/10
p-6
backdrop-blur-xl
"

>


<p

className="
text-slate-300
"

>

Role Based Access Control

</p>



<h2

className="
mt-3
text-3xl
font-bold
"

>

ADMIN PANEL

</h2>



<p

className="
mt-3
text-sm
text-slate-400
"

>

Secure management system for banking operations.

</p>



</div>




</div>









{/* RIGHT SIDE STATS */}



<div

className="
grid
gap-5
"

>




{

cards.map((card,index)=>(



<div

key={index}

className="
rounded-3xl
border
border-white/20
bg-white/10
p-6
backdrop-blur-xl
transition
hover:-translate-y-2
hover:bg-white/20
"

>



<p

className="
text-sm
text-slate-300
"

>

{card.title}

</p>




<h2

className="
mt-3
text-3xl
font-bold
"

>

{card.value}

</h2>




<p

className="
mt-3
text-sm
text-slate-400
"

>

{card.description}

</p>




</div>


))


}






</div>







</div>



</section>






</div>





</div>


  );

}



export default AdminDashboard;


// import { useEffect, useState } from "react";
// import AdminNavbar from "../components/AdminNavbar";
// import {
//   getAdminAccounts,
//   getAdminFraudAlerts,
//   getAdminTransactions,
//   getAdminUsers
// } from "../services/adminService";

// function AdminDashboard() {

//   const [stats, setStats] = useState({
//     users: 0,
//     accounts: 0,
//     transactions: 0,
//     fraudAlerts: 0
//   });


//   useEffect(() => {

//     const loadStats = async () => {

//       try {

//         const [
//           usersRes,
//           accountsRes,
//           transactionsRes,
//           fraudRes
//         ] = await Promise.all([
//           getAdminUsers(),
//           getAdminAccounts(),
//           getAdminTransactions(),
//           getAdminFraudAlerts()
//         ]);


//         console.log("Users:", usersRes.data);
//         console.log("Accounts:", accountsRes.data);
//         console.log("Transactions:", transactionsRes.data);
//         console.log("Fraud:", fraudRes.data);


//         setStats({

//           users:
//             usersRes.data?.users?.length || 0,


//           accounts:
//             accountsRes.data?.accounts?.length || 0,


//           transactions:
//             transactionsRes.data?.transactions?.length || 0,


//           fraudAlerts:
//             fraudRes.data?.fraud_alerts?.length || 0

//         });


//       } catch (error) {

//         console.error(
//           "Dashboard loading failed:",
//           error
//         );

//       }

//     };


//     loadStats();


//   }, []);



//   return (

//     <>

//       <AdminNavbar />


//       <div className="mx-auto max-w-6xl px-6 py-10">


//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">


//           <h1 className="text-3xl font-semibold">
//             Welcome Admin
//           </h1>


//           <p className="mt-2 text-slate-400">
//             Monitor users, accounts, transactions, and fraud alerts with RBAC-protected views.
//           </p>



//           <div className="mt-8 grid gap-6 md:grid-cols-4">


//             <div className="rounded-xl border border-slate-700 bg-slate-800 p-6">

//               <h2 className="text-slate-400">
//                 Users
//               </h2>

//               <p className="mt-3 text-4xl font-bold">
//                 {stats.users}
//               </p>

//             </div>



//             <div className="rounded-xl border border-slate-700 bg-slate-800 p-6">

//               <h2 className="text-slate-400">
//                 Accounts
//               </h2>

//               <p className="mt-3 text-4xl font-bold">
//                 {stats.accounts}
//               </p>

//             </div>



//             <div className="rounded-xl border border-slate-700 bg-slate-800 p-6">

//               <h2 className="text-slate-400">
//                 Transactions
//               </h2>

//               <p className="mt-3 text-4xl font-bold">
//                 {stats.transactions}
//               </p>

//             </div>



//             <div className="rounded-xl border border-slate-700 bg-slate-800 p-6">

//               <h2 className="text-slate-400">
//                 Fraud Alerts
//               </h2>

//               <p className="mt-3 text-4xl font-bold">
//                 {stats.fraudAlerts}
//               </p>

//             </div>


//           </div>


//         </div>


//       </div>


//     </>

//   );

// }


// export default AdminDashboard;

